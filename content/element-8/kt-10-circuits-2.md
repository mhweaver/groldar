---
title: "Circuits-2"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 10
weight: 10
status: "fact-checked"
summary: "Schematic and truth-table analysis of official FCC Figures 8A4 through 8A8: dual D flip-flop, photodiode, TTL NAND gate, LED dropping resistor, and 3-state flip-flop."
questions:
  - "8-10A1"
  - "8-10A2"
  - "8-10A3"
  - "8-10A4"
  - "8-10A5"
  - "8-10A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain digital flip-flops, TTL gate internals, photodiode circuits, and datasheet truth tables)"
---

Board-level radar troubleshooting relies on reading schematic diagrams and integrated-circuit truth tables across both analog sensor interfaces and digital logic stages. Building on the timing and microprocessor blocks in [Circuits-1]({{< relref "/element-8/kt-09-circuits-1.md" >}}), **Figures 8A4 through 8A8** test D-type flip-flop clocking, reverse-biased photodiode conduction, internal TTL NAND gate switching, LED current-limiting resistance, microprocessor register pointers, and 3-state inverting flip-flop truth tables.

## Figure 8A4 — Dual D-Type Flip-Flop Clocking

On the active clock edge of a positive-edge-triggered [D-type flip-flop]({{< relref "/element-3/kt-36-flip-flops.md" >}}) such as the 74LS74 (`U5`), output `Q` copies the logic level at its `D` input while $\bar{Q}$ takes the inverse.

In **Fig. 8A4**, both flip-flops inside `U5` start in the **reset** state ($Q = \text{low}$, $\bar{Q} = \text{high}$), with preset/clear pins `1` and `4` held high (inactive):
1. **Clock cycle `Clk A` arrives:** Flip-flop A latches the high level present at its `D` input onto output **Pin 5**, driving **Pin 5 high** and setting the input state for flip-flop B.
2. **Clock cycle `Clk B` arrives:** Flip-flop B clocks in its input state, driving output **Pin 9 high**.

Therefore, after one clock cycle of `Clk A` followed by one cycle of `Clk B` in **Fig. 8A4**, **the output states are Pin 5 high, Pin 9 high** {{< q "8-10A1" >}}.

{{< diagram src="figures/element8/fig-8a4.png" caption="Official FCC Figure 8A4: Dual D-type flip-flop U5 schematic tracing clock and data states at pins 5 and 9 (8-10A1)." >}}

## Figure 8A5 — Photodiode Illumination Response

In radar heading-flash optical sensors and optocouplers, **photodiodes** are intentionally wired in **reverse bias** (cathode toward $+V$, anode toward ground or a sense resistor); reverse polarity is standard for photoconductive sensing. Under reverse bias in darkness, the depletion zone blocks current; as incident photons generate electron-hole pairs across the depletion region, junction resistance drops and reverse photocurrent rises in direct proportion to light brightness.

Therefore, **when more light strikes the reverse-biased photodiode in Fig. 8A5, there is more diode current** {{< q "8-10A2" >}}.

{{< diagram src="figures/element8/fig-8a5.png" caption="Official FCC Figure 8A5: Reverse-biased photodiode circuit where increased light produces increased diode current (8-10A2)." >}}

## Figure 8A6 — Internal TTL NAND Gate Switching

**Figure 8A6** shows the internal transistor schematic of a standard 2-input 7400 **TTL** NAND gate operating from $+5\text{ V}$ (introduced in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}})):
- **`Q1`:** Multi-emitter input NPN transistor (inputs `A` and `B` on its two emitters, base pulled up to $+5\text{ V}$ through a base resistor).
- **`Q2`:** Phase-splitter NPN transistor driven by `Q1`'s collector.
- **`Q3` / `Q4`:** Totem-pole output pair (active pull-up and pull-down).

When **either input `A` or input `B` is held low** (`0 V`):
1. Pull-up current from $+5\text{ V}$ flows forward through `Q1`'s base-emitter junction into the low input pin, driving **`Q1` into saturation**.
2. With `Q1` saturated, `Q1`'s collector voltage drops near ground ($\approx 0.2\text{ V}$)—too low to forward-bias the series base-emitter junctions of `Q2` and `Q4`—so **`Q2` turns off**, allowing the upper totem-pole transistor to pull the NAND output high.

