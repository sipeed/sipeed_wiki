---
title: NanoKVM-Air
keywords: NanoKVM-Air, NanoKVM-Air+, RISC-V, IP-KVM, HDMI, 1080P60, Ethernet, dual-band Wi-Fi, touchscreen, MCP, Tailscale, remote control, compact, low cost
---

## Introduction

![NanoKVM-Air held in one hand, with the screen showing IP, mDNS, resolution, and frame rate](./../../../assets/NanoKVM/air/introduction/nanokvm-air-hero.webp)

NanoKVM-Air is a palm-sized, low-cost IP-KVM: the body measures 48.8 × 42.1 × 24.3 mm and weighs about 40 g. It combines RJ45 Ethernet and 2.4/5 GHz dual-band Wi-Fi with up to 1080P60 browser control, a 1.47-inch touchscreen, and built-in MCP and Tailscale. Among comparable products with Ethernet, dual-band Wi-Fi, a touchscreen, and 1080P60 video, it is the more affordable option.

The target computer only needs an HDMI output and a USB port; once NanoKVM-Air is connected, you can control the target from a browser, with no software to install. If the system is frozen, offline, or not yet in the OS, you can still view the BIOS/UEFI and mount an ISO image (an OS installation image) to reinstall the system. With the optional ATX power/reset board (which connects to the motherboard header) or Fingerbot, you can also power the machine on or restart it remotely.

## Use Cases

From a home desktop to a server in a rack, NanoKVM-Air lets you operate the machine from a browser. Below are the most common scenarios.

### Servers and HomeLab

Servers and HomeLab machines are expected to run around the clock, but nobody is always there when something goes wrong. NanoKVM-Air connects over Ethernet, and, with the optional ATX power/reset board or Fingerbot, you can power on or hard-reset a machine that is off or frozen. The separate 5V USB-C auxiliary power input keeps NanoKVM-Air online after the target shuts down, so you can always reconnect.

![NanoKVM-Air in a HomeLab rack, with the screen showing IP and frame rate, next to a switch and a server](./../../../assets/NanoKVM/air/introduction/nanokvm-air-homelab.webp)

### Desktop PCs, office PCs, and rooms without Ethernet

NanoKVM-Air takes up almost no space beside your computer (48.8 × 42.1 × 24.3 mm, about 40 g). The 1.47-inch touchscreen shows the IP address, resolution, frame rate, and network speed at a glance. RJ45 Ethernet and 2.4/5 GHz Wi-Fi are both built in, so there is no wired-only or wireless-only version to choose between. Where a cable is available, Ethernet gives you 1080P60 at about 1.4 W. In a study, living room, TV cabinet, or corner rack with no Ethernet, set up Wi-Fi by scanning the QR code on the screen; it draws about 1.7 W at full load. Open a browser to view and control the target at 1080P60, with nothing installed on the target.

![NanoKVM-Air with Ethernet and HDMI cables plugged in, next to a laptop (scene illustration)](./../../../assets/NanoKVM/air/introduction/nanokvm-air-network-wired.webp?v=2)

### Blue screens, BIOS, and remote OS installs

When the system blue-screens, freezes, keeps rebooting into the BIOS, or loses its own network connection, remote software installed on the target often goes down with it. NanoKVM-Air runs independently of the target: as long as NanoKVM-Air has power and a network connection, you can view 1080P60 video in a browser, use two-way audio and virtual USB devices, change BIOS/UEFI settings, or mount an ISO image to reinstall the OS.

