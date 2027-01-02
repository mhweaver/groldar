---
title: "Logic Gates"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 34
weight: 34
status: "fact-checked"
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

Microprocessors, frequency counters, PLL programmable dividers, and radar timing generators are all constructed from elementary binary decision circuits called **logic gates**. Each gate accepts one or more binary inputs (`0` or `1`, mapped to physical voltage bands as covered in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}})) and produces a single binary output according to an exact Boolean rule. Mastering the five fundamental gates (**AND**, **NAND**, **OR**, **NOR**, **NOT**) along with **XOR** prepares you to trace multi-gate schematics in [Logic Levels]({{< relref "/element-3/kt-35-logic-levels.md" >}}).

## The Five Core Logic Gates (Plus XOR)

### 1. AND Gate — All Inputs Must Be 1
An **AND gate** behaves like two safety interlock switches wired in *series* on a high-voltage transmitter cabinet: the transmitter turns on (`1`) only if *both* Door Switch A and Door Switch B are closed (`1`).
- Formally, **an AND gate produces a logic "1" at its output only if all inputs are logic "1"** {{< q "3-34E1" >}}.
- In voltage-level terms, **an AND gate provides an active high output when both inputs are active high** {{< q "3-34E6" >}} (if *any* input is `0`, the output is `0`).

### 2. NAND Gate — Inverted AND
Adding a small inversion bubble to the output of an AND gate creates a **NAND gate** (a universal gate from which any other digital logic function can be constructed). Its output is the exact inverse of an AND gate: while an AND gate outputs `1` only when all inputs are `1`, **a NAND gate produces a logic "0" at its output only when all inputs are logic "1"** {{< q "3-34E2" >}}, and outputs `1` whenever *any* input is `0`.

### 3. OR Gate — Any Input Is 1
An **OR gate** behaves like two alarm contacts wired in *parallel*: the warning indicator triggers (`1`) if Sensor A or Sensor B (or both) activates (`1`).
- Formally, **an OR gate produces a logic "1" at its output if any input is logic "1"** {{< q "3-34E3" >}} (its output is `0` *only* when all inputs are `0`).

### 4. NOR Gate — Inverted OR
Adding an inversion bubble to the output of an OR gate creates a **NOR gate** (the other universal gate), inverting every row of the OR truth table. Because an OR gate outputs `1` when any or all inputs are `1`, **a NOR gate produces a logic "0" at its output if any or all inputs are logic "1"** {{< q "3-34E4" >}}, and outputs `1` *only* when all inputs are `0`.

### 5. NOT Gate (Inverter) — Opposite of Input
A **NOT gate** (commonly called an **inverter**) has one input and one output marked with an inversion bubble at the triangle tip, reversing the binary state: **a NOT gate produces a logic "0" at its output when the input is logic "1" and vice versa** {{< q "3-34E5" >}}.

### Contrast: XOR (Exclusive-OR) Gate
An **XOR** gate outputs `1` only when its two inputs *differ* (`0,1` or `1,0`)—and outputs `0` when both inputs are `1` (or both `0`). Unlike an AND gate, an XOR gate therefore does *not* produce an active high output when both inputs are active high.

## Complete Two-Input Truth Table Reference

| Input A | Input B | **AND** | **NAND** | **OR** | **NOR** | **XOR** | **NOT A** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | `0` | `0` | `1` | `0` | `1` | `0` | `1` |
| `0` | `1` | `0` | `1` | `1` | `0` | `1` | `1` |
| `1` | `0` | `0` | `1` | `1` | `0` | `1` | `0` |
| `1` | `1` | **`1`** | **`0`** | **`1`** | **`0`** | `0` | `0` |

{{< diagram src="diagrams/e3-kt34/logic-gate-gallery.svg" caption="Standard ANSI/IEEE logic gate symbols, inversion bubbles, one-line rules, and compact truth tables for AND, OR, NOT, NAND, NOR, and XOR gates (3-34E1–3-34E6)." >}}

## Quick Exam Checkpoints

- **Output `1` vs. `0` and *Only* vs. *Any*:**
  - **AND:** Output **`1`** *only* if **all** inputs are `1` (provides active high output when both inputs are active high).
  - **NAND:** Output **`0`** *only* when **all** inputs are `1`.
  - **OR:** Output **`1`** if **any** input is `1`.
  - **NOR:** Output **`0`** if **any or all** inputs are `1`.
  - **NOT:** Output **`0`** when input is **`1`** and vice versa.
- **AND vs. XOR:** When *both* inputs are active high (`1, 1`), **AND** outputs active high (`1`), whereas XOR outputs `0`.

{{< pool-quiz >}}
