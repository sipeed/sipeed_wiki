---
title: 快速上手
keywords: NanoKVM-Air, NanoKVM-Air+, 快速上手, 开箱, 接口, 连接, 网络配置, 管理员账户, 登录, 浏览器
---

NanoKVM-Air 和 Air+ 的接线与配网步骤相同。下面把你要远程操作的电脑称为**被控电脑**。你可以用另一台电脑、平板或手机打开浏览器，查看被控电脑的画面并操作键鼠。

## 开箱

![从左到右依次为 HDMI 线、主机和两根 USB-A 转 USB-C 线](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-unbox.webp)

取出主机、一根 HDMI 线和两根 USB-A 转 USB-C 线。首次连接用到 HDMI 线和其中一根 USB 线，另一根可留作辅助供电。

## 接口介绍

![NanoKVM-Air 背面接口及用途：ETH 用于有线联网，IN 采集 HDMI 画面和声音，HID 提供供电及键鼠和虚拟 USB 功能，PWR 用于 5 V 辅助供电，ATX 用于选配的远程电源控制配件](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-ports.jpg)

## 使用前准备

- 确认被控电脑有 HDMI 输出和 USB 接口。如果电脑没有 USB-A 口，请为 `HID` 准备支持数据传输的 USB-C 线或转接头。
- 选择联网方式。有线连接需要一根网线，无线配网需要一部能扫码的手机和路由器的 Wi-Fi 密码。
- 在控制端准备好浏览器，建议使用近期版本的 Chrome 或 Edge。

## 连接设备

![NanoKVM-Air 接线图：网线从路由器或交换机接入 ETH，被控电脑的 HDMI 输出接 IN，USB 数据线接 HID](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wiring.jpg)

1. 用 HDMI 线连接被控电脑的 HDMI 输出和 Air 的 `IN` 口。
2. 用 USB 数据线连接被控电脑与 Air 的 `HID` 口。使用随附的线缆时，USB-A 端插电脑，USB-C 端插 Air。打开被控电脑，Air 的屏幕应亮起。
3. 如果希望电脑关机后 Air 仍能在线，用第二根 USB 线将 `PWR` 口接到独立的 5 V USB 电源适配器。
4. 等待小屏进入概览页。左侧的 `RES` 显示输入分辨率。尚未联网时可以先不管 IP，浏览器还没打开画面时，`FPS` 显示 `--` 属于正常现象。

> 如果屏幕不亮，请确认被控电脑已开机、USB 线接在 `HID` 口，或为 `PWR` 口接入独立电源。

## 网络配置

网线和 Wi-Fi 任选一种即可。**已经通过网线拿到 IP 地址时，可以直接跳到“基本远程控制”。**

### 使用网线

1. 用网线连接 Air 的 `ETH` 口和路由器的 LAN 口，也可以接到交换机。
2. 等待路由器自动分配地址。在小屏概览页左侧找到 `IP`，记下它后面的地址。

![小屏概览页，左侧第一行是 IP 地址](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-overview.png)

如果想在有线连接下添加 Wi-Fi，先按“基本远程控制”中的步骤登录。展开网页顶部工具栏，点齿轮 → **网络** → **无线网络** → **选择网络**，选中目标 Wi-Fi，输入密码后点**加入**。已有连接时，入口显示为**切换网络**。

### 使用 Wi-Fi

配网时保持 Air 供电。**第一次扫码加入 Air 的临时热点，第二次扫码打开配网页。** 请使用自己设备上的二维码。下方截图使用示例网络名称，已遮挡小屏上的地址、密码和二维码。

#### 从概览页进入 Wi-Fi 设置

<video src="./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-open-settings.mp4" poster="./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-recording-cover.png" autoplay loop muted playsinline controls></video>

蓝色圆点标出触摸位置，圆点移动表示手指滑动。

1. 在概览页长按，直到出现带白框的 `KVM Inform`。如果屏幕已熄灭，先轻触唤醒。
2. 向左滑到齿轮图标，轻点齿轮。如果先看到立方体图标，再向左滑一次。
3. 在 `Settings` 页轻点左侧的 `Wi-Fi` 卡片。进入 `Wi-Fi Setting` 后，如果开关没有完整显示，向左滑动。
4. 先查看 `Wi-Fi IP`，`--` 表示还未取得无线地址。若已连上目标 Wi-Fi，记下地址后进入“基本远程控制”。首次配网时，如果 `Wi-Fi` 开关处于关闭状态，轻点打开。看到 `1. Connect to AP` 后，用手机继续配网。