Therefore, **in Fig. 8A6, with either A or B low, Q1 is saturated and Q2 is off** {{< q "8-10A3" >}}.

{{< diagram src="figures/element8/fig-8a6.jpg" caption="Official FCC Figure 8A6: TTL multi-emitter NAND gate (Q1/Q2) showing input/output switching action (8-10A3)." >}}

## Figure 8A7 — LED Current-Limiting Series Resistor

In **Fig. 8A7**, a $5.0\text{ V}$ supply drives an LED (forward drop $V_{\text{LED}} = 1.9\text{ V}$) through a series protective resistor $R_S$ at a maximum forward current of $I_{f(\max)} = 40\text{ mA}$ ($0.040\text{ A}$). Applying Kirchhoff's Voltage Law and Ohm's Law gives:

$$R_S = \frac{V_{\text{supply}} - V_{\text{LED}}}{I_{f(\max)}} = \frac{5.0\text{ V} - 1.9\text{ V}}{0.040\text{ A}} = \frac{3.1\text{ V}}{0.040\text{ A}} = 77.5\ \Omega \approx \mathbf{77\text{ ohms}}$$ {{< q "8-10A4" >}}

{{< diagram src="figures/element8/fig-8a7.png" caption="Official FCC Figure 8A7: 5 V LED circuit with 1.9 V forward drop at 40 mA yielding series resistor RS = 77 Ω (8-10A4)." >}}

## Figure 8A2 Address Pointers and Figure 8A8 Truth Table

* **Microprocessor Address Pointers in Fig. 8A2:** Returning to the microprocessor diagram **Fig. 8A2** from [Circuits-1]({{< relref "/element-8/kt-09-circuits-1.md" >}}), while the ALU executes arithmetic and the Control Unit sequences instructions, **address pointers are contained in the general registers** {{< q "8-10A5" >}} (such as stack, index, and data pointer registers holding memory addresses).
* **Decoding the IC Truth Table in Fig. 8A8:** An integrated-circuit truth table identifies the device through three structural features:
  1. Inputs labeled `Dn` (Data) and `CP` (clock pulse low-to-high transition) indicate a **D-type Flip-Flop**.
  2. An output column labeled $\overline{Q_n}$ (mapping a high `Dn` input to a low output and a low `Dn` input to a high output) indicates an **Inverting** output.
  3. An active-low Output Enable column ($\overline{\text{OE}}$) that produces **`Z`** (high-impedance bus disconnect state alongside `H` and `L`) when held high indicates a **3-State** output stage.

  Together, these characteristics identify **the component in Fig. 8A8 as a D-type Flip-Flop, 3-State, Inverting** {{< q "8-10A6" >}} ("Q-type Flip-Flop" and "D to Q Convertor" are fabricated terms).

{{< diagram src="figures/element8/fig-8a8.png" caption="Official FCC Figure 8A8: Truth table for a 3-state inverting D-type flip-flop (8-10A6)." >}}

## Quick Exam Checkpoints

- **Fig. 8A4 Flip-Flop Outputs:** With `U5` starting in reset and pins `1` and `4` held high, one cycle of `Clk A` followed by one cycle of `Clk B` produces **Pin 5 high and Pin 9 high** {{< q "8-10A1" >}}.
- **Fig. 8A5 Photodiode Polarity:** Reverse bias is normal for a photoconductive photodiode; increased illumination yields **more diode current** {{< q "8-10A2" >}}.
- **Fig. 8A6 TTL NAND Switching:** When either input `A` or `B` is low, input transistor **`Q1` saturates** and phase-splitter **`Q2` turns off** {{< q "8-10A3" >}}.
- **Fig. 8A7 LED Resistor Math:** Subtract the $1.9\text{ V}$ LED drop before dividing by $0.040\text{ A}$: $(5.0 - 1.9) / 0.040 = 77.5\ \Omega \approx \mathbf{77\text{ ohms}}$ {{< q "8-10A4" >}}.
- **Fig. 8A2 General Registers:** **Address pointers are contained in the general registers** {{< q "8-10A5" >}}.
- **Fig. 8A8 Truth Table:** Inputs `Dn` and `CP`, inverted output $\overline{Q_n}$, and `Z` state (when $\overline{\text{OE}} = H$) identify a **D-type Flip-Flop, 3-State, Inverting** {{< q "8-10A6" >}}.

{{< pool-quiz >}}
