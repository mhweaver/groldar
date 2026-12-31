---
title: "Logic Levels"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 35
weight: 35
status: "draft"
summary: "Positive vs. negative logic conventions, truth table definitions, and multi-gate tracing for official FCC Figures 3E12–3E14."
questions:
  - "3-35E1"
  - "3-35E2"
  - "3-35E3"
  - "3-35E4"
  - "3-35E5"
  - "3-35E6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement E, Key Topic 35 — 3-35E1 through 3-35E6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

Real digital circuits do not run on abstract symbols `1` and `0`—they run on physical DC voltage levels called **HIGH** (more positive, such as $+5\text{ V}$ or $+3.3\text{ V}$) and **LOW** (more negative / closer to ground, such as $0\text{ V}$). Engineers choose a convention to map those voltages to binary digits, summarize multi-gate behavior in **truth tables**, and trace signals gate-by-gate across schematics with a logic probe. This Key Topic establishes **positive vs. negative logic**, defines the **truth table**, and walks through systematic gate tracing for official FCC **Figures 3E12, 3E13, and 3E14**.

---

## Positive Logic vs. Negative Logic Conventions

Any two distinct voltage levels (`HIGH` and `LOW`) can encode binary `1` and `0` in either of two conventions:

| Convention | **Logic `1`** Represented By | **Logic `0`** Represented By | Common Context |
| :--- | :---: | :---: | :--- |
| **Positive Logic** (Standard) | **High level** (`3-35E4`) | Low level | Standard TTL/CMOS data buses, math, FCC gate diagrams |
| **Negative Logic** (Active-Low) | Low level | **High level** (`3-35E1`) | Active-low chip-select (`CS̅`), reset (`RST̅`), and interrupt (`IRQ̅`) lines |

Check both exam stems carefully:
- **In a positive-logic circuit, a high level is used to represent a logic 1** {{< q "3-35E4" >}} (and a low level represents logic `0`).
- **In a negative-logic circuit, a high level is used to represent a logic 0** {{< q "3-35E1" >}} (and a low level represents logic `1`).

*(Notice how both questions have the exact same correct answer word—"High level"—for opposite reasons! Positive logic assigns HIGH = `1`; negative logic flips it so HIGH = `0`.)*

---

## What Is a Truth Table?

To document or verify how any single logic gate—or an entire multi-gate combinational decoder—responds to every possible pattern of binary inputs, engineers construct a **truth table**. Formally, **a truth table is a list of input combinations and their corresponding outputs that characterizes a digital device's function** {{< q "3-35E6" >}}. For a device with $n$ binary inputs, a complete truth table contains exactly $2^n$ rows (4 rows for 2 inputs, 8 rows for 3 inputs, etc.).

{{< diagram src="diagrams/e3-kt35/positive-vs-negative-logic.svg" caption="Positive logic (HIGH = 1, LOW = 0) vs. negative logic (LOW = 1, HIGH = 0) voltage mapping alongside a sample 2-input truth table (3-35E1, 3-35E4, 3-35E6)." >}}

---

## Tracing Multi-Gate Schematics: Figures 3E12, 3E13, and 3E14

Three exam questions present combinational networks of standard positive-logic gates (`AND`, `OR`, `NAND`, `NOR`, `NOT`) with given input levels (`H` / `1` or `L` / `0`) and ask you to determine the resulting logic levels at **test points A, B, and C**.

### Step-by-Step Bench Tracing Method
1. **Write `1` (HIGH) or `0` (LOW)** right on every input wire on the far left.
2. **Work strictly left-to-right**, gate by gate, writing each gate's output (`1` or `0`) onto its output wire before advancing to the next gate.
3. **Never miss an inversion bubble (`○`):** Check every gate tip! A tiny circle turns an `AND` into a `NAND`, an `OR` into a `NOR`, and a buffer into an inverter (`NOT`).
4. **Watch shared fan-out nodes:** Whenever a wire branches with a dot to feed two downstream gates, both branches carry the exact same logic state.

Applying this method to the three official Element 3 schematics yields:

1. **Figure 3E12 (Positive Logic):** Tracing the input levels through each stage gives **A is low, B is high, and C is high** {{< q "3-35E2" >}}.
2. **Figure 3E13 (Positive Logic):** Tracing the input levels through each stage gives **A is high, B is high, and C is high** {{< q "3-35E3" >}}.
3. **Figure 3E14 (Positive Logic):** Tracing the input levels through each stage gives **A is low, B is high, and C is high** {{< q "3-35E5" >}}.

{{< diagram src="figures/element3/fig-3e12.png" caption="Official FCC Figure 3E12: Positive-logic multi-gate schematic tracing inputs to outputs A=Low, B=High, C=High (3-35E2)." >}}

{{< diagram src="figures/element3/fig-3e13.png" caption="Official FCC Figure 3E13: Positive-logic multi-gate schematic tracing inputs to outputs A=High, B=High, C=High (3-35E3)." >}}

{{< diagram src="figures/element3/fig-3e14.png" caption="Official FCC Figure 3E14: Positive-logic multi-gate schematic tracing inputs to outputs A=Low, B=High, C=High (3-35E5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Negative Logic Trap (`3-35E1`):** Read carefully! Negative logic does *not* use negative transitions—it simply reverses the level assignment so **High level = logic `0`** (and Low level = logic `1`).
- **Don't Confuse Truth Tables With Op-Amps (`3-35E6`):** Eliminate both op-amp distractors immediately; a truth table lists **input combinations and their corresponding outputs** for a digital device.

{{< pool-quiz >}}
