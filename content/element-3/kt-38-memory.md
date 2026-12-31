---
title: "Memory"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 38
weight: 38
status: "draft"
summary: "Semiconductor memory types (RAM, DRAM refresh, non-volatile ROM), program/I/O terminology, and calculating memory cells from address and data pins."
questions:
  - "3-38E1"
  - "3-38E2"
  - "3-38E3"
  - "3-38E4"
  - "3-38E5"
  - "3-38E6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement E, Key Topic 38 — 3-38E1 through 3-38E6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

Modern commercial radios store channel tables, MMSI/DSC identities, receiver tuning presets, DSP filter coefficients, and operating firmware inside semiconductor memory chips wired straight to the transceiver's microprocessor. Understanding the distinction between volatile **RAM** (and why **DRAM** needs periodic refresh), permanent **ROM**, **programs**, **I/O**, and how **address-bus and data-bus pin counts** calculate exact memory capacity gives technicians the vocabulary to read digital board schematics and troubleshoot corrupted channel memory or dead boot ROMs.

---

## Core Semiconductor Memory Families: RAM, DRAM, and ROM

### 1. RAM (Random-Access Memory) — Read & Write Working Scratchpad
A microprocessor needs temporary working memory where it can rapidly read *and* write variables, stack pointers, and active receive/transmit buffers, jumping straight to any memory address in equal time without scanning sequentially from the beginning. Formally, **RAM (Random-Access Memory) is the semiconductor memory IC whose digital data can be written or read, and whose memory word address can be accessed randomly** {{< q "3-38E1" >}}. Standard RAM is *volatile*—losing its contents when DC power is removed (unless backed up by a coin-cell lithium battery or supercapacitor).

### 2. DRAM (Dynamic Random-Access Memory) — Periodic Refresh Required
RAM comes in two main physical technologies:
- **SRAM (Static RAM):** Uses tiny 6-transistor flip-flop latches for each bit. Fast and holds data automatically as long as power stays on, but physically bulky and expensive per megabyte.
- **DRAM (Dynamic RAM):** Stores each bit as a tiny electric charge on a microscopic **capacitor** paired with a single MOSFET switch. Because microscopic capacitors leak their charge away within milliseconds, support circuitry must read and rewrite every row hundreds of times per second! Thus, **DRAM (Dynamic Random-Access Memory) is the random-accessed semiconductor memory IC that must be refreshed periodically to maintain reliable data storage in its memory matrix** {{< q "3-38E6" >}}.

### 3. ROM (Read-Only Memory) — Fixed Permanent Firmware
When you power on a marine VHF radio or aircraft NAV/COMM unit, its microprocessor must immediately know how to initialize the PLL, scan the keypad, and enforce legal FCC maritime frequency bands—even after sitting unpowered for years. That permanent firmware lives in **non-volatile** read-only memory. Formally, **ROM (Read-Only Memory) is the semiconductor IC that has a fixed pattern of digital data stored in its memory matrix** {{< q "3-38E2" >}} (programmed permanently during manufacture, or via field-programmable variants like PROM, UV-EPROM, EEPROM, and Flash).

---

## Microprocessor Basics: Programs and I/O

* **Program:** Inside ROM or RAM sits an ordered list of binary opcodes and operands that tell the CPU step-by-step what to fetch, calculate, and control. **The name for a microprocessor's sequence of commands and instructions is a program** {{< q "3-38E4" >}}.
* **I/O (Input-Output):** A microprocessor locked inside its own silicon package is useless until it reads front-panel buttons, rotary encoders, PTT switches, and GPS NMEA data (*Inputs*) and drives LCD displays, frequency synthesizer registers, status LEDs, and TX/RX relays (*Outputs*). Accordingly, **within a microprocessor system, the term "IO" means Input-output** {{< q "3-38E3" >}}.

---

## Calculating Total Memory Cells From Address and Data Pins

This is a classic digital-hardware calculation that becomes effortless once you visualize a memory chip as a **spreadsheet grid**:
- Each **Address Bus pin** selects a binary row (`0` or `1`). With $A$ address pins, the chip can address **$2^A$ unique memory locations (words)**.
- Each **Data Bus I/O pin** carries 1 bit of the word stored at that row. With $D$ data pins, each memory word holds **$D$ individual 1-bit memory cells**.

Multiplying the number of addressable words by the number of bits per word gives total memory cells:

$$\text{Total Memory Cells (Bits)} = 2^{\text{(Address Pins)}} \times \text{(Data Pins)}$$

**Worked Exam Problem (`3-38E5`):** How many individual memory cells are contained in a memory IC that has **4 data bus I/O pins** and **4 address pins**?
1. Number of unique addresses (words): $2^4 = 16\text{ words}$ (addresses `0000` through `1111`).
2. Bits (cells) stored per word: $4\text{ bits}$ (a 4-bit nibble).
3. Total individual memory cells:
   $$16\text{ words} \times 4\text{ cells/word} = \mathbf{64\text{ memory cells}}$$ {{< q "3-38E5" >}}

*(Notice how this $16 \times 4$ organization matches real vintage TTL RAM chips like the classic 7489 64-bit scratchpad RAM!)*

{{< diagram src="diagrams/e3-kt38/memory-matrix-architecture.svg" caption="16 × 4 semiconductor memory matrix (4 address pins × 4 data pins = 64 cells) alongside quick-reference definitions for RAM, DRAM, ROM, Program, and I/O (3-38E1–3-38E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Memory Cell Math Trap (`3-38E5`):** Never just add ($4+4=8$) or multiply ($4\times 4=16$)! Address pins work in **binary powers of 2**: $2^4 = 16$ addresses $\times 4$ data bits $= \mathbf{64}$ cells!
- **DRAM Refresh (`3-38E6`):** Remember "**D**ynamic = **D**ischarges / needs periodic refresh" (**DRAM**).
- **RAM vs. ROM (`3-38E1` vs. `3-38E2`):** Written *and* read randomly = **RAM**; fixed pattern stored in matrix = **ROM**.

{{< pool-quiz >}}
