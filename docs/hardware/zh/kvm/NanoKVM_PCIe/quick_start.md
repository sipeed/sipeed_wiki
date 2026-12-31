---
title: 快速上手
keywords: NanoKVM, Remote desktop, Lichee, PiKVM, RISCV, tool
update:
  - date: 2024-12-5
    version: v0.1
    author: BuGu
    content:
      - Release docs
---

## 开箱

![](./../../../assets/NanoKVM/unbox/PCIe_unbox.jpg)

NanoKVM-PCIe 包装内包含主机, 半高 PCIe 挡板, 两条 USBA-C线缆, 一条 HDMI 线缆, 一根天线, 16P 公对母排线, 4P 母对母排线和一把小螺丝刀
主机上包含杜邦跳线(2+4P), SMA 天线座

注: 上图是 NanoKVM-PCIe 带WiFi 带PoE 版本,不带 WiFi 版本会少一根天线, 挡板上少 SMA 天线座

## 接口介绍

![](./../../../assets/NanoKVM/unbox/PCIe_new_interface.jpg)

老版本的内测硬件两个USB-C口左右相反，参照一下图示，具体以到手后挡板标识为准

![](./../../../assets/NanoKVM/unbox/PCIe-Interface1.jpg)

![](./../../../assets/NanoKVM/unbox/PCIe-Interface2.jpg)

## 供电

+ NanoKVM-PCIe 有多种供电选择: USB HID直接供电, USB PWR IN辅助供电, PCIe 插槽取电, PoE 供电(选配) 请任选一种即可, 同时存在多路供电不会干扰 NanoKVM-PCIe 的运行,请至少使用一路供电

注: 如果需要USB HID直接供电,则需要在BIOS中设置主板关机 USB 常供电，否则会影响远程开机功能

注: NanoKVM-PCIe USB-PWR-IN CC 接口下拉5.1K电阻，可使用正规 PD 充电头供电。部分劣质PD电源存在烧坏 NanoKVM-PCIe 的风险。

## 安装

安装前先给被控主机关机断电、把输出设成 1920×1080，NanoKVM-PCIe 的 HDMI 输入最高只支持 1080P@60，主机输出 2K/4K 时网页里很可能一直黑屏。

> ❗请确保装入PCIe卡槽后 NanoKVM-PCIe 的按键可以正常按下并抬起，否则可能导致NanoKVM无法启动或功能异常

### 接线

![NanoKVM-PCIe 挡板上的四个接线口：USB-HID、HDMI、网口、PWR-IN](./../../../assets/NanoKVM/unbox/PCIe-bracket-ports.webp)

1. 用附赠的 USB C to A 数据线，把挡板上丝印 `USB-HID` 的 Type-C 接到远程主机的 USB-A 口。

2. 使用附赠的 HDMI 线缆，把挡板上的 HDMI 口接到主机的 HDMI 输出口。

3. 使用网线把挡板上的网口连接到路由器/交换机；如果您购买的是 Wifi 版本，也可以参照下文 WiFi 配网流程进行网络配置。

4. 要给 NanoKVM-PCIe 单独供电时，用 5V 电源接挡板上丝印 `PWR-IN` 的 Type-C。

> 注：部分批次 `USB-HID` 与 `PWR-IN` 左右互换，以挡板丝印为准。

5. 接 ATX 电源控制（需要远程开关机才接）

主机电源远程控制就是"接管"机箱电源键：模拟按下开关，并把读到的 LED 状态同步到网页。

**主板侧**：把主板上原本接机箱开机键的 9 针排线拔下来，用送的排线插到 NanoKVM-PCIe 上右边红框的位置，9 针里有一针是缺的，对着缺口插。

**机箱侧**：把机箱开机键引出的线插到左边红框的位置。`POWER SW`、`RESET SW` 不分正反；`POWER LED±`、`HDD LED±` 分正反。

![NanoKVM-PCIe 九针接口：左边接机箱、右边接主板](./../../../assets/NanoKVM/unbox/PCIe-atx-left-right.webp)

只接主板侧也能远程开关机，只是机箱上的电源键会失效。

注：
+ 上图左侧空着的地方是为了演示才拔掉排线的，正常使用不需要拔——这部分排线出厂时已经接好；
+ NanoKVM-PCIe 不会监控 HDD 状态。

早期部分用户购买的NanoKVM-PCIe配套全高PCIe挡板在安装上可能存在过长的问题，请使用较长螺丝固定（注意不要太用力）或购买`外径7mm、内径4.2mm、高度3mm`规格的垫圈。若安装仍然存在困难，请联系淘宝/速卖通客服，或者support@sipeed.com邮箱获取支持

## WiFi 配网

> ⚠️ **注意：本节配图均为示意，二维码为淘宝商品链接，密码和 IP 非真实值，实际以设备屏幕为准。**

仅带 WiFi 模块的 NanoKVM-PCIe 支持这个流程。没有选配 WiFi 模块的版本无法配网，OLED 主界面上的 WiFi 图标位置会显示 `--`。

