---
title: "Logic Levels"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 35
weight: 35
status: "fact-checked"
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

Physical digital circuits operate not on abstract symbols `1` and `0`, but on defined DC voltage bands—**HIGH** (more positive, such as $+5\text{ V}$ or $+3.3\text{ V}$) and **LOW** (closer to ground, such as $0\text{ V}$), as established for TTL in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}}). Assigning those voltage levels to binary states under a positive- or negative-logic convention, documenting [logic gates]({{< relref "/element-3/kt-34-logic-gates.md" >}}) with truth tables, and tracing multi-gate schematics step by step are essential bench skills demonstrated across official FCC **Figures 3E12, 3E13, and 3E14**.

## Positive Logic vs. Negative Logic Conventions

Any two distinct voltage levels (`HIGH` and `LOW`) can encode binary `1` and `0` in either of two conventions:

| Convention | **Logic `1`** Represented By | **Logic `0`** Represented By | Common Context |
| :--- | :---: | :---: | :--- |
| **Positive Logic** (Standard) | **High level** | Low level | Standard TTL/CMOS data buses, arithmetic logic, FCC gate diagrams |
| **Negative Logic** (Active-Low) | Low level | **High level** | Active-low chip-select (`CS̅`), reset (`RST̅`), and interrupt (`IRQ̅`) lines |

Notice how the assignment flips between the two conventions:
- **In a positive-logic circuit, a high level is used to represent a logic 1** {{< q "3-35E4" >}} (and a low level represents logic `0`).
- **In a negative-logic circuit, a high level is used to represent a logic 0** {{< q "3-35E1" >}} (and a low level represents logic `1`).

In both conventions, a **high level** is the reference state being defined, representing `1` in positive logic and `0` in negative logic.

## What Is a Truth Table?

To document or verify how a single logic gate—or a multi-gate combinational decoder—responds to every possible pattern of binary inputs, engineers construct a **truth table**. Formally, **a truth table is a list of input combinations and their corresponding outputs that characterizes a digital device's function** {{< q "3-35E6" >}}. For a device with $n$ binary inputs, a complete truth table contains exactly $2^n$ rows (4 rows for 2 inputs, 8 rows for 3 inputs, and so on).

{{< diagram src="diagrams/e3-kt35/positive-vs-negative-logic.svg" caption="Positive logic (HIGH = 1, LOW = 0) vs. negative logic (LOW = 1, HIGH = 0) voltage mapping alongside a sample 2-input truth table (3-35E1, 3-35E4, 3-35E6)." >}}

## Tracing Multi-Gate Schematics: Figures 3E12, 3E13, and 3E14

Three exam questions present combinational networks of standard positive-logic gates (`AND`, `OR`, `NAND`, `NOR`, `NOT`) with given input levels (`H` / `1` or `L` / `0`) and ask for the resulting logic levels at **test points A, B, and C**.

### Step-by-Step Bench Tracing Method
1. **Mark `1` (HIGH) or `0` (LOW)** directly on each input wire on the left side of the diagram.
2. **Work left-to-right**, gate by gate, labeling each gate's output (`1` or `0`) on its output wire before moving to downstream stages.
3. **Check every gate tip for an inversion bubble (`○`)**: a circle turns an `AND` into a `NAND`, an `OR` into a `NOR`, and a buffer into an inverter (`NOT`).
4. **Follow shared fan-out nodes:** Whenever a wire branches with a connection dot to feed multiple gates, every branch carries the same logic state.

Applying this method to the three official Element 3 schematics yields:

1. **Figure 3E12 (Positive Logic — Inputs: top `H`, bottom `L`):**
   - Upper inverter flips `H → L`; upper `AND` gate receives `(L, L)` → **`A = Low`**.
   - Lower inverter flips `L → H`; lower `AND` gate receives `(H, H)` → **`B = High`**.
   - Final `OR` gate receives `(A=L, B=H)` → **`C = High`** {{< q "3-35E2" >}}.
2. **Figure 3E13 (Positive Logic — Inputs: top `L`, bottom `H`):**
   - Left `NAND` gate receives `(L, H)` → **`A = High`** (a `NAND` is only low when *both* inputs are high).
   - Upper-right `NAND` gate receives `(L, A=H)` → **`B = High`**.
   - Lower-right `NAND` gate receives `(A=H, H)` → **`Low`** (both inputs high).
   - Final `NAND` gate receives `(B=H, Low)` → **`C = High`** {{< q "3-35E3" >}}.
3. **Figure 3E14 (Positive Logic — Inputs: `H`, `OPEN`, `L`, `H`):**
   - In standard positive-logic TTL, an unconnected (`OPEN`) input floats **High (`H`)**. Thus the top `XOR` gate receives `(H, H)` → **`A = Low`** (matching inputs give low).
   - The bottom inverter flips `H → L`; the lower `NAND` gate receives `(L, L)` → **`B = High`**.
   - The final `NAND` gate receives `(A=L, B=H)` → **`C = High`** {{< q "3-35E5" >}}.

{{< diagram src="figures/element3/fig-3e12.png" caption="Official FCC Figure 3E12: Positive-logic multi-gate schematic tracing inputs to outputs A=Low, B=High, C=High (3-35E2)." >}}

{{< diagram src="figures/element3/fig-3e13.png" caption="Official FCC Figure 3E13: Positive-logic multi-gate schematic tracing inputs to outputs A=High, B=High, C=High (3-35E3)." >}}

{{< diagram src="figures/element3/fig-3e14.png" caption="Official FCC Figure 3E14: Positive-logic multi-gate schematic tracing inputs to outputs A=Low, B=High, C=High (3-35E5)." >}}

## Quick Exam Checkpoints

- **Positive vs. Negative Logic:** Positive logic maps a **high level** to logic `1`; negative logic reverses the assignment so a **high level** represents logic `0` (and a low level represents logic `1`).
- **Truth Table Definition:** A truth table characterizes a **digital device** by listing every input combination and its corresponding output (distinct from analog [op-amp]({{< relref "/element-3/kt-30-op-amps.md" >}}) characteristics).
- **Figure 3E12–3E14 Outputs:** Figure 3E12 yields **A = Low, B = High, C = High**; Figure 3E13 yields **A = High, B = High, C = High**; Figure 3E14 yields **A = Low, B = High, C = High**.

{{< pool-quiz >}}
