---
title: "Logic Gates"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 34
weight: 34
status: "draft"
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
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

Every microprocessor, frequency counter, PLL programmable divider, and radar timing generator is constructed from combinations of just a handful of elementary binary decision circuits called **logic gates**. Each gate accepts one or more binary inputs (`0` or `1`) and generates a single binary output according to an exact Boolean rule. Mastering the five fundamental gates (**AND**, **NAND**, **OR**, **NOR**, **NOT**) plus **XOR** prepares you both for direct definition questions here and for tracing multi-gate schematics in Key Topic 35.

---

## The Five Core Logic Gates (Plus XOR)

### 1. AND Gate — "ALL Inputs Must Be 1"
Think of an **AND gate** like two safety interlock switches wired in **series** on a high-voltage transmitter cabinet: the transmitter only turns ON (`1`) if *both* Door Switch A **AND** Door Switch B are closed (`1`).
- Formally, **an AND gate produces a logic "1" at its output only if all inputs are logic "1"** {{< q "3-34E1" >}}.
- Put in voltage-level terms, **an AND gate provides an active high output when both inputs are active high** {{< q "3-34E6" >}}. (If *any* input is `0`, the output is `0`.)

### 2. NAND Gate — "NOT-AND" (Inverted AND)
Add a small inversion bubble to the output of an AND gate and you get a **NAND gate** (famous for being a "universal gate" from which any other digital circuit can be built!). Its output is the exact opposite of an AND gate:
- An AND gate outputs `1` only when all inputs are `1`.
- Therefore, **a NAND gate produces a logic "0" at its output only when all inputs are logic "1"** {{< q "3-34E2" >}} (and outputs `1` whenever *any* input is `0`).

### 3. OR Gate — "ANY Input Is 1"
Think of an **OR gate** like two push-to-talk or alarm buttons wired in **parallel**: the warning buzzer sounds (`1`) if Sensor A **OR** Sensor B (or both!) triggers (`1`).
- Formally, **an OR gate produces a logic "1" at its output if any input is logic "1"** {{< q "3-34E3" >}}. (Its output is `0` *only* when all inputs are `0`.)

### 4. NOR Gate — "NOT-OR" (Inverted OR)
Add an inversion bubble to the output of an OR gate and you get a **NOR gate** (the other universal gate). Its output flips every row of the OR truth table:
- An OR gate outputs `1` if any (or all) inputs are `1`.
- Therefore, **a NOR gate produces a logic "0" at its output if any or all inputs are logic "1"** {{< q "3-34E4" >}} (and outputs `1` *only* when all inputs are `0`).

### 5. NOT Gate (Inverter) — "Opposite of Input"
A **NOT gate** (commonly called an **inverter**) has a single input and a single output with an inversion bubble at its triangle tip. It simply flips the binary state:
- Formally, **a NOT gate produces a logic "0" at its output when the input is logic "1" and vice versa** {{< q "3-34E5" >}}.

### Bonus Contrast: XOR (Exclusive-OR) Gate
An **XOR** gate outputs `1` only when its two inputs are **different** (`0,1` or `1,0`)—and outputs `0` when both inputs are `1` (which is why XOR fails `3-34E6`!).

---

## Complete Two-Input Truth Table Reference

| Input A | Input B | **AND** | **NAND** | **OR** | **NOR** | **XOR** | **NOT A** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `1` | `0` | `1` | `0` | `1` |
| `0` | `1` | `0` | `1` | `1` | `0` | `1` | `1` |
| `1` | `0` | `0` | `1` | `1` | `0` | `1` | `0` |
| `1` | `1` | **`1`** | **`0`** | **`1`** | **`0`** | `0` | `0` |

{{< diagram src="diagrams/e3-kt34/logic-gate-gallery.svg" caption="Standard ANSI/IEEE logic gate symbols, inversion bubbles, one-line rules, and compact truth tables for AND, OR, NOT, NAND, NOR, and XOR gates (3-34E1–3-34E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Read "0" vs. "1" and "ONLY" vs. "ANY" Carefully:**
  - **AND (`3-34E1`, `3-34E6`):** Output **`1`** **only** if **all** inputs are `1`.
  - **NAND (`3-34E2`):** Output **`0`** **only** when **all** inputs are `1`.
  - **OR (`3-34E3`):** Output **`1`** if **any** input is `1`.
  - **NOR (`3-34E4`):** Output **`0`** if **any or all** inputs are `1`.
  - **NOT (`3-34E5`):** Output **`0`** when input is **`1`** and vice versa.
- **AND vs. XOR on `3-34E6`:** When *both* inputs are active high (`1, 1`), **AND** outputs active high (`1`), whereas XOR outputs `0`!

{{< pool-quiz >}}
