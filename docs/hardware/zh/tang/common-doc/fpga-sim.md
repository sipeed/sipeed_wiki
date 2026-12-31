---
title: 在浏览器中仿真 Tang Nano 20K/9K
keywords: FPGA, Tang, Nano, 20K, 9K, Verilog, 仿真, 仿真器, 浏览器, FPGA SIM
update:
  - date: 2026-12-31
    version: v0.1
    author: Taras Tkachenko
    content:
      - 新增 FPGA SIM 使用指南：Tang Nano 20K 与 Tang Nano 9K 的浏览器仿真器
---

FPGA SIM 是一个免费、开源的网页版 Verilog 仿真器，支持 Tang Nano 20K 和 Tang Nano 9K。
写好 Verilog，点击 **Run**，你的设计就会在开发板的示意图上运行：可以用鼠标按 S1、S2，观察 LED，查看 UART 终端，记录波形。
试跑一个设计，既不需要开发板，也不需要高云 IDE（Gowin IDE）。

仿真器使用与真实开发板相同的引脚号和相同的高云 `.cst` 约束文件，之后可以把同样的文件直接用到高云 IDE 中。

![FPGA SIM 工作区：文件、Verilog 编辑器、Tang Nano 20K 开发板与波形](./assets/fpga-sim/fpga-sim-workspace.png)

适合谁用：

- **初学者**：还没有开发板，或者板子还在路上，想先看到设计运行起来。
- **学生和老师**：全班同学在家里和实验室都能使用同一个开发板模型。
- **已有开发板的用户**：在完整综合和烧录之前，先检查设计的逻辑。

> FPGA SIM 是独立的、由社区推动的开源项目，并非 Sipeed 官方产品。
> 源代码：[github.com/Rekotek/fpga-sim](https://github.com/Rekotek/fpga-sim)（MIT 许可证）。

## 仿真器能模拟什么

| 功能 | Tang Nano 20K | Tang Nano 9K |
|---|---|---|
| 27 MHz 时钟 | 引脚 4 | 引脚 52 |
| 板载 LED（低电平点亮） | LED0–LED5，引脚 15–20 | LED0–LED5，引脚 10、11、13–16 |
| 板载按键 | S1、S2 | S1、S2 |
| 通过板载调试器的 UART | BL616 | BL702 |
| WS2812 RGB LED | 有 | — |

在开发板旁边的面包板上可以添加元件，并连接到排针引脚：LED、按键（可选按键抖动）、拨动开关、UART、WS2812 灯带和探针。

![Tang Nano 20K 开发板，面包板上有元件](./assets/fpga-sim/fpga-sim-board.png)

服务器用 Verilator 编译设计，需要几秒到 15 秒左右，之后仿真在你的浏览器里运行。在台式电脑上，简单的 27 MHz 设计可以实时或接近实时地运行，工具栏会显示实际速度。

## 打开仿真器

在台式电脑上用 Chrome、Edge 或 Firefox 打开 [fpga-sim.scriptorium.cc](https://fpga-sim.scriptorium.cc/?lang=en)（界面为英文），点击 **Continue without signing in**。不需要账号就能构建、运行设计并打开全部例程。工程只保存在当前浏览器里，每天的构建次数有限制。测试平台（testbench）和 AI 助手需要账号。

也可以自己部署一份，步骤见 [README](https://github.com/Rekotek/fpga-sim#self-hosting)。

## 运行第一个例程

1. 在工程页面点击 **Examples and lessons**，选择 `blink3`。编辑器会显示 `top.v`，旁边出现开发板。
2. 点击 **Run**。仿真器会先构建设计。工具栏显示 **Built** 后，三个 LED 分别以 1、2、4 Hz 闪烁。
3. 点击 **+ Part**，类型选 **LED**，引脚选 15，**Lights at level** 选 0，再点击 **Add**。板载 LED 也是低电平点亮，所以面包板上的新 LED 会和 LED0 一起闪烁。

如果显示 **Build error**，打开 **Messages** 标签页。点击一条消息，编辑器会跳到出错的那一行。

## 使用自己的工程

1. 点击 **New project** 并选择开发板：Tang Nano 20K 或 Tang Nano 9K。新工程里有一个空的 `top.v`。
2. 点击文件列表上方的 **Upload files to project**，添加你的 Verilog 文件和高云工程里的 `.cst` 文件。仿真器读取 `IO_LOC`、`IO_PORT` 和 `PULL_MODE`，自动找到顶层模块和时钟输入。
3. 点击 **Run**。此时，设计的端口已连接到与真实开发板相同的引脚。

还没有 `.cst` 文件时，先点击 **Build**，因为端口列表来自构建结果。然后点击 **Binding**，为每个端口选择引脚，再点击 **Export as .cst**。导出的文件可以在高云 IDE 中使用。

![Binding 对话框：设计端口连接到开发板引脚](./assets/fpga-sim/fpga-sim-pin-binding.png)

## 查看设计内部

- **时间控制**：可以暂停，按时钟周期或按时间单步运行，也可以一直运行到输出发生变化。
- **信号**：信号树显示端口，需要时也可以显示内部寄存器，并实时更新数值。
- **波形**：在 **Waveforms** 标签页用 **+ Signal** 添加信号，点击 **Record**，再点 **Stop**。可以设置边沿触发、用两个光标测量，并导出 VCD 文件给 GTKWave 或 Surfer。

![两个 LED 引脚和一个内部寄存器的波形](./assets/fpga-sim/fpga-sim-waveforms.png)

- **UART 终端**：终端显示设计发出的字节，也能把你输入的文字发送给设计。仿真器会提示波特率不匹配和帧错误。可以试试例程 `uart_hello`：终端会显示 `Hello, FPGA SIM!`。

![UART 终端](./assets/fpga-sim/fpga-sim-uart-terminal.png)

- **测试平台**（需要账号）：名为 `tb_*.v` 的文件在 Icarus Verilog 中运行。**Testbench** 标签页会显示输出，并可打开它生成的 VCD 文件。`blink3` 的测试平台输出 `PASS: 8 checks`。

![测试平台输出](./assets/fpga-sim/fpga-sim-testbench.png)

## 在真实开发板上运行

设计在仿真器里正常后，把同样的 Verilog 文件和 `.cst` 文件添加到高云 IDE 的工程中，按 [Tang Nano 20K 点灯](./../tang-nano-20k/example/led) 或 [Tang Nano 9K 点灯](./../Tang-Nano-9K/examples/LED) 中的步骤进行综合和烧录。

> ⚠️ 仿真器只计算逻辑，不模拟电路的电气特性。仿真通过并不保证设计在开发板上满足时序要求。请务必查看高云 IDE 的时序报告。

## 限制

- 信号只有 0 和 1 两种状态，没有 X 和 Z。
- 没有初值的寄存器从 0 开始。
- 不模拟延迟、建立时间和保持时间；除可选的按键抖动外，也不模拟噪声。
- 不支持双向引脚。
- 暂不支持：高云原语（primitive，如 `rPLL`）、多个时钟、显示输出（HDMI、LCD）、声音、VHDL。

## 下一步

- 各开发板例程：[例程汇总](./examples)。
- 仿真器的问题和功能建议：[GitHub issues](https://github.com/Rekotek/fpga-sim/issues)。
- 开发板相关问题：[常见问题](./questions)。
