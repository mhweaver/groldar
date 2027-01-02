---
title: "Logic Gates"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 34
weight: 34
status: "ai-reviewed"
summary: "ANSI/IEEE symbols, inversion bubbles, and complete truth tables for AND, OR, NOT, NAND, NOR, and XOR logic gates."
questions:
  - "3-34E1"
  - "3-34E2"
  - "3-34E3"
  - "3-34E4"
  - "3-34E5"
  - "3-34E6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement E, Key Topic 34 — 3-34E1 through 3-34E6)"
  - "U.S. Navy NEETS Module 13 — Introduction to Number Systems and Logic (NAVEDTRA 14185)"
  - "U.S. Navy NEETS Module 22 — Introduction to Digital Computers (NAVEDTRA 14194)"

---

Microprocessors, frequency counters, PLL programmable dividers, and radar timing generators are all constructed from elementary binary decision circuits called **logic gates**. Each gate accepts one or more binary inputs (`0` or `1`, mapped to physical voltage bands as covered in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}})) and produces a single binary output according to an exact Boolean rule. Working with the five fundamental gates (**AND**, **NAND**, **OR**, **NOR**, **NOT**) along with **XOR** prepares you to trace multi-gate schematics in [Logic Levels]({{< relref "/element-3/kt-35-logic-levels.md" >}}).

## The Five Core Logic Gates (Plus XOR)

### AND Gate — All Inputs High
An **AND gate** works like two safety interlock switches wired in *series* on a high-voltage transmitter cabinet: power enables (`1`) only when both Door Switch A and Door Switch B are closed (`1`). Its output reaches **logic `1`** only when every input is `1` {{< q "3-34E1" >}}—equivalently, it drives an **active-high** output only when both inputs are active high {{< q "3-34E6" >}}. Any single `0` holds the output at `0`.

### NAND Gate — Inverted AND
Adding a small inversion bubble to the output of an AND gate creates a **NAND gate** (a universal gate from which any other digital logic function can be built). It flips every row of the AND response, dropping to **logic `0`** only when all inputs are `1` {{< q "3-34E2" >}} and sitting at `1` whenever any input is `0`.

### OR Gate — Any Input High
An **OR gate** mirrors two alarm contacts wired in *parallel*: the warning trips (`1`) if Sensor A, Sensor B, or both close (`1`). Its output rises to **logic `1`** if any input is `1` {{< q "3-34E3" >}}, dropping to `0` only when every input is `0`.

### NOR Gate — Inverted OR
Placing an inversion bubble at the tip of an OR gate forms a **NOR gate** (the second universal gate). It drops to **logic `0`** if any or all inputs are `1` {{< q "3-34E4" >}}, producing `1` only when all inputs sit at `0`.

### NOT Gate (Inverter) — Opposite State
A **NOT gate** (or **inverter**) has a single input and a bubble-tipped output that flips the binary state: **logic `0`** out when the input is `1`, and `1` out when the input is `0` {{< q "3-34E5" >}}.

### Contrast: XOR (Exclusive-OR) Gate
An **XOR** gate outputs `1` only when its two inputs *differ* (`0,1` or `1,0`)—and returns `0` when both match (`0,0` or `1,1`). Unlike an AND gate, an XOR gate stays low when both inputs are active high.

## Complete Two-Input Truth Table Reference

| Input A | Input B | **AND** | **NAND** | **OR** | **NOR** | **XOR** | **NOT A** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `1` | `0` | `1` | `0` | `1` |
| `0` | `1` | `0` | `1` | `1` | `0` | `1` | `1` |
| `1` | `0` | `0` | `1` | `1` | `0` | `1` | `0` |
| `1` | `1` | **`1`** | **`0`** | **`1`** | **`0`** | `0` | `0` |

{{< diagram src="diagrams/e3-kt34/logic-gate-gallery.svg" caption="Standard ANSI/IEEE logic gate symbols, inversion bubbles, one-line rules, and compact truth tables for AND, OR, NOT, NAND, NOR, and XOR gates (3-34E1–3-34E6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| AND (logic `1`) | Output `1` only when all inputs are `1` | {{< q "3-34E1" >}} |
| AND (active high) | Active-high output when both inputs are active high (XOR gives `0`) | {{< q "3-34E6" >}} |
| NAND | Output `0` only when all inputs are `1` | {{< q "3-34E2" >}} |
| OR | Output `1` if any input is `1` | {{< q "3-34E3" >}} |
| NOR | Output `0` if any or all inputs are `1` | {{< q "3-34E4" >}} |
| NOT (inverter) | Output `0` for input `1`, and vice versa | {{< q "3-34E5" >}} |

{{< pool-quiz >}}
