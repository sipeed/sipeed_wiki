---
title: SLogic32U3 Software Guide
keywords: SLogic32U3, SLogicView, SLogicWeb, ALL LOGIC, DSView, ngscopeclient, sigrok-cli, WebUSB, protocol decoding, firmware update, OTA
update:
  - date: 2026-11-29
    version: v0.8
    author: Zepan
    content:
      - Moved the web app SLogicWeb to the top of the host-app selection, noting that a browser may not reach full speed and that full-speed capture needs a native app such as SLogicView
      - Rewrote the web app section for the current SLogicWeb, with new screenshots and steps
      - Added "Analog waveforms with the ADC module": enabling an analog channel, confirming the gain setting, threshold and sample rate, measurements and triggering, with sample-waveform screenshots
      - Added "Let an AI agent operate the web app": connecting with a copied prompt, action permission and approval
      - Updated the host-app table, Known Limits and the AI Agent section for the web app's ADC and agent features
  - date: 2026-11-10
    version: v0.7
    author: Sipeed
    content:
      - Clarified that ADC and digital capture run together
  - date: 2026-11-10
    version: v0.6
    author: Sipeed
    content:
      - Fixed the firmware intro claiming nothing to download while step 1 downloads firmware
  - date: 2026-10-22
    version: v0.4
    author: Sipeed
    content:
      - Added a firmware update section, taking over the instructions migrated from the Hardware Guide
      - Converted callouts to blockquotes that teedoc can parse
  - date: 2026-10-06
    version: v0.3
    author: Sipeed
    content:
      - Standardized on SLogicView as the default host app; removed PulseView references
      - Added the SLogicWeb web app with a UI screenshot
      - Rewrote ALL LOGIC around its DSView lineage as a fine community app
      - Added a host-app selection guide; reordered sections by host app
  - date: 2026-10-06
    version: v0.2
    author: Sipeed
    content:
      - Restructured to the SLogic16U3 page layout; split out a standalone software guide
---

# Software Guide

The SLogic32U3 can be driven by several host apps. This page helps you choose first, then covers each one. For wiring see the [Hardware Guide](./Hardware_Specification.md); for first use see the [Quick Start](./Quick_Start.md).

---

## Pick a host app first

