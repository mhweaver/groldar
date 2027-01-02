---
title: "Memory"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 38
weight: 38
status: "fact-checked"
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

Modern commercial radios store channel tables, MMSI/DSC identities, receiver tuning presets, DSP filter coefficients, and operating firmware inside semiconductor memory chips wired to the transceiver's processor buses. Distinguishing volatile **RAM** (including **DRAM** that requires periodic refresh) from fixed **ROM**, understanding **programs** and **I/O**, and calculating total storage cells from **address and data bus pin counts** are foundational skills across transceiver boards and digitized [radar memory systems]({{< relref "/element-8/kt-35-memory-systems.md" >}}).

## Core Semiconductor Memory Families: RAM, DRAM, and ROM

### 1. RAM (Random-Access Memory) — Read & Write Working Scratchpad
A processor needs temporary working memory where it can rapidly read and write variables, stack pointers, and active receive/transmit buffers, jumping directly to any memory address in equal time without scanning sequentially. Formally, **RAM (Random-Access Memory) is the semiconductor memory IC whose digital data can be written or read, and whose memory word address can be accessed randomly** {{< q "3-38E1" >}}. Standard RAM is *volatile*, losing its contents when DC power is removed unless backed up by a battery or supercapacitor.

### 2. DRAM (Dynamic Random-Access Memory) — Periodic Refresh Required
RAM is built in two primary physical technologies:
- **SRAM (Static RAM):** Uses multi-transistor [flip-flop]({{< relref "/element-3/kt-36-flip-flops.md" >}}) latches for each bit. It is fast and holds data automatically while power remains applied, though it is larger and more expensive per megabyte.
- **DRAM (Dynamic RAM):** Stores each bit as an electric charge on a microscopic **capacitor** paired with a single MOSFET switch. Because microscopic capacitors leak charge within milliseconds, support circuitry must read and rewrite every row dozens to hundreds of times per second. Thus, **DRAM (Dynamic Random-Access Memory) is the random-accessed semiconductor memory IC that must be refreshed periodically to maintain reliable data storage in its memory matrix** {{< q "3-38E6" >}}.

### 3. ROM (Read-Only Memory) — Fixed Permanent Firmware
When a marine VHF radio or aircraft NAV/COMM unit powers on, its processor must immediately initialize the synthesizer, scan the keypad, and enforce legal frequency bands—even after sitting unpowered for years. That permanent firmware resides in **non-volatile** read-only memory: **ROM (Read-Only Memory) is the semiconductor IC that has a fixed pattern of digital data stored in its memory matrix** {{< q "3-38E2" >}} (either mask-programmed during manufacture or stored in field-programmable variants such as PROM, EPROM, EEPROM, and Flash).

## Microprocessor Basics: Programs and I/O

* **Program:** Inside ROM or RAM sits an ordered sequence of binary opcodes and operands that instruct the [microprocessor]({{< relref "/element-3/kt-39-microprocessors.md" >}}) step-by-step on what to fetch, calculate, and control. **The name for a microprocessor's sequence of commands and instructions is a program** {{< q "3-38E4" >}}.
* **I/O (Input-Output):** A processor exchanges signals with external hardware by reading front-panel buttons, rotary encoders, PTT switches, and GPS NMEA feeds (*inputs*) while driving LCD displays, synthesizer registers, status LEDs, and TX/RX relays (*outputs*). **Within a microprocessor system, the term "IO" means Input-output** {{< q "3-38E3" >}}.

## Calculating Total Memory Cells From Address and Data Pins

A memory chip is organized internally like a grid:
- Each **Address Bus pin** selects a binary row (`0` or `1`). With $A$ address pins, the IC addresses **$2^A$ unique memory locations (words)**.
- Each **Data Bus I/O pin** carries 1 bit of the word stored at that row. With $D$ data pins, each memory word holds **$D$ individual 1-bit memory cells**.

Multiplying the number of addressable words by the number of bits per word gives the total number of memory cells:

$$\text{Total Memory Cells (Bits)} = 2^{\text{(Address Pins)}} \times \text{(Data Pins)}$$

**Worked Example:** Suppose a memory IC has **4 data bus I/O pins** and **4 address pins**.
1. Number of unique addresses (words): $2^4 = 16\text{ words}$ (addresses `0000` through `1111`).
2. Bits (cells) stored per word: $4\text{ bits}$ (a 4-bit nibble).
3. Total individual memory cells:
   $$16\text{ words} \times 4\text{ cells/word} = \mathbf{64\text{ memory cells}}$$ {{< q "3-38E5" >}}

*(This $16 \times 4$ matrix matches classic 64-bit TTL scratchpad RAM ICs such as the 7489.)*

{{< diagram src="diagrams/e3-kt38/memory-matrix-architecture.svg" caption="16 × 4 semiconductor memory matrix (4 address pins × 4 data pins = 64 cells) alongside quick-reference definitions for RAM, DRAM, ROM, Program, and I/O (3-38E1–3-38E6)." >}}

## Quick Exam Checkpoints

- **Memory Cell Calculation:** Address pins scale in binary powers of 2 ($2^A$), rather than adding or multiplying pins directly: $2^4 = 16$ addresses $\times 4$ data bits $= \mathbf{64}$ cells.
- **DRAM Refresh:** **Dynamic** RAM stores bits on leaky capacitors and therefore requires periodic refreshing to retain data.
- **RAM vs. ROM:** Memory whose data can be written and read randomly is **RAM**; memory with a fixed pattern stored in its matrix is **ROM**.

{{< pool-quiz >}}
