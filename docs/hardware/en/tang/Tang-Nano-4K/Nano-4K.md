# Tang Nano 4K 

> Edit on 2022.08.16

## Introduction

Tang Nano 4K is a development board designed based on [Gowin](https://www.gowinsemi.com/en/) little-bee GW1NSR-LV4CQN48PC6/I5 FPGA chip. The board is equipped with camera interface and HDMI interface. There is also an onboard USG-JTAG debugger, which make it convenient for users to use. Its Cortex-M3 hardcore can help users study mcu.

![Tang Nano 4K](./assets/4k-1.jpg)
![Tang Nano 4K](./assets/4k-2.jpg)

## Specs

The GW1NSR-LV4CQN48PC6/I5 on the Tang Nano 4K development board is a System-in-Package (SiP) chip, which integrates a GW1NS series FPGA (Field Programmable Gate Array) and a PSRAM memory chip.

- The sheet below shows difference with previous product

| model               | Tang Nano 1K          | Tang Nano 4K   |
| ------------------- | --------------------- | -------------- |
| FPGA chip           | GW1NZ-LV1             | GW1NSR-LV4C    |
| logic units         | 1152                  | 4608           |
| Register            | 864                   | 3456           |
| Hard processor      | none                  | ARM Cortex M3  |
| Block SRAM(bits)    | 72K                   | 180K           |
| Number of PLL       | 1                     | 2              |
| Number of I/O Bank  | 4                     | 4              |
| Number of users I/O | 48                    | 44             |
| Screen interface    | 40P RGB LCD interface | HDMI interface |
| camera interface    | None                  | DVP interface  |
| Size                | 58.4mm\*21.3mm        | 60mm\*22.86mm  |

### Pinmap

![Pinmap](./../../../zh/tang/Tang-Nano/assets/Tang_nano_4K_0813.jpg)

## Development software

Visit [install ide](https://wiki.sipeed.com/hardware/en/tang/common-doc/install-the-ide.html) to setup your programming environment.

## Burn firmware

Tang Nano 4K uses the onboard BL702 for jtag, with which to burn bitstream.

Run the Programmer in Gowin IDE to download firmware into FPGA.

## Informations

- [Datasheet](https://dl.sipeed.com/shareURL/TANG/Nano%204K/HDK/01_Specification)
- [Schematic](https://dl.sipeed.com/shareURL/TANG/Nano%204K/HDK/02_Schematic)
- [Bit number map](https://dl.sipeed.com/shareURL/TANG/Nano%204K/HDK/03_Bit%20number%20map)
- [Dimensional drawing](https://dl.sipeed.com/shareURL/TANG/Nano%204K/HDK/04_Dimensional%20drawing)
- [3D File](https://dl.sipeed.com/shareURL/TANG/Nano%204K/HDK/05_3D%20file)
- [hip Manual](https://dl.sipeed.com/shareURL/TANG/Nano%204K/HDK/06_Chip%20Manual)

- [Examples](https://wiki.sipeed.com/hardware/en/tang/common-doc/examples.html)

## Addition

1. If you have trouble with this board, you can join our telegram ([https://t.me/sipeed](https://t.me/sipeed)), [Discord Sipeed Lab](https://discord.gg/V4sAZ9XWpN) or contact us on X (https://x.com/SipeedLab). Leaving message below is also OK.
2. Visit [Tang questions](https://wiki.sipeed.com/hardware/en/tang/common-doc/questions.html) first if you have any trouble.
3. Debugging Cortex-M3, we suggest to use serial-port debug way. If you are excellent enough you can try other ways to debug it.
4. THe HDMI ports are multiplexed as IO and routed to the pin headers. The actual results of the IO which are multiplexed with HDMI pins on the pin headers may not be consistent with what you want because of the external pull up.
    ![nano_4k_hdmi_io](./../../../zh/tang/Tang-Nano-4K/assets/nano_4k_hdmi_io.png)
