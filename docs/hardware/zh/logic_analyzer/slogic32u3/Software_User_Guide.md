---
title: SLogic32U3 软件使用指南
keywords: SLogic32U3, SLogicView, SLogicWeb, ALL LOGIC, DSView, ngscopeclient, sigrok-cli, WebUSB, 协议解码, 固件升级, OTA
update:
  - date: 2026-11-29
    version: v0.8
    author: Zepan
    content:
      - 上位机选择改为网页版 SLogicWeb 排在最前，并注明浏览器可能跑不满速、满速采集用 SLogicView 等原生上位机
      - 按 SLogicWeb 当前版本重写网页版一节，界面截图与操作步骤换成新版中文界面
      - 新增「配合 ADC 模组看模拟波形」：启用模拟通道、确认增益档、阈值与采样率、测量与触发，配样例波形截图
      - 新增「让 AI 智能体操作网页版」：复制提示词接入、操作权限与批准
      - 上位机选择表、已知限制、接入 AI Agent 一节同步补充网页版的 ADC 与智能体能力
  - date: 2026-11-10
    version: v0.7
    author: Sipeed
    content:
      - 明确 ADC 与数字采集可同时进行
  - date: 2026-11-10
    version: v0.6
    author: Sipeed
    content:
      - 修正英文版固件章节「无需下载」与下载步骤的表述冲突
  - date: 2026-10-22
    version: v0.4
    author: Sipeed
    content:
      - 新增更新固件章节，接收从硬件使用指南迁移来的升级说明
      - 提示块改为 teedoc 可解析的引用块格式
  - date: 2026-10-06
    version: v0.3
    author: Sipeed
    content:
      - 统一以 SLogicView 为默认上位机，移除 PulseView 相关描述
      - 补齐网页版 SLogicWeb 介绍与界面截图
      - ALL LOGIC 按其 DSView 血统重写，定位为社区优秀上位机
      - 开头新增上位机选择指引，章节按上位机分级重排
  - date: 2026-10-06
    version: v0.2
    author: Sipeed
    content:
      - 按 SLogic16U3 页面结构重构，拆分出独立的软件使用指南
---

# 软件使用指南

SLogic32U3 可以用多套上位机驱动。本页先帮你选，再分别讲各自的用法。硬件接线见[硬件使用指南](./Hardware_Specification.md)，第一次使用见[快速上手](./Quick_Start.md)。

---

## 先选一个上位机