![Viewing the target PC's BIOS remotely from a browser, with NanoKVM-Air on the monitor stand](./../../../assets/NanoKVM/air/introduction/nanokvm-air-browser-control.webp?v=3)

### AI agents on real computers

Built for humans—and ready for AI agents. Expose NanoKVM-Air to Workmate, Claude, Codex, or your own AI agents over standard MCP. Real hardware vision and USB HID input let agents operate any machine—even in BIOS or locked screens—with zero software installed on the target.

![NanoKVM-Air MCP diagram: Claude/Codex control NanoKVM-Air over MCP, which controls the target through USB HID and HDMI IN; zero target software, true hardware HID and power, and standard MCP out of the box](./../../../assets/NanoKVM/air/introduction/nanokvm-air-mcp_en.webp)

> ⚠️ MCP is off by default. When enabled, any AI tool with the service URL and API key can read the screen and send keyboard and mouse input—effectively operating the target computer. Use it only on trusted networks, do not expose it to the public internet, and keep the API key safe.

### Away from home, still connected

The worst time for a computer to fail is when you are away from home or the office and cannot get to it. Built-in Tailscale (peer-to-peer networking) lets you reach NanoKVM-Air securely from outside without a public IP or port forwarding. With the optional ATX power/reset board or Fingerbot, you can also power on or restart the machine remotely.

![Fingerbot positioned next to a desktop power button, with NanoKVM-Air on top of the case (scene illustration)](./../../../assets/NanoKVM/air/introduction/nanokvm-air-fingerbot.webp)

## Models and Specifications

| Item | NanoKVM-Air / NanoKVM-Air+ |
| --- | --- |
| Networking | RJ45 Ethernet + 2.4/5 GHz dual-band Wi-Fi |
| Video capture | HDMI input, up to 1920 × 1080 @ 60 fps, hardware H.264 encoding; browser control, about 60–100 ms latency |
| SoC & OS | 1.2 GHz RISC-V main core + 600 MHz RISC-V MCU · Full Linux |
| RAM & storage | **Air**: 128 MB DDR3 + 16 GB storage<br>**Air+**: 256 MB DDR3 + 32 GB storage |
| Display | 1.47-inch IPS touchscreen (320 × 172) |
| Two-way audio | Yes (HDMI stereo + virtual USB microphone) |
| Remote & AI | Built-in Tailscale + native MCP support |
| Power control | Optional ATX power/reset board or Fingerbot; 5V USB-C auxiliary power |
| Dimensions and weight | 48.8 × 42.1 × 24.3 mm, about 40 g |
| Virtual USB devices | Keyboard, mouse, virtual USB drive, virtual network adapter, virtual USB microphone |
| Ports | 1 × RJ45; 1 × HDMI input; 3 × USB-C (keyboard/mouse and power, 5V auxiliary power, ATX/Fingerbot expansion) |
| Typical power draw | 1080P60 + Wi-Fi about 1.7 W; wired about 1.4 W; idle about 1.2 W |

## Appearance and Dimensions

![NanoKVM-Air three-view drawing and dimensions (with rear IN, ETH, HID, PWR, and ATX silkscreen)](./../../../assets/NanoKVM/air/introduction/nanokvm-air-three-view-en.svg)

The front is a 1.47-inch touchscreen. On the rear are an RJ45 Ethernet port, an HDMI input, and three USB-C ports; the rear silkscreen labels what each one is for: IN (HDMI input), ETH (Ethernet), HID (keyboard/mouse and power), PWR (5V auxiliary power), and ATX (ATX/Fingerbot expansion). The device measures 45.4 mm wide (42.1 mm body width), 24.3 mm high, and 48.8 mm deep.

## Hardware and Software Resources

- [NanoKVM-Air GitHub repository](https://github.com/sipeed/NanoKVM-Air)

## Purchase

NanoKVM-Air and NanoKVM-Air+ are currently in early-bird pre-order; see the official pre-order page for current prices and shipping details.

- [NanoKVM-Air pre-order page](https://sipeed.com/nanokvm-air/)

## Feedback

If you run into a problem or have a suggestion, reach out through one of these channels:

- [GitHub Issues](https://github.com/sipeed/NanoKVM-Air/issues)
- [Discord](https://discord.gg/V4sAZ9XWpN)
- Email: [support@sipeed.com](mailto:support@sipeed.com)
- QQ group: 703230713
