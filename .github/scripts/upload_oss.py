#!/usr/bin/env python3
"""Sync the built wiki into the Alibaba Cloud OSS origin bucket, concurrently.

Same rules as upload_qiniu.py, so the two origins serve the same site:
  - compares against what is actually in the bucket (key + MD5 ETag), not
    against the previous gh-pages build: a failed or partial run is repaired by
    the next one, an empty bucket gets a full upload. Never deletes.
  - also uploads <dir>.html stubs for every <dir>/index.html without a sibling
    <dir>.html (the CDN rewrites /X to /X.html), and errno-404, a copy of
    404.html (the bucket's website ErrorDocument, served with status 404).
  - non-HTML first, HTML last, so pages never go live before their assets.

Objects are written with one PutObject each (wiki files are small), carrying
Content-MD5 so OSS rejects corrupted bodies; the returned ETag must equal the
MD5. An object whose ETag is not a plain MD5 (multipart upload) is re-uploaded
once, after which it compares normally.

Stdlib only. Credentials from the environment (set by
aliyun/configure-aliyun-credentials-action via GitHub OIDC), never printed:
  ALIBABA_CLOUD_ACCESS_KEY_ID, ALIBABA_CLOUD_ACCESS_KEY_SECRET,
  ALIBABA_CLOUD_SECURITY_TOKEN (optional)

Usage: upload_oss.py --bucket <b> --region <r> [--endpoint E] [--overwritten-list F] [--dry-run] <build_dir>
  --endpoint  e.g. oss-accelerate.aliyuncs.com (transfer acceleration, for runners
              outside mainland China); default oss-<region>.aliyuncs.com
Exit code is non-zero if listing fails or any upload fails after retries.
"""
import argparse
import base64
import email.utils
import hashlib
import hmac
import html
import mimetypes
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

RETRIES = 3
WORKERS = 16        # local hashing
UPLOAD_WORKERS = 4  # cross-border links stall under many parallel uploads

