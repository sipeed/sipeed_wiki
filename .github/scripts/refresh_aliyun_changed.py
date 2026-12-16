#!/usr/bin/env python3
"""Refresh Alibaba Cloud CDN cache for long-cached files that a publish overwrote.

Same idea as refresh_qiniu_changed.py: HTML/JSON/XML and suffix-less URLs are
cached for 10 minutes and pick up a publish on their own; images, JS, CSS,
media and archives are cached for a day or longer, so when a publish overwrites
one under the same name, exactly those URLs are refreshed. New files need no
refresh (nothing is cached yet).

Usage: refresh_aliyun_changed.py <old_dir> <new_dir> [overwritten_list]
  old_dir           previous site (the gh-pages checkout)
  new_dir           freshly built site
  overwritten_list  optional, one key per line: objects whose content
                    upload_oss.py --overwritten-list replaced
Calls the CDN RefreshObjectCaches API directly (stdlib, RPC signature), so no
CLI binary has to be downloaded into a job that holds bucket credentials.
Env: ALIBABA_CLOUD_ACCESS_KEY_ID, ALIBABA_CLOUD_ACCESS_KEY_SECRET,
     ALIBABA_CLOUD_SECURITY_TOKEN (set by GitHub OIDC; never printed),
     WIKI_SITE (default https://wiki.sipeed.com/)

Best-effort: always exits 0 so a CDN problem never fails the deploy.
"""

import base64
import datetime
import filecmp
import hashlib
import hmac
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

SITE = os.environ.get("WIKI_SITE", "https://wiki.sipeed.com/")
API = "https://cdn.aliyuncs.com/"
BATCH = 100   # URLs per RefreshObjectCaches call
MAX_URLS = 2000  # per run; the account has 10,000 URL refreshes a day

# Suffixes the CDN caches for longer than 10 minutes on wiki.sipeed.com. Keep in
# sync with the domain's cache rules (Alibaba Cloud CDN console > wiki.sipeed.com
# > cache expiration); anything else, HTML included, expires within 10 minutes.
LONG_CACHED = {
    ".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".ico",
    ".js", ".css", ".txt", ".shtml", ".csv", ".bat",
    ".m3u8",
    ".avi", ".mkv", ".mp4", ".mov", ".flv", ".rm", ".rmvb", ".swf",
    ".mp3", ".wav", ".wmv", ".rmi", ".aac",
    ".rar", ".7z", ".zip", ".gzip", ".dmg", ".gz", ".ios", ".tar", ".jar",
    ".exe", ".deb", ".ipa", ".apk", ".sis", ".psd", ".dat",
}


def long_cached(path):
    return os.path.splitext(path)[1].lower() in LONG_CACHED


def site_order(p):
    # Main-site files first: MaixPy/MaixCDK sub-sites are rebuilt by their own repos.
    return (p.startswith(("maixpy/", "maixcdk/")), p)


def overwritten_files(old_dir, new_dir):
    """Relative paths that exist in both trees with different content."""
    changed = []
    for root, dirs, files in os.walk(new_dir):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            if not long_cached(name):
                continue
            new_path = os.path.join(root, name)
            rel = os.path.relpath(new_path, new_dir)
            old_path = os.path.join(old_dir, rel)
            if not os.path.isfile(old_path):
                continue
            try:
                if not filecmp.cmp(old_path, new_path, shallow=False):
                    changed.append(rel.replace(os.sep, "/"))
            except OSError as e:
                print("WARN: cannot compare %s: %s" % (rel, e))
    return changed


def _pct(v):
    return urllib.parse.quote(str(v), safe="-_.~")


def refresh(urls):
    """RefreshObjectCaches (RPC, HMAC-SHA1). Returns (task_id, error)."""
    ak = os.environ.get("ALIBABA_CLOUD_ACCESS_KEY_ID", "")
    sk = os.environ.get("ALIBABA_CLOUD_ACCESS_KEY_SECRET", "")
    if not ak or not sk:
        return None, "ALIBABA_CLOUD_ACCESS_KEY_ID / _SECRET not set"
    p = {
        "Action": "RefreshObjectCaches", "Version": "2018-05-10", "Format": "JSON",
        "AccessKeyId": ak, "SignatureMethod": "HMAC-SHA1", "SignatureVersion": "1.0",
        "SignatureNonce": uuid.uuid4().hex,
        "Timestamp": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ObjectType": "File", "ObjectPath": "\n".join(urls),
    }
    token = os.environ.get("ALIBABA_CLOUD_SECURITY_TOKEN", "")
    if token:
        p["SecurityToken"] = token
    canon = "&".join("%s=%s" % (_pct(k), _pct(p[k])) for k in sorted(p))
    sts = "POST&%2F&" + _pct(canon)
    p["Signature"] = base64.b64encode(
        hmac.new((sk + "&").encode(), sts.encode(), hashlib.sha1).digest()).decode()
    req = urllib.request.Request(API, data=urllib.parse.urlencode(p).encode(), method="POST",
                                 headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode()).get("RefreshTaskId"), None
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            j = json.loads(body)
            return None, "HTTP %s %s: %s" % (e.code, j.get("Code"), j.get("Message"))
        except ValueError:
            return None, "HTTP %s" % e.code


def main():
    if len(sys.argv) not in (3, 4):
        print("WARN: usage: refresh_aliyun_changed.py <old_dir> <new_dir> [overwritten_list];"
              " skipping CDN refresh.")
        return
    old_dir, new_dir = sys.argv[1], sys.argv[2]
    for d in (old_dir, new_dir):
        if not os.path.isdir(d):
            print("WARN: directory not found: %s; skipping CDN refresh." % d)
            return

    changed = set(overwritten_files(old_dir, new_dir))
    if len(sys.argv) == 4:
        try:
            with open(sys.argv[3], encoding="utf-8") as f:
                extra = {l.strip() for l in f if l.strip() and long_cached(l.strip())}
        except (OSError, ValueError) as e:
            print("WARN: cannot read %s: %s" % (sys.argv[3], e))
            extra = set()
        print("%d long-cached file(s) from the bucket upload, %d not in the gh-pages diff."
              % (len(extra), len(extra - changed)))
        changed |= extra
    changed = sorted(changed, key=site_order)
    print("%d long-cached file(s) overwritten by this publish." % len(changed))
    if not changed:
        return
    # Leave sub-delims raw like browsers do, so the URL matches the cache key.
    urls = [SITE + urllib.parse.quote(p, safe="/!$&'()*+,;=:@") for p in changed]
    if len(urls) > MAX_URLS:
        print("WARN: %d URLs exceed the per-run cap of %d; not refreshed:" % (len(urls), MAX_URLS))
        for u in urls[MAX_URLS:]:
            print("  not refreshed: " + u)
        urls = urls[:MAX_URLS]
    for i in range(0, len(urls), BATCH):
        batch = urls[i:i + BATCH]
        for u in batch:
            print("  refresh: " + u)
        task, err = refresh(batch)
        if err:
            print("WARN: CDN refresh not accepted (continuing): %s" % err)
        else:
            print("CDN refresh task %s: %d URL(s)." % (task, len(batch)))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # best-effort: never fail the deploy
        print("WARN: CDN refresh failed (continuing): %s: %s" % (type(e).__name__, e))
    sys.exit(0)
