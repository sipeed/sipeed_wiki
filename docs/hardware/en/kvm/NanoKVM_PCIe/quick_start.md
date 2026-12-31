---
title: Quick Start
keywords: NanoKVM, Remote desktop, Lichee, PiKVM, RISCV, tool
update:
  - date: 2024/12/11
    version: v0.1
    author: BuGu
    content:
      - Release docs
---

## Unboxing

![](./../../../assets/NanoKVM/unbox/PCIe_unbox.jpg)

The NanoKVM-PCIe package includes the main unit, a half-height PCIe bracket, two USB-A to C cables, one HDMI cable, one antenna, a 16-pin male to female ribbon cable, a 4-pin female to female ribbon cable, and a small screwdriver. The main unit features Dupont jumpers (2+4P) and an SMA antenna socket.

Note: The image above shows the NanoKVM-PCIe version with WiFi and PoE. The version without WiFi will have one less antenna and will be missing the SMA antenna socket on the bracket.

## Interface Introduction

![](./../../../assets/NanoKVM/unbox/PCIe_new_interface.jpg)

The two USB-C ports on the old version of the beta hardware are reversed. Please refer to the diagram, and follow the labels on the backplate once you receive it.

![](./../../../assets/NanoKVM/unbox/PCIe-Interface1.jpg)

![](./../../../assets/NanoKVM/unbox/PCIe-Interface2.jpg)

## Power Supply

+ NanoKVM-PCIe offers multiple power supply options: USB HID direct power, USB PWR IN auxiliary power, power from the PCIe slot, and PoE power (optional). You can choose any one of these options. Having multiple power sources will not interfere with the operation of the NanoKVM-PCIe, but at least one power supply must be used.

Note: If you need USB HID direct power, you must enable the "Always Power USB" setting in the BIOS, otherwise, it will affect the remote power-on functionality.

Note: The USB-PWR-IN CC interface of the NanoKVM-PCIe has a 5.1K pull-down resistor, allowing it to be powered by a standard PD charger. Some low-quality PD chargers may pose a risk of damaging the NanoKVM-PCIe.

## Assembly

Power off the host and unplug its power cable, then set the host output to 1920×1080. The HDMI input of NanoKVM-PCIe supports up to 1080P@60 only, so a 2K/4K output will most likely leave the web page black.

> ❗ After inserting the card into the PCIe slot, press the button on the bracket: it must press down and spring back normally, otherwise the NanoKVM may fail to start or behave abnormally.

### Wiring

![The four connector ports on the NanoKVM-PCIe bracket: USB-HID, HDMI, Ethernet, PWR-IN](./../../../assets/NanoKVM/unbox/PCIe-bracket-ports_en.webp)

1. Use the included USB C to A data cable to connect the Type-C marked `USB-HID` on the bracket to a USB-A port on the host.

2. Use the included HDMI cable to connect the HDMI port on the bracket to the HDMI output of the host.

3. Use an Ethernet cable to connect the Ethernet port on the bracket to the router/switch. If you have the WiFi version, you can skip this step and configure the network as described in WiFi Configuration below.

4. To power the NanoKVM-PCIe separately, connect a 5V supply to the Type-C marked `PWR-IN` on the bracket; skip this step if powering from the PCIe slot or the host USB port is enough.

> Note: On some batches `USB-HID` and `PWR-IN` are swapped left to right; go by the labels printed on the bracket.

5. ATX power control (only needed if you want remote power on/off)

Remote power control works by emulating the case power button: it shorts the switch and reads the LED state, then shows it on the web page.

+ **Mainboard side (right box)**: unplug the 9-pin cable that connects the case power button to the motherboard, and use the included cable to plug it into the position in the right red box on the NanoKVM-PCIe. One pin of the 9-pin header is missing, so align the key; if it will not go in, it is reversed — do not force it.
+ **Chassis side (left box)**: plug the cables that come from the case power button into the left-hand connector (red box), so the case power button keeps working. `POWER SW` and `RESET SW` have no polarity; `POWER LED±` and `HDD LED±` do, so match + to + and − to −. Reversed LEDs simply do not light and will not cause damage.

![NanoKVM-PCIe 9-pin headers: chassis on the left, mainboard on the right](./../../../assets/NanoKVM/unbox/PCIe-atx-left-right_en.webp)

Connecting only the mainboard side still allows remote power on/off; only the case power button stops working.

Notes:
+ The left connector is shown empty only for demonstration; these harnesses ship pre-connected and do not need to be unplugged;
+ NanoKVM-PCIe does not monitor HDD status.

Note: Some early users of the NanoKVM-PCIe with a full-height PCIe bracket may encounter issues related to the installation being too long. Please use longer screws to secure it (be careful not to overtighten) or purchase washers with specifications of outer diameter 7mm, inner diameter 4.2mm, height 3mm. If you still encounter difficulties with the installation, please contact Taobao/AliExpress customer service or email support@sipeed.com for support.

## WiFi Configuration

> ⚠️ **Note: The images in this section are illustrative only. The QR codes point to the NanoKVM-PCIe product page on AliExpress. The passwords and IP addresses are placeholders; refer to the device screen for the actual values.**

This procedure applies only to the NanoKVM-PCIe with the WiFi module. Units ordered without the WiFi module cannot use this procedure; the WiFi icon position on the OLED main screen shows `--`.

