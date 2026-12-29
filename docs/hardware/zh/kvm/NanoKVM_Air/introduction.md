---
title: NanoKVM-Air
keywords: NanoKVM-Air, NanoKVM-Air+, RISC-V, IP-KVM, HDMI, 1080P60, 有线网口, 双频 Wi-Fi, 触摸屏, MCP, Tailscale, 远程控制, 迷你, 低成本
---

## 简介

![NanoKVM-Air 手持外观，屏幕显示 IP、mDNS、分辨率与帧率](./../../../assets/NanoKVM/air/introduction/nanokvm-air-hero.webp)

NanoKVM-Air 是一款掌心大小的低成本 IP-KVM，机身 48.8 × 42.1 × 24.3 mm，重约 40 g。它同时提供 RJ45 有线网口和 2.4/5 GHz 双频 Wi-Fi，支持最高 1080P60 的浏览器直控，配有 1.47 英寸触摸屏，并内置 MCP 与 Tailscale。在同样带网口、双频 Wi-Fi 和触摸屏，并支持 1080P60 画面的同类产品里，它的定价更亲民。

被控电脑只要有 HDMI 输出和 USB 接口，接上 NanoKVM-Air 后，就能在浏览器里远程操作，不用安装任何软件。即使系统卡死、断网，或者还没进入系统，也能查看 BIOS/UEFI、挂载 ISO 镜像（系统安装镜像）重装系统；配合选配的 ATX 电源复位小板（接主板排针）或手指机器人，还能远程开机、重启。

## 使用场景

从家里的电脑到机房的服务器，NanoKVM-Air 都能用浏览器远程操作。下面是几种最常见的场景。

### 服务器与 HomeLab

服务器和 HomeLab 设备通常 24 小时开机，出了问题却不一定有人在旁边。NanoKVM-Air 通过网口直连，再配合选配的 ATX 电源复位小板或手指机器人，即使被控电脑已经关机或系统卡死，也能远程开机、硬重启。独立 5V USB-C 辅助供电让 Air 在被控电脑关机后继续保持在线，随时都能连回来。

![NanoKVM-Air 放在 HomeLab 机柜中，屏幕显示 IP 和帧率，旁边是交换机和服务器](./../../../assets/NanoKVM/air/introduction/nanokvm-air-homelab.webp)

### 台式机、办公电脑与没有网线的房间

NanoKVM-Air 放在电脑旁几乎不占地方（48.8 × 42.1 × 24.3 mm，约 40 g）。1.47 英寸触摸屏上能直接看到 IP、分辨率、帧率和网速。RJ45 网口和 2.4/5 GHz 双频 Wi-Fi 都在，不用在“纯网口版”和“纯无线版”之间二选一。有网线就插网口，1080P60 满载约 1.4 W；书房、客厅电视柜或角落机柜拉不了网线，就用 Wi-Fi，扫一下屏幕上的二维码就能配好网络，满载约 1.7 W。浏览器打开就能看到 1080P60 画面并直接操作，被控电脑上不用装任何软件。

![NanoKVM-Air 接上网线和 HDMI 线，旁边是笔记本电脑（场景示意）](./../../../assets/NanoKVM/air/introduction/nanokvm-air-network-wired.webp?v=2)

### 系统蓝屏、BIOS 与远程装机

系统蓝屏、卡死、反复重启停在 BIOS，或者被控电脑自身的网络断了，装在它上面的远程软件往往也会跟着失灵。NanoKVM-Air 独立于被控系统运行：只要它还有电、有网，就能在浏览器里看到 1080P60 画面，使用双向音频和虚拟 USB 外设，进 BIOS/UEFI 调整设置，或者挂载 ISO 镜像重装系统。

![通过浏览器远程查看被控电脑的 BIOS 界面，NanoKVM-Air 放在显示器支架上](./../../../assets/NanoKVM/air/introduction/nanokvm-air-browser-control.webp?v=3)

### AI Agent 操作真实电脑

除了自己用浏览器操作，也可以把 NanoKVM-Air 交给 AI。它原生支持标准 MCP（Model Context Protocol，模型上下文协议）：Workmate、Codex、Claude 或自研智能体都能接入。AI 通过真实硬件看屏幕、发键鼠指令，被控电脑上同样不用装任何软件，连 BIOS 和锁屏界面也能接管。

