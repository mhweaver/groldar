---
title: "Circuits-2"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 10
weight: 10
status: "ai-reviewed"
summary: "Schematic and truth-table analysis of official FCC Figures 8A4 through 8A8: dual D flip-flop, photodiode, TTL NAND gate, LED dropping resistor, and 3-state flip-flop."
questions:
  - "8-10A1"
  - "8-10A2"
  - "8-10A3"
  - "8-10A4"
  - "8-10A5"
  - "8-10A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"

---

Board-level radar troubleshooting relies on reading schematic diagrams and integrated-circuit truth tables across both analog sensor interfaces and digital logic stages. Building on the timing and microprocessor blocks in [Circuits-1]({{< relref "/element-8/kt-09-circuits-1.md" >}}), **Figures 8A4 through 8A8** test D-type flip-flop clocking, reverse-biased photodiode conduction, internal TTL NAND gate switching, LED current-limiting resistance, microprocessor register pointers, and 3-state inverting flip-flop truth tables.

## Microprocessor & Logic-State Diagrams

### Figure 8A2 — General Registers and Address Pointers
Picking up directly from the microprocessor block diagram in [Circuits-1]({{< relref "/element-8/kt-09-circuits-1.md" >}}), while the ALU executes arithmetic and the Control Unit sequences instructions, **address pointers** reside inside the **general registers** {{< q "8-10A5" >}}—labeled `A0–A7` inside `GENERAL REGISTERS` on **Fig. 8A2** *(the official drawing contains a small `17x13` typo)*, serving as stack, index, and data pointers across the shared bus.

### Figure 8A4 — Dual D-Type Flip-Flop Clocking
On the active clock edge of a positive-edge-triggered [D-type flip-flop]({{< relref "/element-3/kt-36-flip-flops.md" >}}) such as the 74LS74 (`U5`), output `Q` copies the logic level at its `D` input while $\bar{Q}$ takes the inverse.

In **Fig. 8A4**, both flip-flops inside `U5` start in the **reset** state ($Q = \text{low}$, $\bar{Q} = \text{high}$), with preset/clear pins `1` and `4` held high (inactive). Because stage A's $\bar{Q}$ (Pin 6) feeds back directly to its own `D` input (Pin 2) in a divide-by-2 toggle hookup, reset places a **high** level on Pin 2:
1. **Clock cycle `Clk A` arrives:** Flip-flop A latches the high level present at `D` (Pin 2) onto output **Pin 5**, driving it high and setting the input state for flip-flop B.
2. **Clock cycle `Clk B` arrives:** Flip-flop B clocks in its input state, driving output **Pin 9** high.

After one clock cycle of `Clk A` followed by one cycle of `Clk B` in **Fig. 8A4**, both **Pin 5** and **Pin 9** are high {{< q "8-10A1" >}}.

{{< diagram src="figures/element8/fig-8a4.png" caption="Official FCC Figure 8A4: Dual D-type flip-flop U5 schematic tracing clock and data states at pins 5 and 9 (8-10A1)." >}}

### Figure 8A6 — Internal TTL NAND Gate Switching
**Figure 8A6** shows the internal transistor schematic of a standard 2-input 7400 **TTL** NAND gate operating from $+5\text{ V}$ (introduced in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}})):
- **`Q1`:** Multi-emitter input NPN transistor (inputs `A` and `B` on its two emitters, base pulled up to $+5\text{ V}$ through a base resistor).
- **`Q2`:** Phase-splitter NPN transistor driven by `Q1`'s collector.
- **`Q3` / `Q4`:** Totem-pole output pair (active pull-up and pull-down).

When **either input `A` or input `B` is held low** (`0 V`):
1. Pull-up current from $+5\text{ V}$ flows forward through `Q1`'s base-emitter junction into the low input pin, driving **`Q1` saturated**.
2. With `Q1` saturated, its collector voltage drops near ground ($\approx 0.2\text{ V}$)—too low to forward-bias the series base-emitter junctions of `Q2` and `Q4`—so **`Q2` is off**, allowing the upper totem-pole transistor to pull the NAND output high {{< q "8-10A3" >}}.

