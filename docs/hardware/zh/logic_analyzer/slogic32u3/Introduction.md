---
title: SLogic32U3 简介
keywords: LogicAnalyzer, SLogic, SLogic32U3, USB3.2, 10Gbps, sigrok, SLogicView, SLogicWeb, ngscopeclient, 逻辑分析仪
update:
  - date: 2026-11-29
    version: v0.9
    author: Zepan
    content:
      - 上位机介绍改为网页版 SLogicWeb 在前，并注明浏览器可能跑不满速、满速采集用 SLogicView 等原生上位机
      - ADC 模组的输入范围改按四档量程表述：±16 / ±8 / ±4 / ±2 V
  - date: 2026-11-10
    version: v0.8
    author: Sipeed
    content:
      - 系列对比表 16U3 的 Easy OTA 改为 Y
      - USB 接口行分别标注 Gen2 10 Gbps 与 Gen1 5 Gbps
      - USB2.0 说明限定为采集
  - date: 2026-11-10
    version: v0.7
    author: Sipeed
    content:
      - 校正系列对比表中 16U3 的实际数据流速为 3.2 Gbps（400 MB/s）
  - date: 2026-11-10
    version: v0.6
    author: Sipeed
    content:
      - 移除 USB 2.0 HS 接口描述，明确 16U3 / 32U3 仅支持 USB3
  - date: 2026-11-09
    version: v0.4
    author: Sipeed
    content:
      - 相关链接新增固件在线升级工具
  - date: 2026-10-06
    version: v0.3
    author: Sipeed
    content:
      - 拆出独立的快速上手页，简介只保留产品与规格
      - 按 SLogic 2.0.0 发布内容更新上位机清单与生态说明
      - 校正数字信号带宽、探头线、ADC 模组等参数表述
  - date: 2026-09-30
    version: v0.1
    author: Sipeed
    content:
      - 初始化文档
---

# 简介

---

## 简介

SLogic32U3 是 Sipeed SLogic 系列的旗舰逻辑分析仪，也是全球首款采用 USB3.2 Gen2 接口的逻辑分析仪。它在 59×51×13 mm 的 CNC 铝合金外壳中实现 32 通道高速 Stream 采集：1400M@4CH、800M@8CH、400M@16CH、200M@32CH，**输入数字信号带宽高达 350 MHz**。

依托 USB3.2 Gen2 接口与板载 2 Gbit DDR3 弹性缓存，实际可持续回传 800 MB/s（6.4 Gbps），波形直接流入电脑内存甚至硬盘，不再受设备端缓存深度限制。数字输入支持 0~10 V 范围、0~6 V 可调阈值，并可选配 4 通道 ADC 模组，让同一台设备兼具采样示波器能力。