![NanoKVM-Air MCP 示意：Workmate/Codex 通过 MCP 控制 NanoKVM-Air，再由 USB 键鼠和 HDMI 画面控制被控电脑；目标机零安装、完全隔离，真硬件级键鼠与开关机，标准协议开箱对接](./../../../assets/NanoKVM/air/introduction/nanokvm-air-mcp.webp)

> ⚠️ MCP 默认关闭。启用后，任何持有服务地址和 API 密钥的 AI 工具都能读屏并发送键鼠操作，效果等同于直接操作被控电脑。请只在可信网络中使用，不要把它暴露到公网，并妥善保管 API 密钥。

### 出门在外，也能远程访问

不在家或不在公司时，最怕电脑出问题却连不上。NanoKVM-Air 内置 Tailscale（点对点组网服务），不用公网 IP 或端口映射，在外也能安全访问；配合选配的 ATX 电源复位小板或手指机器人，还能远程开机、重启。

![手指机器人安装在台式机电源键旁，NanoKVM-Air 放在机箱上（场景示意）](./../../../assets/NanoKVM/air/introduction/nanokvm-air-fingerbot.webp)

## 型号与参数

| 项目 | NanoKVM-Air / NanoKVM-Air+ |
| --- | --- |
| 网络连接 | RJ45 有线网口 + 2.4/5 GHz 双频 Wi-Fi |
| 视频采集 | HDMI 输入，最高 1920 × 1080 @ 60 fps，H.264 硬件编码；浏览器直控，延迟约 60–100 ms |
| 主控与系统 | 1.2 GHz RISC-V 主核 + 600 MHz RISC-V MCU · 完整 Linux |
| 内存与存储 | **Air**：128 MB DDR3 + 16 GB 存储<br>**Air+**：256 MB DDR3 + 32 GB 存储 |
| 屏幕交互 | 1.47 英寸 IPS 触摸屏（320 × 172） |
| 双向音频 | 支持（HDMI 立体声 + 虚拟 USB 麦克风） |
| 异地组网 & AI | 内置 Tailscale + 原生 MCP 服务 |
| 断电开机 | 选配 ATX 电源复位小板或手指机器人；5V USB-C 辅助供电 |
| 尺寸与重量 | 48.8 × 42.1 × 24.3 mm，约 40 g |
| 虚拟 USB 设备 | 键盘、鼠标、虚拟 U 盘、虚拟网卡、虚拟 USB 麦克风 |
| 接口 | 1 × RJ45；1 × HDMI 输入；3 × USB-C（键鼠/供电、5V 辅助供电、ATX/手指机器人扩展） |
| 典型功耗 | 1080P60 + Wi-Fi 约 1.7 W；有线约 1.4 W；空闲约 1.2 W |

## 外观与尺寸

![NanoKVM-Air 三视图与尺寸（含背面 IN、ETH、HID、PWR、ATX 丝印）](./../../../assets/NanoKVM/air/introduction/nanokvm-air-three-view-zh.svg)

正面是 1.47 英寸触摸屏；背面是 RJ45 网口、HDMI 输入和 3 个 USB-C 接口。背面丝印标出了每个接口的用途：IN（HDMI 输入）、ETH（网口）、HID（键鼠/供电）、PWR（5V 辅助供电）和 ATX（ATX/手指机器人扩展）。整机宽 45.4 mm（机身宽 42.1 mm），高 24.3 mm，深 48.8 mm。

## 软硬件资源

- [NanoKVM-Air GitHub 仓库](https://github.com/sipeed/NanoKVM-Air)

## 购买入口

NanoKVM-Air 和 NanoKVM-Air+ 当前处于早鸟预售阶段，具体价格和发货安排以官方预购页面为准。

- [NanoKVM-Air 预购页面](https://sipeed.com/nanokvm-air/)

## 产品反馈

使用中遇到问题或有改进建议，欢迎通过以下渠道反馈：

- [GitHub Issues](https://github.com/sipeed/NanoKVM-Air/issues)
- [Discord](https://discord.gg/V4sAZ9XWpN)
- 邮箱：[support@sipeed.com](mailto:support@sipeed.com)
- QQ 交流群：703230713