{{< diagram src="figures/element8/fig-8a6.jpg" caption="Official FCC Figure 8A6: TTL multi-emitter NAND gate (Q1/Q2) showing input/output switching action (8-10A3)." >}}

### Figure 8A8 — Decoding a 3-State Inverting Flip-Flop Truth Table
An integrated-circuit truth table identifies the device through three structural features:
1. Inputs labeled `Dn` (Data) and `CP` (clock pulse low-to-high transition) identify a **D-type flip-flop**.
2. An output column labeled $\overline{Q_n}$ (mapping a high `Dn` input to a low output and a low `Dn` input to a high output) marks an **inverting** output.
3. An active-low Output Enable column ($\overline{\text{OE}}$) that produces **`Z`** (high-impedance bus disconnect state alongside `H` and `L`) when held high marks a **3-state** output stage.

Together, these features identify the IC in **Fig. 8A8** as a **3-state, inverting D-type flip-flop** {{< q "8-10A6" >}}.

{{< diagram src="figures/element8/fig-8a8.png" caption="Official FCC Figure 8A8: Truth table for a 3-state inverting D-type flip-flop (8-10A6)." >}}

## Analog & Optoelectronic Interface Circuits

### Figure 8A5 — Photodiode Illumination Response
In radar heading-flash optical sensors and optocouplers, **photodiodes** are intentionally wired in **reverse bias** (cathode toward $+V$, anode toward ground or a sense resistor); reverse polarity is standard for photoconductive sensing. Under reverse bias in darkness, the depletion zone blocks current; as incident photons generate electron-hole pairs across the depletion region, junction resistance drops and reverse photocurrent rises in direct proportion to light brightness.

Accordingly, when more light strikes the reverse-biased photodiode in **Fig. 8A5**, **diode current increases** {{< q "8-10A2" >}}.

{{< diagram src="figures/element8/fig-8a5.png" caption="Official FCC Figure 8A5: Reverse-biased photodiode circuit where increased light produces increased diode current (8-10A2)." >}}

### Figure 8A7 — LED Current-Limiting Series Resistor
In **Fig. 8A7**, a $5.0\text{ V}$ supply drives an LED (forward drop $V_{\text{LED}} = 1.9\text{ V}$) through a series protective resistor $R_S$ at a maximum forward current of $I_{f(\max)} = 40\text{ mA}$ ($0.040\text{ A}$). Applying Kirchhoff's Voltage Law and Ohm's Law gives:

$$R_S = \frac{V_{\text{supply}} - V_{\text{LED}}}{I_{f(\max)}} = \frac{5.0\text{ V} - 1.9\text{ V}}{0.040\text{ A}} = \frac{3.1\text{ V}}{0.040\text{ A}} = 77.5\ \Omega \approx \mathbf{77\ \Omega}$$ {{< q "8-10A4" >}}

{{< diagram src="figures/element8/fig-8a7.png" caption="Official FCC Figure 8A7: 5 V LED circuit with 1.9 V forward drop at 40 mA yielding series resistor RS = 77 Ω (8-10A4)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Fig. 8A4 dual D flip-flop | Reset + 1 `Clk A` + 1 `Clk B` → Pin 5 high, Pin 9 high | {{< q "8-10A1" >}} |
| Fig. 8A5 photodiode | Reverse-biased; more light → more diode current | {{< q "8-10A2" >}} |
| Fig. 8A6 TTL NAND gate | Either A or B low → `Q1` saturated, `Q2` off | {{< q "8-10A3" >}} |
| Fig. 8A7 LED resistor | $(5.0 - 1.9) / 0.040 = 77.5\ \Omega \approx 77\ \Omega$ | {{< q "8-10A4" >}} |
| Fig. 8A2 address pointers | Held in the microprocessor's general registers | {{< q "8-10A5" >}} |
| Fig. 8A8 IC truth table | `Dn`/`CP`, $\overline{Q_n}$, and `Z` → 3-state inverting D flip-flop | {{< q "8-10A6" >}} |

{{< pool-quiz >}}