If you do not have an Ethernet cable available, you can let the NanoKVM-PCIe create a temporary hotspot. Connect your phone to the hotspot, then enter the name and password of the WiFi network that the NanoKVM-PCIe should join. Before you start, have your phone, the name and password of the target WiFi network, and the small screwdriver included in the package ready.

### Enter Configuration Mode

Power on the NanoKVM-PCIe and wait for the OLED to show the main screen. Use the included small screwdriver to press and hold the `BOOT` pinhole on the PCIe bracket for about 2 seconds, then release it. The OLED will show `WiFi AP is Starting..`.

> Press for about 2 seconds, then release. Holding it for about 10 seconds resets the device password.

![The BOOT pinhole on the NanoKVM-PCIe bracket, marked by a red box](./../../../assets/NanoKVM/unbox/wifi-boot-button.webp)

![OLED showing WiFi AP is Starting..](./../../../assets/NanoKVM/unbox/oled-wifi-ap-starting.webp)

### Connect Your Phone to the NanoKVM Hotspot

Wait for the OLED to show the `WiFi` / `AP:` QR code, then scan it with your phone camera.

![OLED showing the WiFi AP QR code](./../../../assets/NanoKVM/unbox/oled-wifi-ap-qr_en.webp)

Your phone will prompt you to join the `NanoKVM` hotspot. Follow the prompt.

![Phone prompt to join the NanoKVM hotspot](./../../../assets/NanoKVM/unbox/wifi-phone-join-ap_en.webp)

If your phone does not join the hotspot: short-press `BOOT` on the configuration screen and wait until the OLED shows `SSID:` / `PASS:`. Then connect to `NanoKVM` manually from your phone's WiFi list and enter the digits shown below `PASS` as the password. A new random AP password is generated for each configuration, so always use the password shown on the current screen.

![OLED showing the AP SSID and PASS](./../../../assets/NanoKVM/unbox/oled-ap-ssid-pass.webp)

### Open the Configuration Page

After your phone joins the hotspot, the OLED will show a `Web:` QR code. Scan it with your phone and follow the prompt to open the configuration page.

![OLED showing the Web QR code](./../../../assets/NanoKVM/unbox/oled-web-qr_en.webp)

If the page does not open, turn off mobile data on your phone and try again. If it still does not open, short-press `BOOT` on the configuration screen to switch to the `Config IP:` page, then open the IP address shown on the screen in your phone browser.

![OLED showing the Config IP page](./../../../assets/NanoKVM/unbox/oled-config-ip.webp)

### Enter the Target WiFi Network

On the configuration page, enter the name (SSID) and password of the **WiFi network that the NanoKVM-PCIe should join**, then click `Ok`. This is the target WiFi network, not the `NanoKVM` hotspot your phone just joined.

![NanoKVM-PCIe WiFi configuration page with the Ok button](./../../../assets/NanoKVM/unbox/wifi-config-form.webp)

Once the page confirms the connection, the button changes to `Finished`.

![WiFi configuration success page with the Finished button](./../../../assets/NanoKVM/unbox/wifi-config-success.webp)

After the connection succeeds, the device will automatically exit the configuration screen and the OLED will return to the main screen. An IP address beginning with `W` means the NanoKVM-PCIe has joined the WiFi network.

![OLED main screen showing a WiFi IP beginning with W](./../../../assets/NanoKVM/unbox/oled-wifi-success.webp)

> If the connection fails, the OLED will show the WiFi AP QR code again. Reconnect your phone to the `NanoKVM` hotspot and try again. To exit the configuration screen, press and hold `BOOT` for about 2 seconds.

## Updates

### Update Application

New applications often bring more features or fix important bugs. It is recommended to update NanoKVM applications to the latest version. For detailed instructions, please refer to [Updating Application](https://wiki.sipeed.com/hardware/zh/kvm/NanoKVM/system/updating.html).

The update records for version 2.1.1 and subsequent versions can be found here: [Application Update Log](https://github.com/sipeed/NanoKVM/blob/main/CHANGELOG.md).

## Basic Operations

### How to Obtain an IP Address

The PCIe version of NanoKVM comes with an OLED display, which will show the IP address after connecting to the network.

For the WiFi version of NanoKVM-PCIe, the IP addresses obtained via ETH and WiFi will alternate on the display. The IP address with an 'E' prefix is the ETH IP, while the one with a 'W' prefix is the IP obtained via WiFi.

![](./../../../assets/NanoKVM/unbox/wifi9.jpg)

### Viewing Remote Desktop

Enter the obtained IP directly in your browser to access the login page. The default username and password are both admin. After logging in, it is recommended to change your password and [update](https://wiki.sipeed.com/hardware/zh/kvm/NanoKVM/system/updating.html) to the latest applications.

![](./../../../assets/NanoKVM/unbox/frist_update.png)

**Note:** It is recommended to use the Chrome browser, as other browsers may experience compatibility issues such as inability to display the screen or operate the keyboard and mouse.

**Note:** In some versions, there may be issues accessing the web interface or crashes after login. Please disconnect the HDMI interface, power cycle the device, update to the latest application, and then reconnect the HDMI.

### ATX Power Control

If the power control interface is connected, you can remotely control the computer's power on from the web page.

+ The web interface provides power status indicators and functions for the power and reset buttons, but it cannot monitor the HDD activity light status.