**To see a waveform as fast as possible, start with the web app SLogicWeb.** Open [slogic.sipeed.com](https://slogic.sipeed.com) in Chrome, plug in the device and capture; there is nothing to install.

**For full-speed capture, switch to SLogicView.** A browser can only process data so fast: at high sample rates with many channels it may not keep up with the device's full 800 MB/s (6.4 Gbps) stream, so the web app is suited to quick debugging only. To reach the rated sample-rate combinations or run long high-speed captures, use a native host app such as SLogicView. SLogicView is Sipeed's own, maintained GUI and the first choice among the native apps.

| Host app | Strength | Who it's for | Install |
| - | - | - | - |
| **SLogicWeb (web)** | **no install, no driver, Android support**; digital, ADC analog waveforms and protocol decode on one screen; can be operated by an AI agent. May not reach full speed | **quick debugging**, phone/tablet, viewing analog waveforms with the ADC module, letting AI operate it | **no install** |
| **SLogicView** | Sipeed's own, maintained native GUI, **use it for full-speed capture** | **anyone who needs full-speed or long captures** | needs install |
| **ngscopeclient** | GPU-accelerated rendering, Filter Graph, mixed signal | complex analysis; ADC module as a scope | needs install |
| **sigrok-cli** | command line, scriptable | automation, CI, headless capture, AI Agent | needs install |
| **ALL LOGIC** | a fine community app, built on DSView | **users familiar with DSView / DSLogic** | needs install |

> **ALL LOGIC is a community project**, built on top of DreamSourceLab's open-source DSView; Sipeed has contributed to it. If you are used to DSView it will feel right at home.

> **About "no install"**: desktop apps all need downloading and installing or unpacking first. The only thing you truly just open in a browser is the web app **[slogic.sipeed.com](https://slogic.sipeed.com)**.

![Supported platforms](../../../zh/logic_analyzer/slogic32u3/assets/MISC/platforms.webp)

### Download

All desktop apps are in the same Release; pick the file for your platform:

| Platform | File suffix | How to run |
| - | - | - |
| Windows 10/11 x64 | `-windows-x86_64.exe` | run directly |
| Linux x86_64 | `-linux-x86_64.AppImage` | `chmod +x`, then run |
| macOS (Apple Silicon) | `-macos-arm64.dmg` | open the dmg to run directly, or drag into Applications |

- GitHub Release (recommended): https://github.com/sipeed/SLogic/releases/latest
- Download site (backup mirror): https://dl.sipeed.com/shareURL/SLogic
- libsigrok driver name: `sipeed-slogic-analyzer`

---

## SLogicWeb (web app)

Open **[slogic.sipeed.com](https://slogic.sipeed.com)** in Chrome, plug in the device and capture. Nothing to download, no driver to install — it is the fastest way to start.

> ⚠️ **The web app is for quick debugging; full speed is not guaranteed.** A browser can only process data so fast: at high sample rates with many channels it may not keep up with the device's full 800 MB/s (6.4 Gbps) stream. When you need full-speed capture, use a native host app such as [SLogicView](#SLogicView).

Besides needing no install, two things are currently easiest in the web app:

- **Viewing analog waveforms with the ADC module**: analog channels share one timeline with the digital channels and protocol decoding. See [Analog waveforms with the ADC module](#slogicweb-adc).
- **Handing the controls to an AI agent**: copy one prompt to your AI and it can set parameters, capture, attach decoders and read results for you. See [Let an AI agent operate the web app](#slogicweb-agent).

![SLogicWeb UI: a UART waveform opened and decoded](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicweb-decode-uart_en.png)

> Above: a sample UART waveform opened and decoded in SLogicWeb. The toolbar is at the top (Connect device, Capture, Open, Save, Agent and so on), channel rows are on the left, the right panel has three pages — **Capture**, **Measure** and **Decoders** — and the bottom line shows the actions available under the pointer.

All data is processed in your own browser. There is no account to register and waveforms are never uploaded. The source is at [github.com/sipeed/SLogicWeb](https://github.com/sipeed/SLogicWeb).

### Features

- **No install, no driver**: nothing to download, the browser connects the device directly. On Linux, set up USB permissions once first; see [Drivers and Permissions](./Hardware_Specification.html#linux-udev-rules).
- **Android support**: open it in Chrome on a phone or tablet and capture — great in the field.
- **Remembered grant**: the first connection shows a device picker; once authorized, the site remembers it.
- **Three capture modes**: **Single** (capture for the set duration, then stop), **Repeat** (capture again at an interval, good for signals that change) and **Stream** (capture continuously and keep only the most recent window, good for long monitoring).
- **Digital + analog + decode on one screen**: with the ADC module on an SLogic32U3, analog waveforms share one timeline with the digital channels and decode results.
- **130+ protocol decoders**: sigrok decoders are built in; results are searchable and export to CSV / TXT.
- **Files**: opens `.sr` and `.lwcap`; saves `.lwcap`, `.sr`, `.vcd` and `.csv`. Existing waveforms can be opened and analyzed without a device attached.
- **Works offline**: it can be installed as a browser app and opens without a network connection.
- **Multilingual UI**: English, 简体中文, Français and Русский; switch with **Language** at the top right of the toolbar.

### Browser requirements

The web app talks to the device over **WebUSB**, so a **Chromium-based browser** is required:

- Works: Chrome, Edge, Brave (desktop and **Android**)
- Does not work: Firefox, Safari (no WebUSB)

> If the page says `WebUSB is unavailable in this browser`, your browser is unsupported — switch to Chrome or Brave.

### Steps

Button names below are those of the English UI.

1. Open [slogic.sipeed.com](https://slogic.sipeed.com) in Chrome.
2. Click **Connect device** at the top left, pick the SLogic device in the browser dialog and authorize it.
   - No device in the list: check that the ACT indicator is cyan; on Linux, confirm USB permissions are set up. See the [FAQ](./FAQ.md).
3. In the **Capture** panel on the right, choose the channels, **Sample rate**, **Threshold** and capture mode (Single / Repeat / Stream). To use a trigger, tick **Global trigger** and set its conditions.
4. Click **Capture** in the toolbar. Once the waveform appears, Ctrl + wheel zooms the time axis, Shift + wheel pans it, dragging pans the view, and a double-click adds a cursor.
5. Click **+ Decoder** above the channel list, pick a protocol and map each signal to a channel. Decode results are drawn above the matching channel.
6. **Save** stores this capture as a file. Load an existing waveform file with **Open**, or drag the file onto the page.

### Analog waveforms with the ADC module {#slogicweb-adc}

Plug an [ADC module](./Hardware_Specification.html#optional-adc-oscilloscope-module) into the SLogic32U3 and SLogicWeb replaces that group's 8 digital channels with one analog row, drawn on the same timeline as the remaining digital channels. You can watch SPI timing and power-rail ripple or an analog output side by side.

![Analog channel in SLogicWeb: the A0 analog row on top, digital channels below, automatic measurements on the right](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicweb-adc-measure_en.png)

> Above: analog channel `A0` and the digital channels on one timeline. The frequency, Vpp and RMS shown under the waveform and in the **Measure** panel are measured automatically.
>
> This is a **sample waveform**, not a live capture from a connected device: the data is a real ADC recording from the SLogicWeb repository (an AM signal on a carrier of about 3.3 MHz, 100 MS/s), packed into a 32-channel waveform file and opened offline in the web app. The digital channels have no signal connected, so they are flat. Voltages are converted for the 1× setting and only illustrate the UI. The other two figures in this section use the same sample.

In short: **whichever port the module is in, click that group's Analog button in the Capture panel, then pick the matching gain setting.**

| Module in | Analog channel | Digital channels used |
| :-: | :-: | :-: |
| port 0 | A0 | D0–D7 |
| port 1 | A1 | D8–D15 |
| port 2 | A2 | D16–D23 |
| port 3 | A3 | D24–D31 |

> Analog channels in SLogicWeb are currently available on the **SLogic32U3** only. With any other model connected, the **Analog** button is greyed out and its hint reads "The ADC module is only available on the SLogic32U3".

**Enabling it**

1. Plug the ADC module into one of the channel ports on the unit, and note the port number and the gain setting on the module's DIP switch. For wiring see [Hardware Guide · ADC oscilloscope module](./Hardware_Specification.html#optional-adc-oscilloscope-module).
2. Open SLogicWeb and click **Connect device** to connect the SLogic32U3.
3. In the **Channels** area of the **Capture** panel, each group of 8 channel chips has an **Analog** button to its right. Click the one for the group the module is plugged into.
4. Pick the gain setting, then check the threshold and sample rate. After you click **Analog**, the panel looks like the figure below.

   ![Capture panel after clicking Analog: the A0 range cell, the four switch-range buttons, and the sample-rate and threshold notes](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicweb-adc-enable_en.png)

   The figure (sample waveform) shows the UI right after clicking **Analog**. From top to bottom, the right panel shows these four things:

   - **Range cell**: the group's 8 channel chips are replaced by one cell reading `A0 ±16 V`, and a row `A0` appears in the channel list on the left. Seeing it means the previous step worked.
   - **Confirm the ADC module switch**: four buttons, `±16 V`, `±8 V`, `±4 V` and `±2 V`, matching the module's 1× / 2× / 4× / 8× gain. Click the one that matches the module's actual switch setting.
   - **Sample rate**: with an analog input enabled, the sample rate is locked to 100 MS/s or higher. If it was set lower, the page raises it and says so underneath ("Sample rate raised from … to …").
   - **Threshold**: select **1.5 V (3 V logic, official ADC)**; the note at the bottom of the panel says the same. The host reads the module's digital output through these 8 pins, so the threshold must match the module's output level, not the level of the signal you are measuring.

5. Click **Capture**.
   - If it worked: the `A0` row draws the analog waveform, with a voltage ruler and a V/div readout at the right of the row.

> ⚠️ **You have to pick the right gain setting yourself.** The host cannot read the switch on the module; the page converts to volts using the setting you picked. A wrong choice does not damage anything, but every voltage reading is scaled by the wrong ratio. If you flip the switch on the module mid-session, change it in the range cell as well.

> 💡 **You can get to know the UI without a device.** After opening a 32-channel capture file (`.sr` or `.lwcap`), the **Analog** button works the same way — that is how the figures here were taken. Captures with ADC data that you saved earlier can be reviewed offline the same way.

**Common operations while viewing**

- **Vertical scale**: on the voltage ruler at the right of the row, the wheel changes V/div, dragging moves the trace up and down, `A` autosets the vertical scale, and a double-click or `Home` resets it. These change the display only, not the capture.
- **Automatic measurements**: in the **Measure** panel on the right, click **Add measurement…** and choose from Frequency, Period, Duty, Vpp, Max, Min, Mean and RMS. Results also appear under the waveform, as in the first figure of this section.
- **FFT**: in the **Measure** panel, switch from **Time** to **FFT**. The plot area becomes a spectrum with the peak frequency marked; see the figure below. The spectrum is computed over the part currently in view, so widen the view to cover a longer time span for finer frequency resolution.
- **XY**: switch to **XY** in the same place. It needs two analog channels enabled.
- **Analog trigger**: choose **Analog** as the trigger source; rising and falling edges are supported. Drag the trigger line on the ruler to set the level. Digital and analog triggers cannot be combined; pick one.
- **Overlaying several channels**: with more than one module, tick **Overlay** in the analog row's settings (the gear on the row) to draw the analog channels in one row for comparison. Each keeps its own color and scale.

![FFT view: the A0 spectrum with the peak marked at about 3.4 MHz](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicweb-adc-fft_en.png)

> Above (sample waveform): the `A0` spectrum after switching to FFT. The peak is labelled with its frequency and level, and the panel on the right lists the analysis parameters such as sample rate, window and resolution.

**Limits to know**

- In a group with analog enabled, the 8 pins carry ADC data only. They cannot be used as digital channels, and digital triggers set on that group are ignored. The other groups capture digitally as usual.
- A waveform clipped flat at the top or bottom, with a "touches ADC rail" note, means the signal exceeds the current range: switch the module to a larger range (lower gain) and change the setting on the page to match.
- With many channels on and the sample rate raised by the analog input, the capture may exceed the USB bandwidth. The page then tells you to lower the sample rate or turn off channels you do not need.
- The device test-pattern mode under **Advanced** does not support analog voltage display or analog triggers. Keep it on **Normal** to view real signals.

### Let an AI agent operate the web app {#slogicweb-agent}

SLogicWeb has an **Agent** button at the top right of the toolbar. It lets your own AI agent connect to the page you have open and press the buttons for you.

The page has **no chat box and stores no API key**. The AI runs under your own account, in your own agent program on your computer (the kind that can run commands locally; any vendor's coding agent will do). It attaches to the page through the browser's remote-debugging interface and can do exactly what you can do by clicking the UI.

**What it can do for you**

- Read the current state: which device is connected, sample rate, channels, trigger, attached decoders.
- Get an overview of the signals: per-channel statistics and edge positions, enough to tell which line is active and roughly how fast.
- Set capture parameters and start / stop a capture.
- Attach protocol decoders, read the decoded results and move the view to a particular result.
- Combine 8 data lines into one value, or view them as one analog waveform.

For example, faced with a waveform whose content you do not know, you can simply say:

> Look at the current capture, find which channel has data, work out the protocol and rate, then decode it and tell me what it says.

The agent first reads the edge statistics of every channel, finds the one that toggles, estimates the baud rate from the shortest pulse, asks to attach the matching decoder, and finally reads the decoded bytes back to you.

**Getting started**

1. Open [slogic.sipeed.com](https://slogic.sipeed.com) in Chrome or Edge, click **Agent** at the top right, then click **Copy prompt**.
2. Paste the prompt into your AI agent. It already contains the page address, the command to launch the browser and the available actions; **the agent launches the browser and attaches to the page by itself**.
   - If it worked: in the browser window the agent opened, open the **Agent** dropdown — the status changes from "Waiting for an agent to connect" to "Connected: …".
3. In **the browser window the agent opened**, click **Connect device** yourself and pick your SLogic in the dialog. USB authorization needs your own click; the AI cannot do it for you. If you are only analyzing an existing waveform file, skip this step and load the file with **Open**.
4. Tell the agent what you want in plain language.
5. When the agent wants to start a capture, stop a capture or attach a decoder, a dot appears on the **Agent** button and the request is listed under **Pending approval** in the dropdown. It runs only after you click **Approve**. If you click **Deny**, or do not respond within 60 seconds, it does not run.

![Agent dropdown: connected, with a request to attach a decoder waiting for approval](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicweb-agent-approve_en.png)

> Above: the agent is connected and has asked to attach the UART decoder; it is waiting for your approval.

**Action permission**

**Action permission** in the dropdown sets how far the AI may go on its own:

- **Ask before capture and decoder actions** (default): reading state, moving the view and changing settings run directly; starting / stopping a capture and attaching a decoder need your approval. Use this normally.
- **Allow actions**: none of the above asks any more. Suited to long, unattended, repeated captures.
- **Read-only**: it can only read state and move the view; any request that would change settings or the capture is refused. Suited to when you only want the AI to look and explain.

**Recent activity** at the bottom of the dropdown logs what the AI did recently and the outcome of each approval, so you can review it.

> ⚠️ Approval here guards against mistakes; it is not a security boundary. The agent comes in through the browser's remote-debugging port, and any program that can reach that port can already control the whole page. Use it only on your own computer, only with an agent you trust, and close the browser window with the debugging port when you are done.

To make the agent more fluent with the page, have it read the skill description in the repository first: [slogicweb Skill](https://github.com/sipeed/SLogicWeb/blob/main/.claude/skills/slogicweb/SKILL.md).

> **How does this relate to the sigrok-cli Plugin?** Both let AI help you use the SLogic; the difference is what the AI operates. Here it operates the web UI in front of you: you see the waveform as it works and can approve each step. [SLogic with an AI Agent](../slogic_agent/readme.md) covers the AI driving the command-line `sigrok-cli` directly, with no UI, which suits long unattended captures, scripting and batch reproduction. How to give the AI a good goal and how to verify its conclusions are covered in more detail on that page, and apply to both paths.

---

## SLogicView

> 💡 The decoder-list figures in the Protocol decoding section still use PulseView screenshots from the same code base (identical decoders and workflow); the rest are now actual SLogicView captures and screen recordings.

### Connect the device

Best practice: **connect the device to a USB3 port first, then launch the app** so it auto-detects on startup.

If the app is already running, click **Connect to Device**, choose the driver, click **Scan**, then select the device found.

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-overview.mp4" autoplay loop muted playsinline></video>

The main window has a few areas:

- **Top toolbar**: device selection, capture depth, sample rate, run/stop, zoom and cursor tools
- **Left channel bar**: channel on/off, color, voltage threshold
- **Center waveform area**: waveform display, decode annotations
- **Decoder panel**: add and configure protocol decoders

> If no device is found, first check the ACT indicator is cyan. Blue only means the USB3 link is not established. On Linux also confirm the udev rule is installed. See the [FAQ](./FAQ.md).

### Stream capture

The SLogic32U3 uses **Stream mode**: data streams back to the host in real time, so capture length is unlimited in theory, bounded only by disk. The onboard 2 Gbit DDR3 acts as an elastic buffer to smooth USB jitter, sustaining 800 MB/s (6.4 Gbps) in practice.

This means no trade-off between "capture depth" and "sample rate" — you can capture continuously for a long time without being capped by device-side buffer size.

### Sample rate vs channel count

| Channels on | Max sample rate | Data rate |
| - | - | - |
| 4 ch | 1400 MHz | 5.6 Gbps |
| 8 ch | 800 MHz | 6.4 Gbps |
| 16 ch | 400 MHz | 6.4 Gbps |
| 32 ch | 200 MHz | 6.4 Gbps |

8 / 16 / 32 channels all hit the 6.4 Gbps bandwidth ceiling; 4 channels are bounded by the 1400 MHz max sample clock.

> **Fewer channels on, higher sample rate available — but only in fixed groups; you cannot pick arbitrary channels:**
> - 4 channels → fixed **D0–D3**
> - 8 channels → fixed **D0–D7**
> - 16 channels → fixed **D0–D15**
> - 32 channels → all D0–D31
>
> The enabled set is always the contiguous low channels starting at D0. **Arbitrary channel combinations are not supported** (e.g. you cannot capture only D5, D10, D20 at a high rate). When wiring, connect the signals you want to capture fast to contiguous channels starting at D0.

For reference, the USB3.0-based DreamSourceLab DSLogic U3Pro32 in Stream mode is roughly 16ch@125MHz, 32ch@50MHz (per its public datasheet); the SLogic32U3 is 16ch@400MHz, 32ch@200MHz, about 3–4× the stream rate.

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-channel-samplerate.mp4" autoplay loop muted playsinline></video>

> The clip above: switching the channel count (32 / 16 / 8 / 4) in the Configure panel changes the available sample rate.

Captured channels can be recolored, resized and reordered in the view so related buses sit together (display only, does not affect capture):

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-channel-order.mp4" autoplay loop muted playsinline></video>

### How to choose the sample rate

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-sample-depth.mp4" autoplay loop muted playsinline></video>

- Rule of thumb: **10–100×** the highest frequency of the signal.
- Too low and you miss edges, distorting the waveform or failing the decode.
- Too high and you capture meaningless glitches while using more memory and disk.
- Sample rate × depth sets the storage used; confirm free disk before a long capture.

### Voltage threshold

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-threshold.mp4" autoplay loop muted playsinline></video>

Set the logic decision threshold in the left channel bar, 0–6 V in 0.1 V steps. Below it = 0, above it = 1. For suggested thresholds per logic level see the [Hardware Guide](./Hardware_Specification.html#Threshold-voltage).

### Triggers

The SLogic32U3 supports **multi-channel, multi-edge combination triggers**. You can set rising, falling, any-edge or level conditions per channel and combine them, and there is a **pre-trigger** to see what happened before the event.

| Scenario | Trigger setting |
| - | - |
| Catch one UART frame | RX falling edge (start bit) |
| Catch an I²C transaction | SDA falling while SCL high (start condition) |
| Catch an SPI chip-select cycle | CS falling edge |
| Catch a reset anomaly | RESET falling edge |

### Browsing and cursor measurement

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-waveform.mp4" autoplay loop muted playsinline></video>

| Action | How |
| - | - |
| Pan the view | hold the left button and drag |
| Horizontal zoom (time) | scroll wheel, or `−` / `+` |
| Horizontal pan (time axis) | Shift + wheel, or Alt + wheel |
| Vertical pan | Ctrl + wheel |

Add cursors from the **Cursors** toolbar button, then measure the time between two points to derive baud rate, pulse width, event interval and so on.

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-cursors.mp4" autoplay loop muted playsinline></video>

### Protocol decoding

![150+ protocol decoders](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/pv-decoders.webp)

![Multi-protocol decoding](../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/pulseview-multi-decode.jpg)

<video src="../../../zh/logic_analyzer/slogic32u3/assets/Screenshots/slogicview-decode-pwm.mp4" autoplay loop muted playsinline></video>

> SLogicView decoding a live PWM signal.

The sigrok ecosystem offers 150+ protocol decoders covering I²C, SPI, UART, CAN, SDIO, 1-Wire, USB, Modbus and other common buses.

1. Open the Decoder panel and choose the protocol.
2. Configure the pin mapping, matching each decoder signal to the wired channel.
3. Configure protocol parameters: baud rate, byte order, clock polarity/phase, CS polarity, etc.
4. The decoded result overlays as annotations below the waveform; click for details.
5. Decoders can be **stacked** — e.g. put `eeprom24xx` on top of I²C to read memory transactions directly.

**Common reasons a decode fails:**

| Symptom | Usually |
| - | - |
| No decode output at all | wrong pin mapping, or wrong protocol params (baud, polarity) |
| Fragmented output, many errors | sample rate too low; raise it and recapture |
| The waveform itself looks blocky/distorted | threshold off, or sample rate too low |
| Occasional bad frames | poor grounding; add a ground close by |

> Empty output only means the current config produced no annotations, **not** that there is no traffic in the waveform. Go back to the waveform and confirm the levels are changing.

### File operations

- **Save session**: saves samples, channel config, trigger and decoder state.
- **Export**: CSV, VCD and more; VCD opens in GTKWave.
- **Import**: load an existing `.sr` waveform directly; offline analysis needs no device.

---

## ALL LOGIC (community project)

[ALL LOGIC](https://github.com/sipeed/ALL-LOGIC) is a fine community-maintained host app, built on DreamSourceLab's open-source **[DSView](https://github.com/DreamSourceLab/DSView)** (which itself derives from sigrok's PulseView).

Its idea is a **multi-vendor universal host app**: on top of the original DSView code it adds community drivers for various logic analyzers, so one app drives many devices on the market.

**Who it's for**: if you are already used to the DSView or DSLogic interface, ALL LOGIC works exactly the same — zero migration cost.

Supported devices include the Sipeed SLogic Combo 8 / 16U3 / 32U3, the CH32H417 open-source logic analyzer, PXLogic32U3, ALIENTEK ATK-Logic, nanoDLA / FX2 and more; the DreamSourceLab instruments DSView already supported still work.

Other features:

- A built-in **MCP interface**, so an AI client can drive capture and decode directly.
- Shares the libsigrok family of drivers and decoders with the official apps, so protocol coverage matches.

> ALL LOGIC is community-maintained; report issues and requests on its [project Issues](https://github.com/Doukeyi-X/ALL-LOGIC/issues).

## ngscopeclient

For scenarios needing GPU-accelerated rendering, Filter Graph analysis and mixed-signal observation. For full install and connection see the [ngscopeclient guide](../ngscopeclient/ngscopeclient.md).

32U3 notes:

- **Single binary, all-UI config**: just run it; connection, capture mode and parameters are all set in the UI.
- **Connect the device**: add and select the SLogic device in the UI; once connected, the channel panel shows 32 channels.
- **Filter Graph**: unifies protocol decode, math and measurement as Filter nodes you can chain.
- **ADC analog mode**: once enabled in the UI, it merges digital pins into 4 analog channels A0–A3 (8-bit) for scope-style observation. Requires the [optional ADC module](./Hardware_Specification.html#optional-adc-oscilloscope-module). For the equivalent in the web app see [Analog waveforms with the ADC module](#slogicweb-adc).

---

## sigrok-cli (command line)

For automation, CI and headless capture.

```bash
# scan devices
sigrok-cli --scan

# read device capability (supported sample rates, channels, etc.)
sigrok-cli -d sipeed-slogic-analyzer --show

# capture: only D0, 500k samples at 10 MHz, save as .sr
sigrok-cli -d sipeed-slogic-analyzer \
  --config samplerate=10m -C D0 \
  --samples 500k -o capture.sr

# decode an existing waveform
sigrok-cli -i capture.sr -P uart:rx=D0:baudrate=115200 -A uart

# export to VCD for GTKWave
sigrok-cli -i capture.sr -O vcd > capture.vcd
```

Common options:

| Option | Meaning |
| - | - |
| `--config samplerate=` | sample rate, e.g. `10m`, `200m` |
| `-C` | channels to enable, comma-separated, e.g. `D0,D1,D2` |
| `--samples` | number of samples |
| `--time` | capture duration (ms), alternative to `--samples` |
| `--triggers` | trigger condition, e.g. `D0=f` for D0 falling edge |
| `-P` | protocol decoder and its parameters |
| `-o` / `-i` | output / input waveform file |

> Capture time (s) = samples ÷ sample rate. For example, 500k samples at 10 MHz is 50 ms.

---

## Firmware Update

SLogic32U3 firmware is updated online with the web tool **[SLogic Firmware Update](https://slogic.sipeed.com/ota/)** — no host software to download or install; download the firmware file below.

- **Browser**: Chrome, Edge or another Chromium-based browser on a computer (updates use WebUSB, which Firefox and Safari do not support).
- **Driver**: no driver is needed on Windows. On Linux, run the following once to allow your user to access the analyzer, then re-plug it (the page shows it too):
  ```bash
  sudo tee /etc/udev/rules.d/60-slogic.rules >/dev/null <<'END'
  SUBSYSTEM=="usb", ATTRS{idVendor}=="359f", ATTRS{idProduct}=="0300|3031|3032|30f1|30f2", MODE="0666", TAG+="uaccess"
  END
  sudo udevadm control --reload-rules && sudo udevadm trigger
  ```
- **USB cable**: use a USB data cable plugged directly into the computer, not a charging-only cable or an unpowered hub. A 10 Gbps port is recommended; see [Quick Start · Connect the device](./Quick_Start.html#Connect-the-device).
- **Firmware downloads**: [SLogic32U3 firmware](https://dl.sipeed.com/shareURL/SLogic/SLogic32U3/4_Firmware) (`app.bin`); future updates are published here too.

### Update steps

1. Download the latest firmware file.
2. Open [https://slogic.sipeed.com/ota/](https://slogic.sipeed.com/ota/) in Chrome / Edge, connect the SLogic32U3 with a USB cable and click **Select device**.
3. The page restarts the SLogic32U3 in update mode automatically (LED cyan with a slow red blink); select the update-mode device (usually shown as "SLogic DFU") in the browser dialog. You can also enter update mode by pressing the recessed MODE button with a pin; see [Hardware Guide · MODE Button](./Hardware_Specification.html#MODE-Button).
4. Choose the downloaded firmware file and click **Update firmware**. Keep the device connected and the page open until the update finishes.
5. When the update finishes the device restarts with the new firmware (LED steady cyan) and returns to APP mode.

> In principle the update only replaces the SLogic firmware and never touches the **DFU** (update-mode) function. Even if an update fails, the device stays in update mode — keep it connected and run the update again.

---

## Known Limits

| Limit | Notes |
| - | - |
| Trigger (ngscopeclient) | the ngscopeclient integration currently supports single-channel, single-edge triggers only. For multi-channel or multi-edge combinations use SLogicView or sigrok-cli |
| Rate drops with channel count | 8 / 16 / 32 channels already hit the 6.4 Gbps ceiling and cannot go higher; trade channels for a higher rate |
| Long capture bounded by disk | Stream mode is unlimited in theory, but rate × depth directly sets disk usage |
| Web app browser requirement | SLogicWeb relies on WebUSB; Firefox and Safari do not work |
| Web app capture rate | a browser can only process data so fast and may not keep up with the full 800 MB/s (6.4 Gbps) stream, so the web app is suited to quick debugging only; for full-speed capture use a native host app such as SLogicView |
| ADC with digital capture | both can run together: the ADC module takes the corresponding 8 digital inputs, and unused groups remain available for digital capture |
| Where to use ADC analog channels | enable them in SLogicWeb or ngscopeclient; see [Analog waveforms with the ADC module](#slogicweb-adc) and [ngscopeclient](../ngscopeclient/ngscopeclient.md) respectively |
| ADC gain setting is confirmed by hand | the host cannot read the switch on the module; pick the same setting in the host app, otherwise voltage readings are scaled wrongly |

---

## AI Agent integration

There are two ways to let AI help you use the SLogic, and they can be used together:

- **The Agent button in SLogicWeb**: the AI operates the web UI in front of you. Good for letting it work while you watch the waveform, approving each step. Start at [Let an AI agent operate the web app](#slogicweb-agent).
- **sigrok-cli Plugin**: the AI drives the command-line `sigrok-cli` directly. Good for long unattended captures, scripting and batch reproduction. Start at [SLogic with an AI Agent](../slogic_agent/readme.md).

How to give the AI a goal, how to verify its conclusions, and complete case studies are all on the [SLogic with an AI Agent](../slogic_agent/readme.md) page.