上位机方面，最快上手的是免安装的网页版 **SLogicWeb**（[slogic.sipeed.com](https://slogic.sipeed.com)）：浏览器打开就能采集，连安卓手机都能用。浏览器的处理效率有限，高采样率、多通道时可能跑不满 800 MB/s（6.4 Gbps）的满速数据率，所以网页版只适合快速调试；需要满速采集时，请用官方提供的原生上位机 SLogicView、ngscopeclient 或 sigrok-cli。

![SLogic32U3 产品](./assets/DCIM/SLogic32U3-hero.jpg)

> 🎉 **SLogic32U3 正在众筹！** 欢迎到 [Kickstarter](https://www.kickstarter.com/projects/sipeed/slogic32u3-the-worlds-first-10gbps-usb32-logic-analyzer?ref=e0astc) 支持我们。

> 第一次拿到设备，请看[快速上手](./Quick_Start.md)。

---

## 特点与规格

### 核心特性

1. **USB3.2 Gen2 高速接口**：全球首款 USB3.2 Gen2 逻辑分析仪，接口规范速度 10 Gbps，配合板载 2 Gbit DDR3 弹性缓存，**实际可持续回传 800 MB/s（6.4 Gbps）**，在高通道数下仍维持高采样率。
2. **32 通道 / 最高 1400 MSa/s**：1400M@4CH、800M@8CH、400M@16CH、200M@32CH，覆盖从单总线调试到多路并行总线分析。
3. **350 MHz 数字信号带宽**：足以应对 SD UHS-I、eMMC HS200、Octal-SPI 等高速总线。
4. **可调阈值 + 宽输入范围**：数字输入 0~10 V，逻辑阈值 0~6 V 可调（步进 0.1 V），适配 1.2V / 1.8V / 2.5V / 3.3V / 5V 等多种逻辑电平。
5. **Mini-HDMI 同轴屏蔽探头**：32 通道分为 4 组、每组 8 通道合并到 1 个 Mini-HDMI 接口，15 cm 同轴屏蔽线相比普通杜邦线显著改善高速信号完整性。
6. **可选 ADC → 示波器**：选配 4 通道 ADC 模组（8-bit，100 MSa/s，模拟带宽 10 MHz，四档量程 ±16 / ±8 / ±4 / ±2 V），同一台设备兼作采样示波器，实现混合信号观测。
7. **免安装网页版 + 多套原生上位机**：网页版 **SLogicWeb** 无需安装，连安卓手机都能用，适合快速调试；需要满速采集时用原生上位机 SLogicView（首选）、ngscopeclient、sigrok-cli。
8. **支持 Easy OTA**：固件可在线升级。

### 技术规格

| 项目 | 规格 |
| :--- | :--- |
| 数字通道数 | 32 |
| 最大采样率 | 1400 MSa/s（4CH） |
| 采样率–通道梯度 | 1400M@4CH · 800M@8CH · 400M@16CH · 200M@32CH |
| 数字信号带宽 | 350 MHz |
| USB 接口 | USB3.2 Gen2（10 Gbps）/ Gen1（5 Gbps） |
| 实际数据流速 | 800 MB/s（6.4 Gbps） |
| 数据流 FIFO 缓存 | 2 Gbit DDR3 |
| 采集模式 | Stream（流式实时回传），采样深度受电脑内存/硬盘限制 |
| 输入电压范围 | 0 ~ 10 V |
| 可调阈值 (Vth) | 0 ~ 6 V，步进 0.1 V（低于 Vth 判为 0，高于判为 1） |
| 输入阻抗 | 100 kΩ（数字输入） |
| 触发能力 | 多通道 / 多边沿组合（SLogicView、sigrok-cli） |
| 可选 ADC 模组 | 4 通道，8-bit，100 MSa/s，模拟带宽 10 MHz，四档量程 ±16 / ±8 / ±4 / ±2 V（最大 ±16 V） |
| 接口/连接器 | 4 × Mini-HDMI（HDMI Type-C 1.4，每口 8 通道，同轴屏蔽） + USB-C |
| 探头线 | 15 cm 同轴屏蔽线 + 特氟龙杜邦线 |
| 供电 | USB 供电，额定 5 V @ 65 mA |
| 外壳 / 尺寸 | CNC 铝合金，59 × 51 × 13 mm |
| 兼容软件 | 网页版 SLogicWeb、SLogicView、ngscopeclient、sigrok-cli；另有社区上位机 ALL LOGIC |
| 支持系统 | Windows 10/11 x64、Linux x86_64、macOS (Apple Silicon)、Android（浏览器） |
| Easy OTA | 支持 |

### 生态兼容一览

网页版 SLogicWeb 打开 [slogic.sipeed.com](https://slogic.sipeed.com) 即用；原生上位机随 [SLogic 发布包](https://github.com/sipeed/SLogic/releases/latest) 一同提供：

| 上位机 | 定位 | 适合 |
| - | - | - |
| **SLogicWeb（网页版）** | 浏览器直接用，**免安装**，最快上手；可能跑不满速 | **快速调试**、**安卓手机**、不想装软件 |
| **SLogicView** | Sipeed 自研维护的原生图形界面，**满速采集用它** | 需要满速、长时间采集 |
| **ngscopeclient** | GPU 加速、Filter Graph、混合信号 | 高级分析、配合 ADC 示波器模式 |
| **sigrok-cli** | 命令行 | 自动化 / CI / 无头采集 / AI Agent |
| ALL LOGIC | 社区优秀上位机，基于 DSView 二次开发 | 熟悉 DSView / DSLogic 的用户 |

详细用法与选择建议见[软件使用指南](./Software_User_Guide.md)。

### SLogic 系列对比

| 属性 | SLogic Combo8 | SLogic16U3 | SLogic32U3 |
| - | - | - | - |
| USB 版本 | USB2.0 HS | USB3.2 Gen1 x1 | USB3.2 Gen2 x1 |
| 数字采样通道 | 8 | 16 | 32 |
| 最大采样率 | 80M | 800M | 1400M |
| 典型组合（stream） | 80M@4CH, 40M@8CH | 800M@4CH, 400M@8CH, 200M@16CH | 1400M@4CH, 800M@8CH, 400M@16CH, 200M@32CH |
| 实际数据流速 | 320 Mbps | 3.2 Gbps（400 MB/s） | 6.4 Gbps（800 MB/s） |
| 数据流 FIFO 缓存 | 48 Kibit SRAM | 128 Kibit BSRAM | 2 Gbit DDR3 |
| 数字信号带宽 | 40 MHz | 200 MHz | 350 MHz |
| Probe Cable | 杜邦线 | 同轴线 + 杜邦线 | 15 cm 同轴线 + 特氟龙杜邦线 |
| 兼容 Sigrok | Y | Y | Y |
| 可调阈值 | N | Y | Y |
| Easy OTA | N | Y | Y |
| 外壳材质 | 塑料 | 铝合金 | 铝合金 |
| 额外特性 | DAP-Link, CK-Link, 4 路 UART | — | 可扩展 ADC → 示波器 |
| 尺寸 | 20x40x10mm | 40x40x10mm | 59x51x13mm |

> USB2.0 采集仅适用于 SLogic Combo8。

---

## 产品图

- 尺寸：59 × 51 × 13 mm
- 外壳：CNC 铝合金，表面散热齿

**顶面 / 底面**

<div style="display: flex; flex-wrap: wrap; gap: 12px; width: 100%;">
  <img src="./assets/MISC/view-top.jpg" style="width: 48%;">
  <img src="./assets/MISC/view-bottom.jpg" style="width: 48%;">
</div>

**正面：4 组 Mini-HDMI 通道口（标号 0 ~ 3）**

![正面视图](./assets/MISC/view-front-mini-hdmi.jpg)

**背面：USB-C 接口、ACT 指示灯、MODE 小孔按键**

![背面视图](./assets/MISC/view-rear-usb-c.jpg)

**左侧 / 右侧**

<div style="display: flex; flex-wrap: wrap; gap: 12px; width: 100%;">
  <img src="./assets/MISC/view-left.jpg" style="width: 48%;">
  <img src="./assets/MISC/view-right.jpg" style="width: 48%;">
</div>

### 机身尺寸

![SLogic32U3 尺寸图](./assets/MISC/dimensions.jpg)

### 结构爆炸图

![SLogic32U3 爆炸图](./assets/MISC/exploded-view.jpg)

---

## 相关链接

- 购买（独立站）：https://shop.sipeed.com/store/SLogic32U3
- 网页版上位机：https://slogic.sipeed.com
- 固件在线升级：https://slogic.sipeed.com/ota/
- 支持邮箱：support@sipeed.com
- QQ 群：**932085922**
- 社区（Discord）：[discord.gg/V4sAZ9XWpN](https://discord.gg/V4sAZ9XWpN)
- X：[@SipeedLab](https://x.com/SipeedLab)
- GitHub（SLogic 上位机）：https://github.com/sipeed/SLogic
- GitHub（网页版 SLogicWeb）：https://github.com/sipeed/SLogicWeb
- GitHub（libsigrok slogic-dev 分支）：https://github.com/sipeed/libsigrok/tree/slogic-dev
- Sipeed GitHub：https://github.com/sipeed
