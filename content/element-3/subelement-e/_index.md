---
title: "Subelement E: Digital Logic"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
weight: 5
status: "draft"
summary: "How two-state voltage levels scale through logic gates, flip-flops, multivibrators, counters, memory, microprocessors, and data converters to control modern commercial radio hardware."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement E: Key Topics 33–40)"
  - "U.S. Navy NEETS Module 13 — Introduction to Number Systems and Logic (NAVEDTRA 14185)"
  - "U.S. Navy NEETS Module 22 — Introduction to Digital Computers (NAVEDTRA 14194)"
---

Modern commercial radios are hybrid machines. Even when the antenna and power amplifier are purely analog RF stages, digital circuits choose the operating channel, divide VCO frequencies inside the PLL synthesizer, store MMSI identities and frequency tables, decode DSC or avionics data frames, and guard against software lockups. Subelement E (**Key Topics 33 through 40**) builds digital electronics from the voltage on a single IC pin all the way up to a complete microprocessor-controlled radio.

## How the Pieces Connect

Digital systems look complex from the outside, yet they are built from a surprisingly small ladder of abstractions—each layer constructed directly from the one beneath it:

### 1. Turning Analog Voltages Into Logical Decisions (KT 33, KT 34, KT 35)
Every digital chip is still an analog transistor circuit underneath; it simply divides its supply rail into two guaranteed legal voltage bands—**LOW** and **HIGH**—separated by an indeterminate no-man's-land. Starting with classic +5 V **TTL** voltage thresholds, floating-HIGH input behavior, and logic-probe diagnostics (KT 33) grounds your troubleshooting in real bench measurements. Once voltages represent binary `0` and `1`, **combinational logic gates** (AND, OR, NOT, NAND, NOR, and XOR, KT 34) combine inputs according to fixed truth tables, with inversion bubbles flipping output states. Key Topic 35 tests whether you can stay clear-headed when conventions flip between positive and negative logic and trace multi-gate schematics step by step (official FCC Figures 3E12–3E14).

### 2. Adding Time, State, and Frequency Division (KT 36, KT 37, KT 40)
Pure combinational gates have no memory—the moment an input changes, the output changes. Wrapping feedback around switching stages introduces **time and state** through the three **multivibrator** families (KT 37): **astable** circuits with zero stable states that run continuously as clocks, **monostable** one-shots with one stable state that shape fixed-width timing pulses, and **bistable** circuits with two stable states.

That bistable element is the **flip-flop** (KT 36)—a 1-bit memory cell that holds its state until clocked. Comparing R-S and J-K toggle behavior reveals how flip-flops do double duty in radios: wired sideways, they form **shift registers** that move serial data bits; cascaded end-to-end, each toggle stage cuts an input clock frequency in half. That exact principle scales directly into **decade counters, binary/BCD dividers, and high-speed RF prescalers** (KT 40), which are the digital backbone of the PLL frequency synthesizers you saw in Subelement D.

### 3. Stored Programs and the Analog Boundary (KT 38, KT 39, KT 40)
Grouping thousands or millions of storage cells behind address and data buses creates **semiconductor memory** (KT 38)—non-volatile ROM holding permanent firmware alongside volatile RAM (including dynamic RAM that must be refreshed periodically before its capacitor charges leak away), where pin counts directly determine addressable storage capacity. A **microprocessor or microcontroller** (KT 39) orchestrates that memory using a master clock, an Arithmetic Logic Unit (ALU), shared data buses, and a **watchdog timer** that automatically resets a hung controller inside unattended repeaters or shipboard gear. Finally, because antennas radiate continuous waves and operators speak analog audio, **ADCs and DACs** (KT 40) serve as the translators at both ends of the digital core.

## What to Keep in Mind While Studying

As you move through Key Topics 33–40, keep connecting the binary diagrams back to real radio hardware. A flip-flop divider isn't an abstract puzzle—it is how a VHF radio locks onto Channel 16. A watchdog timer isn't trivia—it is why a mountaintop repeater recovers on its own after a power glitch. And the binary/ADC/DAC foundations you build here will reappear directly in SDR/DSP receivers (Subelement M) and digitized radar displays (Element 8).