没有网线时，可以让 NanoKVM-PCIe 临时创建一个热点。用手机连上热点后，在手机页面里填写 NanoKVM-PCIe 要接入的 WiFi 名称和密码即可。开始前准备好：手机、要接入的 WiFi 名称和密码，以及包装里附赠的小螺丝刀。

### 进入配网模式

给 NanoKVM-PCIe 上电，等 OLED 显示主界面。用附赠的小螺丝刀按住 PCIe 面板上的 `BOOT` 小孔约 2 秒后松开，OLED 会显示 `WiFi AP is Starting..`。

> 按住约 2 秒就松开。持续按住约 10 秒会重置设备密码。

![NanoKVM-PCIe 面板上的 BOOT 小孔位置，红框标出](./../../../assets/NanoKVM/unbox/wifi-boot-button.webp)

![OLED 显示 WiFi AP is Starting..](./../../../assets/NanoKVM/unbox/oled-wifi-ap-starting.webp)

### 让手机连接 NanoKVM 热点

等 OLED 显示 `WiFi` / `AP:` 二维码，用手机相机扫码。

![OLED 显示 WiFi AP 二维码](./../../../assets/NanoKVM/unbox/oled-wifi-ap-qr.webp)

手机上会弹出连接提示，按提示加入 `NanoKVM` 热点。

![手机提示加入 NanoKVM 热点](./../../../assets/NanoKVM/unbox/wifi-phone-join-ap.webp)

如果手机没有加入热点：在配网界面短按 `BOOT`，等 OLED 显示 `SSID:` / `PASS:`。然后到手机 WiFi 列表里手动连接 `NanoKVM`，密码填屏幕 `PASS:` 下方显示的数字。每次配网都会生成新的随机 AP 密码，以当前屏幕为准。

![OLED 显示 AP 的 SSID 和 PASS](./../../../assets/NanoKVM/unbox/oled-ap-ssid-pass.webp)

### 打开配置页面

手机连上热点后，OLED 会显示 `Web:` 二维码。用手机扫描该二维码，按手机提示打开配置页面。

![OLED 显示 Web 二维码](./../../../assets/NanoKVM/unbox/oled-web-qr.webp)

如果打不开页面：先关闭手机的移动数据再试。仍不行时，在配网界面短按 `BOOT` 切到 `Config IP:` 页面，然后用手机浏览器打开屏幕上的 IP 地址。

![OLED 显示 Config IP 页面](./../../../assets/NanoKVM/unbox/oled-config-ip.webp)

### 填写要连接的 WiFi

在配置页面填写 **NanoKVM-PCIe 要连接的 WiFi** 名称（SSID）和密码，点 `Ok`。这里填的是设备要接入的 WiFi，不是刚才手机连接的 `NanoKVM` 热点。

![NanoKVM-PCIe WiFi 配置页面，点击 Ok](./../../../assets/NanoKVM/unbox/wifi-config-form.webp)

页面提示成功后，按钮会显示 `Finished`。

![WiFi 配置完成页面，按钮显示 Finished](./../../../assets/NanoKVM/unbox/wifi-config-success.webp)

OLED 会自动退出配网界面，回到主界面。看到以 `W` 开头的 IP，就说明已经接入 WiFi。

![OLED 主界面显示以 W 开头的 WiFi IP](./../../../assets/NanoKVM/unbox/oled-wifi-success.webp)

> 连接失败时，OLED 会重新显示 WiFi AP 二维码，手机重新连接 `NanoKVM` 热点后再试。要退出配网界面，长按 `BOOT` 约 2 秒。

## 更新

### 更新应用

新的应用往往带来更多功能或修复某些重要漏洞，建议您将 NanoKVM 应用更新到最新版本，具体操作方式请参考 [更新应用](https://wiki.sipeed.com/hardware/zh/kvm/NanoKVM/system/updating.html)。

2.1.1 及后续版本更新记录：[应用更新记录](https://github.com/sipeed/NanoKVM/blob/main/CHANGELOG.md)

## 基础操作

### 如何获取IP地址

Full版NanoKVM自带OLED显示屏，联网之后会在显示屏显示IP地址；

WiFi 版本 NanoKVM-PCIe ETH 和 WiFi 获取的 IP 将会交替出现, 如图: IP前有'E'的是ETH IP; 有'W'的是 WiFi 获取的IP

![](./../../../assets/NanoKVM/unbox/wifi9.jpg)

### 查看远程桌面

浏览器直接输入获取的IP，进入登录页面，默认账号密码为admin、admin，登录后建议修改密码, 并更新最新的应用
![](./../../../assets/NanoKVM/unbox/unbox_9.png)

注: 建议使用Chrome浏览器，其他浏览器可能出现无法显示画面或无法操作键鼠等兼容性问题

注：少数版本可能存在无法访问网页/登录后崩溃的情况，请拔出HDMI接口后重新上电，更新为最新的应用后再插入HDMI

### ATX电源控制

如果连接了电源控制接口,可以在网页远程控制电脑启动

+ 网页端提供电源灯状态指示, 电源和重启按钮功能, 不能监控到HDD硬盘灯状态

