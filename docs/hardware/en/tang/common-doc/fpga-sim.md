---
title: Simulate Tang Nano 20K/9K in your browser
keywords: FPGA, Tang, Nano, 20K, 9K, Verilog, simulator, simulation, browser, FPGA SIM
update:
  - date: 2026-12-31
    version: v0.1
    author: Taras Tkachenko
    content:
      - Add a guide to FPGA SIM, a browser simulator for Tang Nano 20K and Tang Nano 9K
---

FPGA SIM is a free, open source web simulator for Verilog designs on Tang Nano 20K and Tang Nano 9K. You write Verilog, click **Run**, and your design runs on a drawing of the board: you press S1 and S2 with the mouse, watch the LEDs, read the UART terminal and record waveforms. You do not need a board or the Gowin IDE to try a design.

The simulator uses the same pin numbers and the same Gowin `.cst` constraint file as the real board, so you can take the same files to the Gowin IDE afterwards.

![FPGA SIM workspace: files, Verilog editor, Tang Nano 20K board and waveforms](../../../zh/tang/common-doc/assets/fpga-sim/fpga-sim-workspace.png)

Who it is for:

- **Beginners** who want to see a design work before they own a board, or while they wait for delivery.
- **Students and teachers.** A class can work on the same board model at home and in the lab.
- **Board owners** who want to check the logic of a design before they synthesize it and program the board.

> FPGA SIM is an independent, community-driven open-source project and is not an official Sipeed product.
> Source code: [github.com/Rekotek/fpga-sim](https://github.com/Rekotek/fpga-sim) (MIT license).

## What is simulated

| Feature | Tang Nano 20K | Tang Nano 9K |
|---|---|---|
| 27 MHz clock | pin 4 | pin 52 |
| Onboard LEDs (lit at logic 0) | LED0–LED5, pins 15–20 | LED0–LED5, pins 10, 11, 13–16 |
| Onboard buttons | S1, S2 | S1, S2 |
| UART through the onboard debugger | BL616 | BL702 |
| WS2812 RGB LED | yes | — |

On the breadboard next to the board you can add parts and connect them to the header pins: LED, button (with optional contact bounce), switch, UART, WS2812 strip and a probe.

![Tang Nano 20K board with parts on the breadboard](../../../zh/tang/common-doc/assets/fpga-sim/fpga-sim-board.png)

The server compiles your design with Verilator; this takes from a few seconds to about 15 seconds. The simulation then runs in your browser. Simple designs run at or near real time at 27 MHz on a desktop computer, and the toolbar shows the actual speed.

## Open the simulator

Open [fpga-sim.scriptorium.cc/?lang=en](https://fpga-sim.scriptorium.cc/?lang=en) in Chrome, Edge or Firefox on a desktop computer and click **Continue without signing in**. Without an account you can build and run designs and open all the examples. Your projects stay in this browser, and the number of builds per day is limited. The testbench and the AI assistant need an account.

You can also run your own copy: the steps are in the [README](https://github.com/Rekotek/fpga-sim#self-hosting).

## Run the first example

1. On the projects screen, click **Examples and lessons** and choose `blink3`. The editor shows `top.v`, and the board appears next to it.
2. Click **Run**. The simulator builds the design first. When the toolbar shows **Built**, three LEDs blink at 1, 2 and 4 Hz.
3. Click **+ Part**. Choose type **LED**, pin 15 and **Lights at level** 0, then click **Add**. The new LED on the breadboard blinks together with LED0, because the onboard LEDs also light at 0.

If you see **Build error** instead, open the **Messages** tab. A click on a message moves the editor to the line with the problem.

## Use your own project

1. Click **New project** and choose the board: Tang Nano 20K or Tang Nano 9K. The new project has an empty `top.v`.
2. Click **Upload files to project** above the file list and add your Verilog files and the `.cst` file from your Gowin project. The simulator reads `IO_LOC`, `IO_PORT` and `PULL_MODE`, and finds the top module and the clock input by itself.
3. Click **Run**. The design ports are now connected to the same pins as on your board.

If you have no `.cst` file yet, click **Build** first: the simulator takes the list of ports from the build. Then click **Binding**, choose a pin for each port and click **Export as .cst**. The Gowin IDE can use this file.

![Binding dialog: design ports connected to board pins](../../../zh/tang/common-doc/assets/fpga-sim/fpga-sim-pin-binding.png)

## Look inside the design

- **Time control.** Pause, step by clocks or by time, or step until an output changes.
- **Signals.** The signal tree shows the ports and, on request, the internal registers, with live values.
- **Waveforms.** On the **Waveforms** tab, add signals with **+ Signal**, click **Record**, then **Stop**. You can set a trigger on an edge, measure with two cursors and export a VCD file for GTKWave or Surfer.

![Waveforms of two LED pins and an internal register](../../../zh/tang/common-doc/assets/fpga-sim/fpga-sim-waveforms.png)

- **UART terminal.** The terminal shows the bytes that your design sends, and it sends the text that you type to the design. The simulator reports a wrong baud rate and framing errors. Try the example `uart_hello`: the terminal shows `Hello, FPGA SIM!`.

![UART terminal](../../../zh/tang/common-doc/assets/fpga-sim/fpga-sim-uart-terminal.png)

- **Testbench** (with an account). A file named `tb_*.v` runs in Icarus Verilog. The **Testbench** tab shows its output and can open the VCD file that it writes. In `blink3` the testbench prints `PASS: 8 checks`.

![Testbench output](../../../zh/tang/common-doc/assets/fpga-sim/fpga-sim-testbench.png)

## Move to the real board

When the design works in the simulator, add the same Verilog and `.cst` files to a project in the Gowin IDE. Then synthesize the design and download it to the board, as described in [Blink LED on Tang Nano 20K](./../tang-nano-20k/example/led) or [Blink LED on Tang Nano 9K](./../Tang-Nano-9K/examples/led).

> ⚠️ The simulator computes logic, not electronics. A design that works in the simulator is not guaranteed to meet timing on the board. Always check the timing report of the Gowin IDE.

## Limits

- Signals have two states, 0 and 1: there are no X and Z states.
- Registers without an initial value start at zero.
- Delays, setup times and hold times are not simulated. Noise is not simulated either, except for optional button bounce.
- Bidirectional pins are not supported.
- Not supported yet: Gowin primitives such as `rPLL`, more than one clock, displays (HDMI, LCD), sound, VHDL.

## Next steps

- Examples for each board: [Tang Nano examples](./examples).
- Questions about the simulator and feature requests: [GitHub issues](https://github.com/Rekotek/fpga-sim/issues).
- Questions about the boards: [Tang questions and answers](./questions).