**想最快看到波形，先用网页版 SLogicWeb。** 用 Chrome 打开 [slogic.sipeed.com](https://slogic.sipeed.com)，插上设备就能采集，不用装任何东西。

**需要满速采集，换 SLogicView。** 浏览器的处理效率有限，高采样率、多通道时可能跑不满设备 800 MB/s（6.4 Gbps）的满速数据率，所以网页版只适合快速调试。要跑满标称的采样率组合、做长时间高速采集，请用 SLogicView 等原生上位机。SLogicView 是 Sipeed 自行维护的图形界面，也是原生上位机里的首选。

| 上位机 | 优势 | 适合谁 | 安装 |
| - | - | - | - |
| **SLogicWeb（网页版）** | **免安装、免驱动，支持安卓**；数字、ADC 模拟波形、协议解码同屏；可交给 AI 智能体操作。可能跑不满速 | **快速调试**、手机/平板、配 ADC 模组看模拟波形、想让 AI 代操作 | **无需安装** |
| **SLogicView** | Sipeed 自研维护的原生图形界面，**满速采集用它** | **需要满速、长时间采集的人** | 需安装 |
| **ngscopeclient** | GPU 加速渲染、Filter Graph、混合信号 | 复杂分析；配 ADC 模组当示波器用 | 需安装 |
| **sigrok-cli** | 命令行，可脚本化 | 自动化、CI、无头采集、AI Agent | 需安装 |
| **ALL LOGIC** | 社区优秀上位机，基于 DSView 二次开发 | **熟悉 DSView / DSLogic 的用户** | 需安装 |

> **ALL LOGIC 是社区项目**，在 DreamSourceLab 开源的 DSView 基础上二次开发而成，Sipeed 向其提交过贡献。用惯 DSView 的话会非常顺手。

> **关于"免安装"**：桌面程序都需要下载并安装或解压后运行。真正打开浏览器就能用的只有网页版 **[slogic.sipeed.com](https://slogic.sipeed.com)**。

![支持的平台](./assets/MISC/platforms.webp)

### 下载

全部桌面程序在同一个 Release 里，按平台选对应文件：

| 平台 | 文件后缀 | 运行方式 |
| - | - | - |
| Windows 10/11 x64 | `-windows-x86_64.exe` | 直接运行 |
| Linux x86_64 | `-linux-x86_64.AppImage` | `chmod +x` 后直接运行 |
| macOS (Apple Silicon) | `-macos-arm64.dmg` | 打开 dmg 后可直接运行，也可拖入「应用程序」 |

- GitHub Release（推荐）：https://github.com/sipeed/SLogic/releases/latest
- 下载站（备份镜像）：https://dl.sipeed.com/shareURL/SLogic
- libsigrok 驱动名：`sipeed-slogic-analyzer`

---

## SLogicWeb（网页版）

用 Chrome 打开 **[slogic.sipeed.com](https://slogic.sipeed.com)**，插上设备就能采集，不用下载、不用装驱动，是最快上手的方式。

> ⚠️ **网页版适合快速调试，不保证满速。** 浏览器的处理效率有限，高采样率、多通道时可能跑不满设备 800 MB/s（6.4 Gbps）的满速数据率。需要满速采集时，请改用 [SLogicView](#SLogicView) 等原生上位机。

除了免安装，还有两件事目前在网页版里最省事：

- **接上 ADC 模组看模拟波形**：模拟通道和数字通道、协议解码画在同一条时间轴上，见[配合 ADC 模组看模拟波形](#配合-ADC-模组看模拟波形)。
- **交给 AI 智能体操作**：复制一段提示词给你的 AI，它就能替你设参数、采集、挂解码器、读结果，见[让 AI 智能体操作网页版](#让-AI-智能体操作网页版)。

![SLogicWeb 界面：打开一段 UART 波形并解码](./assets/Screenshots/slogicweb-decode-uart.png)

> 上图：在 SLogicWeb 里打开一段 UART 样例波形并解码。顶部是工具栏（连接设备、采集、打开、保存、智能体等），左侧是通道行，右侧面板分「采集」「测量」「解码器」三页，底部一行会随鼠标位置提示当前可用的操作。

所有数据都在你自己的浏览器里处理，不需要注册账号，波形不会上传。源码在 [github.com/sipeed/SLogicWeb](https://github.com/sipeed/SLogicWeb)。

### 特点

- **免安装、免驱动**：不用下载任何程序，浏览器直接连设备。Linux 需要先配置一次 USB 权限，见[驱动与权限](./Hardware_Specification.html#Linux：udev-规则)。
- **支持安卓**：手机、平板用 Chrome 打开就能采集，适合现场调试。
- **授权记忆**：首次连接会弹出设备选择框，授权后该站点会记住，之后直接连。
- **三种采集模式**：**单次**（按设定时长采一次就停）、**重复**（每隔一段时间重采一次，适合看会变化的信号）、**流式**（连续采集，只保留最近一段，适合长时间监视）。
- **数字 + 模拟 + 解码同屏**：SLogic32U3 接上 ADC 模组后，模拟波形和数字通道、解码结果共用一条时间轴。
- **130+ 协议解码器**：内置 sigrok 解码器，解码结果可搜索，可导出 CSV / TXT。
- **文件**：可打开 `.sr` 和 `.lwcap`，可保存为 `.lwcap`、`.sr`、`.vcd`、`.csv`。不插设备也能打开已有波形离线分析。
- **可离线使用**：可以安装成浏览器应用，断网也能打开。
- **多语言界面**：简体中文、English、Français、Русский，点工具栏右上角「语言」切换。

### 浏览器要求

网页版通过 **WebUSB** 与设备通信，必须用 **Chromium 内核浏览器**：

- 可用：Chrome、Edge、Brave（桌面与**安卓**均可）
- 不可用：Firefox、Safari（不支持 WebUSB）

> 若页面提示 `WebUSB is unavailable in this browser`，说明当前浏览器不支持，换 Chrome 或 Brave 即可。

### 使用步骤

下面的按钮名称以中文界面为准。

1. 用 Chrome 打开 [slogic.sipeed.com](https://slogic.sipeed.com)。
2. 点左上角 **连接设备**，在浏览器弹出的列表中选择 SLogic 设备并授权。
   - 列表里没有设备：先看 ACT 指示灯是不是青色；Linux 下确认已配置 USB 权限。详见[常见问题](./FAQ.md)。
3. 在右侧 **采集** 面板里选通道、**采样率**、**阈值**和采集模式（单次 / 重复 / 流式）。需要触发时勾选 **全局触发** 再设条件。
4. 点工具栏的 **采集** 开始。波形出现后，Ctrl + 滚轮缩放时间轴，Shift + 滚轮左右平移，拖动平移，双击添加游标。
5. 点通道栏上方的 **+ 解码器**，选协议、指定各信号对应的通道，解码结果会标在对应通道上方。
6. **保存** 把这次采集存成文件；已有的波形文件用 **打开** 载入，或直接把文件拖进页面。

### 配合 ADC 模组看模拟波形

给 SLogic32U3 插上 [ADC 模组](./Hardware_Specification.html#选配：ADC-示波器模组)后，SLogicWeb 会把那一组的 8 个数字通道换成一行模拟波形，和剩下的数字通道画在同一条时间轴上。你可以一边看 SPI 时序，一边看电源纹波或模拟输出。

![SLogicWeb 里的模拟通道：A0 一行模拟波形在上，数字通道在下，右侧是自动测量](./assets/Screenshots/slogicweb-adc-measure.png)

> 上图：模拟通道 `A0` 和数字通道画在同一条时间轴上，波形下方和右侧「测量」面板里是自动测出的频率、峰峰值、有效值。
>
> 图中是**样例波形**，不是现场连着设备的画面：数据取自 SLogicWeb 仓库里的一段实机 ADC 采样（约 3.3 MHz 载波的调幅波，100 MS/s），整理成 32 通道波形文件后在网页版里离线打开。数字通道没有接信号，所以是平的；电压按 1× 档换算，读数只用来示意界面。本节另外两张图用的是同一份样例。

简单说：**模组插在几号口，就在「采集」面板里点那一组的「模拟」，再选对增益档。**

| 模组插在 | 模拟通道 | 占用的数字通道 |
| :-: | :-: | :-: |
| 0 号口 | A0 | D0–D7 |
| 1 号口 | A1 | D8–D15 |
| 2 号口 | A2 | D16–D23 |
| 3 号口 | A3 | D24–D31 |

> SLogicWeb 里的模拟通道目前只对 **SLogic32U3** 开放。连接其他型号时，「模拟」按钮是灰的，并提示"ADC 模块仅 SLogic32U3 提供"。

**启用步骤**

1. 把 ADC 模组插到主机的某个通道口，记下口的标号和模组上拨码开关的增益档。接法见[硬件使用指南 · ADC 示波器模组](./Hardware_Specification.html#选配：ADC-示波器模组)。
2. 打开 SLogicWeb，点 **连接设备** 连上 SLogic32U3。
3. 在右侧 **采集** 面板的「通道」区，每组 8 个通道色块的右边有一个 **模拟** 按钮。点模组所在那一组的按钮。
4. 选增益档，对一下阈值和采样率。点完「模拟」后，面板会变成下图的样子。

   ![点「模拟」之后的采集面板：A0 量程格、确认拨码档位的四个按钮、采样率和阈值提示](./assets/Screenshots/slogicweb-adc-enable.png)

   上图（样例波形）是点完「模拟」后的界面，右侧面板里从上到下就是下面这四处：

   - **量程格**：这一组的 8 个通道色块换成了一格 `A0 ±16 V`，左侧通道栏也多出一行 `A0`。看到它说明上一步做对了。
   - **确认 ADC 模块拨码档位**：`±16 V`、`±8 V`、`±4 V`、`±2 V` 四个按钮，对应模组的 1× / 2× / 4× / 8× 增益。点和模组实际拨码一致的那一个。
   - **采样率**：启用模拟输入后，采样率会被锁定在 100 MS/s 及以上。原来设得更低时页面会自动提高，并在下面写明"采样率已从 … 提高到 …"。
   - **阈值**：选成 **1.5 V（3 V 逻辑，官方 ADC 专用）**，面板下方的说明也会这样提醒。上位机是通过这 8 个引脚读取模组输出的数字信号，阈值要和模组的输出电平匹配，不是按被测信号的电平来选。

5. 点 **采集**。
   - 做对了：`A0` 行画出模拟波形，行右侧有电压标尺和 V/格 读数。

> ⚠️ **增益档要自己选对。** 主机读不到模组上的拨码，页面只能按你选的档位换算电压。选错不会损坏设备，但所有电压读数都会按错误的比例缩放。中途拨了模组上的开关，记得在量程格里同步改。

> 💡 **没有设备也能先熟悉界面。** 打开一份 32 通道的采集文件（`.sr` 或 `.lwcap`）后，「模拟」按钮同样可用，上面这些图就是这样截的。以前存下的带 ADC 数据的采集，也可以这样离线重新看。

**看波形时常用的操作**

- **调垂直刻度**：在行右侧的电压标尺上滚轮调 V/格，拖动上下移动波形，按 `A` 自动量程，双击或按 `Home` 复位。这些只改显示，不影响采集。
- **自动测量**：在右侧 **测量** 面板点「添加测量…」，可选频率、周期、占空比、峰峰值、最大值、最小值、平均值、有效值。结果同时显示在波形下方，见本节第一张图。
- **FFT**：「测量」面板里把 时域 切到 **FFT**，波形区换成频谱，并标出峰值频率，见下图。频谱分析的是当前视图里的那一段，想让频率分得更细，就先把视图拉宽、多看一段时间。
- **XY**：同一处切到 **XY**，需要同时启用两路模拟通道。
- **模拟触发**：触发源选「模拟」，支持上升沿 / 下降沿；在标尺上拖动触发线设触发电平。数字触发和模拟触发二选一。
- **多路叠加**：插了多个模组时，在模拟行的设置（行上的齿轮）里勾选「叠加」，可以把几路模拟画到同一行里对比，各路保留自己的颜色和刻度。

![FFT 视图：A0 的频谱，峰值标在约 3.4 MHz 处](./assets/Screenshots/slogicweb-adc-fft.png)

> 上图（样例波形）：切到 FFT 后的 `A0` 频谱，峰值处标出频率和幅度，右侧列出采样率、窗函数、分辨率等分析参数。

**需要知道的限制**

- 启用模拟的那一组，8 个引脚专门用来传 ADC 数据，不能再当数字通道用，这一组上设的数字触发也会被忽略。其余各组照常做数字采集。
- 波形顶部或底部被削平，并提示"触及 ADC 上轨 / 下轨"，说明信号超出了当前量程：把模组拨到更大的量程档（更小的增益），并在页面里同步改档位。
- 通道开得多、采样率又被模拟输入抬高时，可能超出 USB 带宽，页面会提示你降低采样率或关掉用不到的通道。
- 「高级」里的设备测试图案模式不支持模拟电压显示和模拟触发，看真实信号请保持「正常」模式。

### 让 AI 智能体操作网页版

SLogicWeb 的工具栏右上角有一个 **智能体** 按钮。它的作用是：让你自己的 AI 智能体连到你正开着的这个页面，替你点按钮。

页面里**没有聊天框，也不保存任何 API Key**。AI 用的是你自己的账号和你自己电脑上的智能体程序（能在本机执行命令的那一类，各家的编码智能体都可以），它通过浏览器的远程调试接口连进页面，能做的事和你手动点界面一样。

**它能替你做什么**

- 读当前状态：连的是什么设备、采样率、通道、触发、已挂的解码器。
- 看信号概况：每个通道的统计、边沿位置，据此判断哪根线在动、大概是什么速率。
- 设采集参数并开始 / 停止采集。
- 挂协议解码器、读解码结果，把视图定位到某一条解码结果上。
- 把 8 根数据线组合成一个数值或一条模拟波形来看。

举个例子，对着一段不知道内容的波形，你可以直接说：

> 看一下现在这段采集里哪个通道有数据，判断是什么协议和速率，解码出来告诉我内容。

智能体会先读各通道的边沿统计，找到有跳变的那一路，从最短脉宽估出波特率，然后请求挂上对应的解码器，最后把解出的字节读回来给你。

**怎么开始**

1. 用 Chrome 或 Edge 打开 [slogic.sipeed.com](https://slogic.sipeed.com)，点右上角 **智能体**，再点 **复制提示词**。
2. 把提示词粘贴给你的 AI 智能体。提示词里已经写好了页面地址、启动浏览器的命令和可用的操作，**启动浏览器、连接页面这些步骤都由智能体自己完成**。
   - 做对了：在智能体打开的那个浏览器窗口里点开 **智能体** 下拉，状态从"等待智能体接入"变成"已连接：…"。
3. 在**智能体打开的那个浏览器窗口**里，自己点一次 **连接设备** 并在弹窗中选中你的 SLogic。USB 授权必须由你本人点击，AI 代替不了。只分析已有的波形文件时可以跳过这一步，用 **打开** 载入文件即可。
4. 用大白话把目标告诉智能体。
5. 智能体要开始采集、停止采集或挂解码器时，**智能体** 按钮上会出现提示点，下拉里的「待批准」会列出这次请求。点 **批准** 才会执行，点 **拒绝** 或 60 秒不处理则不执行。

![智能体下拉：已连接，一条挂载解码器的请求等待批准](./assets/Screenshots/slogicweb-agent-approve.png)

> 上图：智能体已连接，它请求挂载 UART 解码器，正在等你批准。

**操作权限**

下拉里的「操作权限」决定 AI 能自己做到哪一步：

- **采集与解码操作前询问**（默认）：读状态、移动视图、改设置可以直接做；开始 / 停止采集、挂解码器要你点批准。平时用这个。
- **允许操作**：上面这些都不再询问。适合长时间无人值守地反复采集。
- **只读**：只能读状态和移动视图，任何会改动设置或采集的请求都被拒绝。适合只想让 AI 帮你看和解释的时候。

下拉底部的「最近活动」会记下 AI 最近做过的操作和每次的批准结果，方便回看。

> ⚠️ 这里的批准是用来防误操作的，不是安全隔离。智能体是通过浏览器的远程调试端口连进来的，能连上这个端口的程序本来就能控制整个页面。所以只在自己的电脑上用，只交给你信得过的智能体，用完关掉那个带调试端口的浏览器窗口。

想让智能体更熟练地使用页面，可以让它先读一遍仓库里的技能说明：[slogicweb Skill](https://github.com/sipeed/SLogicWeb/blob/main/.claude/skills/slogicweb/SKILL.md)。

> **和 sigrok-cli Plugin 是什么关系？** 两条路都是让 AI 帮你用 SLogic，区别在于 AI 操作的对象：这里 AI 操作的是你眼前的网页界面，波形你能同步看到，每一步可以批准；[SLogic 接入 AI Agent](../slogic_agent/readme.md) 一页讲的是 AI 直接调命令行 `sigrok-cli`，不需要界面，更适合长时间挂机抓取、脚本化和批量复现。怎样向 AI 提一个好目标、怎样验收它给的结论，那一页写得更细，两条路通用。

---

## SLogicView

> 💡 协议解码一节的解码器列表截图暂用同源的 PulseView 界面（解码器与操作逻辑一致），其余已更新为 SLogicView 实机界面与录屏。

### 连接设备

最佳做法：**先把设备连到 USB3 口，再启动软件**，让它在启动时自动检测。

若软件已在运行，点 **Connect to Device**，选择驱动后点 **Scan**，再选中扫描到的设备。

<video src="./assets/Screenshots/slogicview-overview.mp4" autoplay loop muted playsinline></video>

主界面分为几个区域：

- **顶部工具栏**：设备选择、采样深度、采样率、运行/停止、缩放与光标工具
- **左侧通道栏**：通道开关、通道颜色、电压阈值设置
- **中间波形区**：波形显示、解码结果标注
- **解码器面板**：添加与配置协议解码器

> 扫描不到设备时，先看 ACT 指示灯是不是青色。只亮蓝灯说明 USB3 链路没建立。Linux 下还要确认已配置 udev 规则。详见[常见问题](./FAQ.md)。

### Stream 采集

SLogic32U3 采用 **Stream（流式）模式**：数据实时回传上位机，采集时长理论不限，仅受磁盘容量限制。板载 2 Gbit DDR3 作弹性缓存，平滑 USB 传输抖动，实际可持续回传 800 MB/s（6.4 Gbps）。

这意味着不需要在"采样深度"和"采样率"之间做取舍，可以长时间连续抓取而不被设备端缓存容量卡住。

### 采样率与通道数的关系

| 使能通道数 | 最高采样率 | 数据率 |
| - | - | - |
| 4 ch | 1400 MHz | 5.6 Gbps |
| 8 ch | 800 MHz | 6.4 Gbps |
| 16 ch | 400 MHz | 6.4 Gbps |
| 32 ch | 200 MHz | 6.4 Gbps |

8 / 16 / 32 通道均已跑满 6.4 Gbps 带宽上限；4 通道受最高采样时钟 1400 MHz 约束。

> **使能通道越少，可用采样率越高——但只能按固定分组减少，不能任意挑选通道：**
> - 4 通道 → 固定为 **D0–D3**
> - 8 通道 → 固定为 **D0–D7**
> - 16 通道 → 固定为 **D0–D15**
> - 32 通道 → 全部 D0–D31
>
> 即启用的始终是从 D0 起的连续低位通道，**不支持自定义通道组合**（例如无法只采 D5、D10、D20 跑高采样率）。接线时请把要高速采集的信号接到从 D0 起的连续通道。

作为参照，USB3.0 方案的 DreamSourceLab DSLogic U3Pro32 在 Stream 模式下约为 16ch@125MHz、32ch@50MHz（据其公开 Datasheet）；SLogic32U3 对应为 16ch@400MHz、32ch@200MHz，Stream 采样率约为其 3 ~ 4 倍。

<video src="./assets/Screenshots/slogicview-channel-samplerate.mp4" autoplay loop muted playsinline></video>

> 上方动图：在 Configure 面板切换通道数（32 / 16 / 8 / 4），可用采样率随之变化。

采集到的通道可以在视图里改色、调整高度与排列顺序，把相关的总线放到一起看（仅影响显示，不影响采集）：

<video src="./assets/Screenshots/slogicview-channel-order.mp4" autoplay loop muted playsinline></video>

### 采样率怎么选

<video src="./assets/Screenshots/slogicview-sample-depth.mp4" autoplay loop muted playsinline></video>

- 经验法则：取被测信号最高频率的 **10 ~ 100 倍**。
- 采样率过低会错过边沿，导致波形失真甚至解码失败。
- 采样率过高则会采到无意义的毛刺，并占用更多内存和磁盘。
- 采样率 × 采样深度决定占用空间，长时间采集前先确认磁盘剩余容量。

### 电压阈值

<video src="./assets/Screenshots/slogicview-threshold.mp4" autoplay loop muted playsinline></video>

在左侧通道栏设置逻辑判决阈值，范围 0 ~ 6 V，步进 0.1 V。低于阈值判为 0，高于判为 1。常见逻辑电平的建议阈值见[硬件使用指南](./Hardware_Specification.html#阈值电压)。

### 触发

SLogic32U3 支持**多通道、多边沿组合触发**。可对多个通道分别设定上升沿、下降沿、任意边沿或电平条件并组合使用，也支持**预触发**，用于观察事件发生之前的现象。

| 场景 | 触发设置 |
| - | - |
| 抓 UART 一帧 | RX 线下降沿（起始位） |
| 抓 I²C 事务 | SDA 下降沿 且 SCL 为高（起始条件） |
| 抓 SPI 片选周期 | CS 下降沿 |
| 抓复位异常 | RESET 线下降沿 |

### 浏览与光标测量

<video src="./assets/Screenshots/slogicview-waveform.mp4" autoplay loop muted playsinline></video>

| 操作 | 方式 |
| - | - |
| 拖动查看视图 | 左键按住拖动 |
| 水平缩放（时域） | 滚轮，或 `−` / `+` 键 |
| 水平移动（横轴） | Shift + 滚轮，或 Alt + 滚轮 |
| 垂直移动（纵轴） | Ctrl + 滚轮 |

点工具栏 **Cursors** 添加测量光标，测量两点时间差即可换算波特率、脉宽、事件间隔等参数。

<video src="./assets/Screenshots/slogicview-cursors.mp4" autoplay loop muted playsinline></video>

### 协议解码

![150+ 协议解码](./assets/Screenshots/pv-decoders.webp)

![多协议并行解码](./assets/Screenshots/pulseview-multi-decode.jpg)

<video src="./assets/Screenshots/slogicview-decode-pwm.mp4" autoplay loop muted playsinline></video>

> 上方动图：SLogicView 实时解码 PWM 信号。

sigrok 生态提供 150+ 协议解码器，覆盖 I²C、SPI、UART、CAN、SDIO、1-Wire、USB、Modbus 等常见总线。

1. 打开 Decoder 面板，选择要用的协议。
2. 配置引脚映射，把解码器的每个信号对应到实际接线的通道。
3. 配置协议参数：波特率、字节序、时钟极性/相位、片选极性等。
4. 解码结果以标注形式叠加在波形下方，点击可查看详情。
5. 支持解码器**堆叠（stack）**，例如在 I²C 之上叠加 `eeprom24xx` 直接解出存储器读写。

**常见解码失败原因**：

| 现象 | 多半是 |
| - | - |
| 完全没有解码输出 | 引脚映射错误，或协议参数不对（波特率、极性） |
| 解码结果零散、报错多 | 采样率不足，提高采样率重采 |
| 波形本身就是方块状/失真 | 阈值设置不当，或采样率太低 |
| 偶发错帧 | 接地不良，就近加地线 |

> 解码输出为空只说明当前配置没有产生标注，**不能证明波形里没有通信**。先回到波形确认电平变化是否正常。

### 文件操作

- **保存会话**：保存采样数据、通道配置、触发与解码器状态。
- **导出**：支持 CSV、VCD 等格式，VCD 可用 GTKWave 打开。
- **导入**：可直接加载已有的 `.sr` 波形文件，离线分析不需要连接设备。

---

## ALL LOGIC（社区项目）

[ALL LOGIC](https://github.com/sipeed/ALL-LOGIC) 是社区维护的一款优秀上位机，在 DreamSourceLab 开源的 **[DSView](https://github.com/DreamSourceLab/DSView)** 基础上二次开发而成（DSView 本身又源自 sigrok 的 PulseView）。

它的思路是做一个**多厂商通用上位机**：在 DSView 原有代码上增加各家逻辑分析仪的社区驱动，让一套软件能驱动市面上多种设备。

**适合谁**：如果你已经用惯了 DSView 或 DSLogic 的界面，ALL LOGIC 的操作方式完全一致，迁移零成本。

已接入的设备包括 Sipeed SLogic Combo 8 / 16U3 / 32U3、CH32H417 开源逻辑分析仪、PXLogic32U3、正点原子 ATK-Logic、nanoDLA / FX2 等，原 DSView 支持的 DreamSourceLab 仪器也仍可用。

其他特点：

- 内置 **MCP 接口**，方便 AI 客户端直接控制采集与解码。
- 与官方上位机共用 libsigrok 系列驱动与解码器，协议覆盖一致。

> ALL LOGIC 由社区维护，问题与需求请到 [项目 Issue](https://github.com/Doukeyi-X/ALL-LOGIC/issues) 反馈。

## ngscopeclient

适合需要 GPU 加速渲染、Filter Graph 分析与混合信号观测的场景。完整安装与连接见 [ngscopeclient 上手指南](../ngscopeclient/ngscopeclient.md)。

32U3 相关要点：

- **单二进制、全 UI 配置**：直接运行即可，连接、采集模式与参数都在 UI 中设置。
- **连接设备**：在界面中添加并选择 SLogic 设备，连上后通道面板会出现 32 路通道。
- **Filter Graph**：把协议解码、数学运算与测量统一为 Filter 节点，可串成处理链。
- **ADC 模拟模式**：在 UI 中启用后，把数字管脚合并为 4 路 8-bit 模拟通道 A0–A3，像采样示波器一样观测。需配合[可选 ADC 模组](./Hardware_Specification.html#选配：ADC-示波器模组)。网页版里的对应用法见[配合 ADC 模组看模拟波形](#配合-ADC-模组看模拟波形)。

---

## sigrok-cli（命令行）

用于自动化、CI 与无头采集。

```bash
# 扫描设备
sigrok-cli --scan

# 查看设备能力（支持的采样率、通道等）
sigrok-cli -d sipeed-slogic-analyzer --show

# 采集：只启用 D0，10 MHz 采 500k 样本，存为 .sr
sigrok-cli -d sipeed-slogic-analyzer \
  --config samplerate=10m -C D0 \
  --samples 500k -o capture.sr

# 解码已有波形
sigrok-cli -i capture.sr -P uart:rx=D0:baudrate=115200 -A uart

# 导出为 VCD 供 GTKWave 查看
sigrok-cli -i capture.sr -O vcd > capture.vcd
```

常用参数：

| 参数 | 含义 |
| - | - |
| `--config samplerate=` | 采样率，可写 `10m`、`200m` 等 |
| `-C` | 启用的通道，逗号分隔，如 `D0,D1,D2` |
| `--samples` | 采样数量 |
| `--time` | 采集时长（毫秒），与 `--samples` 二选一 |
| `--triggers` | 触发条件，如 `D0=f` 表示 D0 下降沿 |
| `-P` | 协议解码器及其参数 |
| `-o` / `-i` | 输出 / 输入波形文件 |

> 采样时间（秒）= 样本数 ÷ 采样率。例如 10 MHz 采 500k 样本即 50 ms。

---

## 更新固件

SLogic32U3 的固件通过网页工具在线升级：**[SLogic 固件升级](https://slogic.sipeed.com/ota/)**，无需下载或安装任何程序。

- **浏览器**：电脑上的 Chrome、Edge 等 Chromium 内核浏览器（升级基于 WebUSB，Firefox / Safari 不支持）。
- **驱动**：Windows 无需安装驱动；Linux 需先执行一次以下命令授予当前用户访问权限，然后重新插拔设备（网页上也会给出）：
  ```bash
  sudo tee /etc/udev/rules.d/60-slogic.rules >/dev/null <<'END'
  SUBSYSTEM=="usb", ATTRS{idVendor}=="359f", ATTRS{idProduct}=="0300|3031|3032|30f1|30f2", MODE="0666", TAG+="uaccess"
  END
  sudo udevadm control --reload-rules && sudo udevadm trigger
  ```
- **USB 线**：使用支持数据传输的 USB 线直接连接电脑，不要用仅充电线或无供电的集线器。建议接 10 Gbps 口，理由见[快速上手 · 连接设备](./Quick_Start.html#连接设备)。
- **固件下载**：[SLogic32U3 固件下载站](https://dl.sipeed.com/shareURL/SLogic/SLogic32U3/4_Firmware)（`app.bin`），后续更新也发布在此。

### 更新步骤

1. 下载最新固件文件。
2. 用 Chrome / Edge 打开 [https://slogic.sipeed.com/ota/](https://slogic.sipeed.com/ota/)，用 USB 线连接 SLogic32U3，点击 **选择设备**。
3. 页面会自动把 SLogic32U3 重启到升级模式（指示灯青色常亮 + 红色慢闪），按提示在浏览器弹窗中选择升级模式设备（通常显示为 "SLogic DFU"）。也可先用卡针按背面的 MODE 小孔按键手动进入升级模式，按键说明见[硬件使用指南 · MODE 按键](./Hardware_Specification.html#MODE-按键)。
4. 选择下载的固件文件，点击 **开始升级**。升级完成前保持设备连接，不要关闭页面。
5. 升级完成后设备自动以新固件重启（指示灯青色常亮），回到 APP 模式。

> 理论上，升级只会更新 SLogic 固件，不会影响 **DFU**（升级模式）功能。因此即使升级失败也不要紧：设备会停留在升级模式，保持连接后重新升级即可。

---

## 已知限制

| 限制 | 说明 |
| - | - |
| 触发（ngscopeclient） | ngscopeclient 集成当前仅支持单通道、单边沿触发。需要多通道或多边沿组合触发请改用 SLogicView 或 sigrok-cli |
| 采样率随通道数下降 | 8 / 16 / 32 通道已跑满 6.4 Gbps 带宽上限，无法再提高；只能通过减少使能通道换取更高采样率 |
| 长时间采集受磁盘约束 | Stream 模式采集时长理论不限，但采样率 × 深度直接决定磁盘占用 |
| 网页版浏览器要求 | SLogicWeb 依赖 WebUSB，Firefox 与 Safari 不可用 |
| 网页版采集速率 | 浏览器处理效率有限，可能跑不满 800 MB/s（6.4 Gbps）的满速数据率，仅适合快速调试；需要满速采集请用 SLogicView 等原生上位机 |
| ADC 与数字采集并用 | 可以同时采集：ADC 模组占用对应的 8 个数字输入，未占用的通道组仍可作为数字通道使用 |
| ADC 模拟通道在哪用 | 在 SLogicWeb 或 ngscopeclient 里启用，分别见[配合 ADC 模组看模拟波形](#配合-ADC-模组看模拟波形)和 [ngscopeclient](../ngscopeclient/ngscopeclient.md) |
| ADC 增益档需手动确认 | 主机读不到模组上的拨码，要在上位机里选和模组一致的档位，否则电压读数比例不对 |

---

## 接入 AI Agent

让 AI 帮你用 SLogic 有两条路，可以同时用：

- **SLogicWeb 的「智能体」**：AI 操作的是你眼前的网页界面，适合边看波形边让它代操作，每一步可以批准。从[让 AI 智能体操作网页版](#让-AI-智能体操作网页版)开始。
- **sigrok-cli Plugin**：AI 直接调命令行 `sigrok-cli`，适合长时间挂机抓取、脚本化和批量复现。从 [SLogic 接入 AI Agent](../slogic_agent/readme.md) 开始。

怎样向 AI 提目标、怎样验收结论，以及完整的实战案例，都在 [SLogic 接入 AI Agent](../slogic_agent/readme.md) 一页。
