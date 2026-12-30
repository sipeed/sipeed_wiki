---
title: Quick Start
keywords: NanoKVM-Air, NanoKVM-Air+, Quick Start, unboxing, interfaces, connection, network setup, administrator account, sign in, browser
---

NanoKVM-Air and Air+ use the same setup procedure. The **target** is the computer you want to control. Use a browser on another computer, tablet, or phone to see its screen and operate its keyboard and mouse.

## Unbox the device

![From left to right, an HDMI cable, NanoKVM-Air and two USB-A to USB-C cables](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-unbox.webp)

The box contains an HDMI cable, the NanoKVM-Air unit, and two USB-A to USB-C cables. Use the HDMI cable and one USB cable for setup. The second USB cable can supply auxiliary power.

## Identify the ports

![NanoKVM-Air rear ports and functions. ETH for wired networking, IN for HDMI video and audio, HID for power and virtual USB, PWR for 5 V auxiliary power, and ATX for optional remote power control.](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-ports_en.jpg)

## Before you start

- Check that the target has HDMI output and a USB port. If it has no USB-A port, use a USB-C data cable or a suitable adapter for the `HID` connection.
- For Ethernet, have a network cable ready. For Wi-Fi, have a phone that can scan QR codes and your router’s Wi-Fi password ready.
- We recommend a recent version of Chrome or Edge on the device you use to control the target.

## Connect the cables

![NanoKVM-Air wiring. Ethernet from a router or switch to ETH, HDMI output from the target to IN, and USB data from the target to HID.](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wiring_en.jpg)

1. Use the HDMI cable to connect the target’s HDMI output to `IN` on Air.
2. Use a USB data cable to connect the target to Air’s `HID` port. With the included cable, plug the USB-A end into the target and the USB-C end into Air. Turn on the target. The display on Air should light up.
3. To keep Air online when the target shuts down, use the second USB cable to connect `PWR` to a separate 5 V USB power adapter.
4. Wait for the overview screen. Check `RES` for the input resolution. The IP address can be blank before network setup. It is normal for `FPS` to show `--` before you open the video stream.

> If the display stays dark, check that the target is on and the USB cable goes to `HID`, or supply power through `PWR`.

## Connect to the network

Choose Ethernet or Wi-Fi. **If you already have an Ethernet IP address, go to “Control the target”.**

### Ethernet

1. Connect `ETH` to a LAN port on your router or a network switch.
2. Wait for the router to assign an address. Note the value next to `IP` on the left of the overview screen.

![The first line on the left shows the IP address](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-overview.png)

To add Wi-Fi over Ethernet, sign in as described in “Control the target”. Expand the web toolbar and open **Settings → Network**. Under Wi-Fi, click **Choose network**, or **Switch** if Air is already connected. Select the network, enter its password, and click **Join**.

### Wi-Fi

Keep Air powered during setup. **Scan the first code to join Air’s temporary hotspot and the second to open the setup page.** Use the codes on your own device. The screenshots show example network names, with addresses, passwords and QR codes hidden.

#### Open Wi-Fi settings from the overview screen

<video src="./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-open-settings.mp4" poster="./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-recording-cover.png" autoplay loop muted playsinline controls></video>

The blue dot shows where to touch and follows the direction of each swipe.

1. Press and hold the overview screen until a white frame appears around `KVM Inform`. If the screen is asleep, tap to wake it first.
2. Swipe left to the gear icon and tap it. If a cube appears first, swipe left again.
3. On the `Settings` page, tap the `Wi-Fi` tile on the left. On the `Wi-Fi Setting` page, swipe left if part of the switch is off-screen.
4. Check `Wi-Fi IP` first. `--` means Air has no wireless address yet. If Air is already on the network you want, note the address and go to “Control the target”. For first-time setup, turn on the `Wi-Fi` switch if it is off. When `1. Connect to AP` appears, continue on your phone.

#### Set up Wi-Fi with your phone

1. Scan the code on **`1. Connect to AP`** and join the temporary hotspot. You can also select the hotspot in your phone’s Wi-Fi settings and enter the password on the card. If the phone reports no internet access, stay connected.

![The first QR code connects your phone to Air](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-hotspot.png)

2. The display switches to **`2. Access website`** when your phone connects. Scan this code or enter the full address shown on the card. Leave the Wi-Fi page open on Air until setup finishes.

![The second QR code opens the setup page](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-setup-page.png)

> If you see a certificate warning, check that you are still on Air’s hotspot and that the IP address matches the second card. Stop if either differs.

3. Under **Nearby networks**, choose the Wi-Fi network you want **Air to join**. If it is missing, tap **Scan again** or choose **Manual** to enter the network name.

4. Enter your router’s Wi-Fi password and tap **Join this network**. Use the temporary hotspot password only when joining Air’s hotspot.

5. When you see **Credentials submitted**, reconnect your phone to the network you selected. Air closes its temporary hotspot, so the setup page may disconnect.

| Choose a network | Enter the password | Credentials submitted |
| --- | --- | --- |
| ![Nearby Wi-Fi networks on the setup page](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-provision-list_en.png) | ![Wi-Fi passphrase and submit button](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-provision-password_en.png) | ![The setup page confirms that credentials were submitted](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-provision-submitted_en.png) |

6. Check **`Wi-Fi IP`** on Air. Wait for an address to replace the dashes. Use this address in “Control the target”.

![The Wi-Fi IP card shows the assigned address after Air connects](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-joined.png)

#### Clear a saved network if setup does not start

If Air keeps trying to join an old network, or you need to start over from the display, clear the saved Wi-Fi settings.

> Forgetting the network disconnects anyone using Air over Wi-Fi. Make sure you have physical access to the display.

1. Swipe left until you see the circular arrow to the right of the Wi-Fi switch.

![The circular arrow clears the saved network](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-reset.png)

2. Tap the circular arrow. Wait for `Wi-Fi IP` to show `--` and the switch to turn off. Swipe left to bring the switch back into view. Turn it on, wait for `1. Connect to AP`, then follow “Set up Wi-Fi with your phone”.

## Control the target

1. Connect your browser device to the same local network as Air. Enter the address you noted earlier. For Wi-Fi, use `Wi-Fi IP`. The temporary hotspot address no longer works. If a certificate warning appears, verify the device address before proceeding.

2. On first access, set a password for `admin`. Use at least eight characters, including an uppercase letter (`A–Z`), a lowercase letter (`a–z`), and an ASCII punctuation mark such as `!`. Confirm the password and click **Create administrator**. If you see the sign-in page, continue to step 3.

![Set the administrator password on first access](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-setup-admin_en.webp)

3. Enter the administrator password and click **Sign in**. On first sign-in, click **Start guide** to learn about the toolbar, or click **Skip**.

![Sign in with the administrator password](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-login_en.webp)

4. Move the mouse and check that the pointer moves on the target. Type a few characters in an empty text field to check the keyboard.

## Security and power

- Air uses a self-signed certificate by default. Only continue if you can verify the device on a trusted network.
- Keep the administrator password safe.
- Keep the management interface off the public internet.
- Use a certified 5 V adapter and suitable cables.