STUB = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>Redirecting</title>
<script>
(function () {
  var l = window.location, p = l.pathname.replace(/\\.html$/, '');
  l.replace(p + '/' + l.search + l.hash);
})();
</script>
<noscript><meta http-equiv="refresh" content="0;url=./{href}/"></noscript>
</head><body><a href="./{href}/">{text}/</a></body></html>
"""


def local_files(root):
    """Relative paths of all files, skipping dot files/dirs (like teedoc-upload)."""
    out = []
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if not x.startswith(".")]
        for f in fs:
            if not f.startswith("."):
                out.append(os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/"))
    return out


def stub_bytes(dirname):
    href = html.escape(urllib.parse.quote(dirname), quote=True)
    return STUB.replace("{href}", href).replace("{text}", html.escape(dirname)).encode("utf-8")


def mime_of(key):
    if key == "errno-404" or key.endswith((".html", ".htm")):
        return "text/html; charset=utf-8"
    return mimetypes.guess_type(key)[0] or "application/octet-stream"


def is_page(key):
    return key.endswith((".html", ".htm")) or key == "errno-404"


def wanted(root):
    """key -> ("file", path) | ("data", bytes): what the bucket should hold."""
    want = {k: ("file", os.path.join(root, k)) for k in local_files(root)}
    for k in list(want):
        if k.endswith("/index.html"):
            d = k[: -len("/index.html")]
            if d + ".html" not in want:
                want[d + ".html"] = ("data", stub_bytes(d.rsplit("/", 1)[-1]))
    if "404.html" in want:
        want["errno-404"] = want["404.html"]
    return want


def read_src(src):
    kind, v = src
    if kind == "data":
        return v
    with open(v, "rb") as f:
        return f.read()


class Oss:
    def __init__(self, bucket, region, ak, sk, token="", endpoint=""):
        self.bucket, self.ak, self.sk, self.token = bucket, ak, sk, token
        self.host = "%s.%s" % (bucket, endpoint or "oss-%s.aliyuncs.com" % region)

    def request(self, method, key="", query=None, body=None, headers=None):
        """V1 header signature. query keys here are not sub-resources, so unsigned."""
        headers = dict(headers or {})
        headers["Date"] = email.utils.formatdate(usegmt=True)
        if self.token:
            headers["x-oss-security-token"] = self.token
        oss_h = "".join("%s:%s\n" % (k.lower(), v) for k, v in
                        sorted(headers.items(), key=lambda kv: kv[0].lower())
                        if k.lower().startswith("x-oss-"))
        sts = "%s\n%s\n%s\n%s\n%s/%s/%s" % (
            method, headers.get("Content-MD5", ""), headers.get("Content-Type", ""),
            headers["Date"], oss_h, self.bucket, key)
        sig = base64.b64encode(hmac.new(self.sk.encode(), sts.encode(), hashlib.sha1).digest())
        headers["Authorization"] = "OSS %s:%s" % (self.ak, sig.decode())
        url = "https://%s/%s" % (self.host, urllib.parse.quote(key, safe="/"))
        if query:
            url += "?" + urllib.parse.urlencode(query, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, data=body, method=method, headers=headers)
        try:
            # socket timeout per read/write; allow for ~16 KB/s on big bodies
            timeout = 60 + len(body or b"") // 16384
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.headers, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.headers, e.read()

    def list_all(self):
        """key -> ETag (lower case, quotes stripped)."""
        have, marker = {}, ""
        ns = "{http://doc.oss-cn-hangzhou.aliyuncs.com}"
        while True:
            # ListObjects (v1): "marker" is not a V1 signed sub-resource, unlike
            # ListObjectsV2's continuation-token
            q = {"max-keys": "1000"}
            if marker:
                q["marker"] = marker
            for attempt in range(RETRIES):
                try:
                    st, _, body = self.request("GET", query=q)
                except Exception as e:  # network errors: retry
                    st, body = None, str(e).encode()
                if st == 200:
                    break
                if attempt + 1 < RETRIES:
                    time.sleep(2 * (attempt + 1))
            if st != 200:
                raise RuntimeError("ListObjects HTTP %s: %s" % (st, body[:300]))
            root = ET.fromstring(body)
            find = lambda el, tag: el.find(tag) if el.find(tag) is not None else el.find(ns + tag)
            contents = root.findall("Contents") or root.findall(ns + "Contents")
            for c in contents:
                have[find(c, "Key").text] = find(c, "ETag").text.strip('"').lower()
            if (find(root, "IsTruncated").text or "").lower() != "true":
                return have
            nxt = find(root, "NextMarker")
            marker = nxt.text if nxt is not None and nxt.text else find(contents[-1], "Key").text

    def put(self, key, data):
        md5 = hashlib.md5(data)
        st, h, body = self.request("PUT", key, body=data, headers={
            "Content-Type": mime_of(key),
            "Content-MD5": base64.b64encode(md5.digest()).decode(),
            "Content-Length": str(len(data)),
        })
        if st != 200:
            return "HTTP %s %s" % (st, body[:200])
        if (h.get("ETag") or "").strip('"').lower() != md5.hexdigest():
            return "ETag mismatch"
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bucket", required=True)
    ap.add_argument("--region", required=True)
    ap.add_argument("--endpoint", default="")
    ap.add_argument("--overwritten-list", default="",
                    help="write keys whose content this run replaced (for CDN refresh)")
    ap.add_argument("--dry-run", action="store_true", help="list what would be uploaded, upload nothing")
    ap.add_argument("build_dir")
    args = ap.parse_args()

    ak = os.environ.get("ALIBABA_CLOUD_ACCESS_KEY_ID", "")
    sk = os.environ.get("ALIBABA_CLOUD_ACCESS_KEY_SECRET", "")
    if not ak or not sk:
        sys.exit("ALIBABA_CLOUD_ACCESS_KEY_ID / ALIBABA_CLOUD_ACCESS_KEY_SECRET not set")
    root = args.build_dir
    if not os.path.isfile(os.path.join(root, "index.html")):
        sys.exit("refusing to upload: %s/index.html not found" % root)
    oss = Oss(args.bucket, args.region, ak, sk, os.environ.get("ALIBABA_CLOUD_SECURITY_TOKEN", ""),
              args.endpoint)

    want = wanted(root)
    try:
        have = oss.list_all()
    except Exception as e:
        sys.exit("cannot list bucket %s: %s" % (args.bucket, e))

    def md5_of(src):
        return hashlib.md5(read_src(src)).hexdigest()

    with ThreadPoolExecutor(WORKERS) as ex:
        hashes = dict(zip(want, ex.map(md5_of, want.values())))
    todo = sorted((k for k in want if have.get(k) != hashes[k]), key=lambda k: (is_page(k), k))
    print("%d files in build (+stubs), %d in bucket, %d to upload to %s"
          % (len(want), len(have), len(todo), args.bucket), flush=True)
    if args.dry_run:
        for k in todo:
            print("  %s %s" % ("overwrite" if k in have else "new", k))
        return

    def upload(key):
        err = None
        for attempt in range(RETRIES):
            try:
                err = oss.put(key, read_src(want[key]))
                if err is None:
                    return None
            except Exception as e:  # network errors: retry
                err = str(e)
            if attempt + 1 < RETRIES:
                time.sleep(2 * (attempt + 1))
        return (key, err)

    start = time.time()
    failures, tried = [], []
    with ThreadPoolExecutor(UPLOAD_WORKERS) as ex:
        for name, batch in (("assets", [k for k in todo if not is_page(k)]),
                            ("pages", [k for k in todo if is_page(k)])):
            tried += batch
            failures += [r for r in ex.map(upload, batch) if r]
            if failures:
                if name == "assets":
                    print("asset upload failed, pages not uploaded")
                break
    print("uploaded %d/%d in %.0fs" % (len(tried) - len(failures), len(todo), time.time() - start))
    for key, err in failures[:50]:
        print("FAILED %s: %s" % (key, err))
    if args.overwritten_list:
        failed = {key for key, _ in failures}
        # existing object got new content: cached copies on the CDN are stale
        # (a non-MD5 ETag, e.g. multipart, was re-put without knowing whether it changed: skip)
        over = sorted(k for k in tried if k not in failed and k in have
                      and re.fullmatch(r"[0-9a-f]{32}", have[k]))
        with open(args.overwritten_list, "w", encoding="utf-8") as f:
            f.write("".join(k + "\n" for k in over))
        print("%d existing object(s) got new content -> %s" % (len(over), args.overwritten_list))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