#### 用手机配网

1. 用手机扫 **`1. Connect to AP`** 上的二维码，确认加入临时热点。也可以在手机的 Wi-Fi 列表中选择小屏显示的热点，输入同一张卡片上的密码。手机若提示此网络无法上网，选择保持连接。

![第一张卡片用于连接 Air 的临时热点](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-hotspot.png)

2. 手机加入热点后，小屏会切换到 **`2. Access website`**。用手机再扫一次码，或在浏览器地址栏输入这张卡片上的完整地址。配网完成前请留在小屏的 Wi-Fi 设置页。

![第二张卡片用于在手机浏览器中打开配网页](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-setup-page.png)

> 如果浏览器提示证书不受信任，请确认手机仍连接着 Air 的热点，且地址栏中的 IP 与第二张卡片一致。无法确认时请停止访问。

3. 在「附近的网络」中选择 Air 要加入的 Wi-Fi。找不到时，点「重新扫描」或用「手动输入」填写网络名称。

4. 输入目标 Wi-Fi 的密码，点**连接该网络**。临时热点密码只用于第 1 步。

5. 页面提示“凭据已提交”后，将手机切回刚才选择的 Wi-Fi。临时热点会关闭，配网页断开是正常现象。

| 选择网络 | 输入密码 | 凭据已提交 |
| --- | --- | --- |
| ![配网页上的附近无线网络列表](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-provision-list.png) | ![输入目标 Wi-Fi 密码并提交](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-provision-password.png) | ![配网页提示凭据已提交](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-provision-submitted.png) |

6. 查看小屏上的 **`Wi-Fi IP`**。当 `--` 变为数字地址时，说明配网成功。记下这个地址，下一步用它访问 Air。

![无线连接成功后 Wi-Fi IP 卡片会显示地址](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-joined.png)

#### 无法进入配网时，清除旧网络

如果 Air 一直尝试连接旧 Wi-Fi，或你需要从小屏重新配网，可以清除已保存的无线配置。

> 清除配置会断开当前 Wi-Fi。正在通过无线网络操作 Air 的用户会失去连接，请在设备旁操作。

1. 在 `Wi-Fi Setting` 页向左滑到最右侧，找到圆形箭头卡片。

![Wi-Fi 开关右侧的圆形箭头用于清除已保存的无线配置](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-wifi-reset.png)

2. 轻点圆形箭头。等待 `Wi-Fi IP` 变为 `--`，开关回到关闭状态。向左滑动，重新找到开关。然后打开 `Wi-Fi` 开关，等小屏出现 `1. Connect to AP`，再从“用手机配网”开始。

## 基本远程控制

1. 让控制端和 Air 接入同一局域网。在浏览器地址栏输入前面记下的 IP 地址。使用 Wi-Fi 时，请用 `Wi-Fi IP`，临时热点的配网地址此时已失效。如果出现证书提示，请先核对设备地址。

2. 首次访问时，在“创建管理员账户”页面为 `admin` 设置密码。密码至少 8 个字符，须包含大写英文字母（`A–Z`）、小写英文字母（`a–z`）和英文标点（如 `!`）。再次输入相同密码，点击**创建管理员**。如果已看到登录页，直接进行下一步。

![首次访问时设置管理员密码](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-setup-admin.webp)

3. 在登录页输入管理员密码，点击**登录**。首次登录可点击“开始引导”了解工具栏，也可点击“跳过”。

![使用刚设置的管理员密码登录](./../../../assets/NanoKVM/air/quick_start/nanokvm-air-login.webp)

4. 看到被控电脑的画面后，移动鼠标，确认远端光标跟随移动。在被控电脑上打开空白文本框，输入几个字符，确认键盘正常。

## 安全建议

- 首次访问时，浏览器可能提示设备使用自签名证书。请在可信网络中核对设备地址，确认访问的是自己的 Air 后再继续。
- 妥善保存管理员密码。
- 不要把管理页面直接暴露到公网。
- 请使用符合认证标准的 5 V 电源适配器和线缆。
