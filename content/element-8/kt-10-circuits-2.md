---
title: "Circuits-2"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 10
weight: 10
status: "draft"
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

## Overview & Shipboard Context

Key Topic 10 is a pure, hands-on schematic-and-datasheet workshop wrapping up Subelement A: every single one of its six questions points directly to an official FCC Element 8 figure (**Fig. 8A2** plus **Figs. 8A4 through 8A8**)! Walking calmly through D-type flip-flop clocking, photodiode reverse-current response, internal TTL NAND gate transistor switching, LED current-limiting Ohm's Law, microprocessor register pointers, and 3-state inverting flip-flop truth tables builds real-world board-level radar troubleshooting skill.

---

## 1. Figure 8A4 — Dual D-Type Flip-Flop Clocking (`8-10A1`)

Remember how a standard positive-edge-triggered **D-type flip-flop** works (like the classic 74LS74 dual D flip-flop `U5`): on the active edge of its clock (`CLK`), output `Q` simply copies whatever logic level sits at its `D` input (and $\bar{Q}$ takes the inverse)!

In **Fig. 8A4**, both flip-flops inside `U5` start in the **RESET** state ($Q = \text{LOW}$, $\bar{Q} = \text{HIGH}$), with preset/clear pins `1` and `4` held HIGH (inactive).
1. **Clock Cycle `Clk A` arrives:** Flip-flop A latches the HIGH state waiting at its `D` input onto its output **Pin 5**, driving **Pin 5 HIGH** (and cascading the corresponding logic level into flip-flop B's `D` input!).
2. **Clock Cycle `Clk B` arrives:** Flip-flop B clocks in its input state cleanly, driving its output **Pin 9 HIGH**!

Therefore, **after one clock cycle of `Clk A` followed by one cycle of `Clk B` in Fig. 8A4, the output states are Pin 5 high, Pin 9 high** {{< q "8-10A1" >}}.

{{< diagram src="figures/element8/fig-8a4.png" caption="Official FCC Figure 8A4: Dual D-type flip-flop U5 schematic tracing clock and data states at pins 5 and 9 (8-10A1)." >}}

---

## 2. Figure 8A5 — Photodiode Illumination Response (`8-10A2`)

In radar heading-flash optical sensors and optocouplers, **photodiodes** are intentionally wired in **reverse bias** (cathode toward $+V$, anode toward ground/sense resistor)—so do *not* fall for distractor D claiming "wrong polarity"! Under reverse bias in the dark, the depletion zone blocks current cleanly; as photons strike the junction (recall the photoconductive effect!), electron-hole pairs sweep across the reverse-biased depletion region, lowering junction resistance and increasing reverse photocurrent in direct proportion to light brightness!

Therefore, **increasing light intensity on the reverse-biased photodiode in Fig. 8A5 increases diode current** {{< q "8-10A2" >}}.

{{< diagram src="figures/element8/fig-8a5.png" caption="Official FCC Figure 8A5: Reverse-biased photodiode circuit where increased light produces increased diode current (8-10A2)." >}}

---

## 3. Figure 8A6 — Inside a Classic TTL NAND Gate (`8-10A3`)

**Figure 8A6** shows the classic internal transistor-level schematic of a standard 2-input **7400 TTL NAND gate**:
- **`Q1`:** Multi-emitter input NPN transistor (inputs `A` and `B` on its two emitters, base pulled up to $+5\text{ V}$ through a base resistor).
- **`Q2`:** Phase-splitter NPN transistor driven by `Q1`'s collector.
- **`Q3` / `Q4`:** Totem-pole output pair (active pull-up and pull-down).

Trace what happens when **either input `A` OR input `B` is pulled LOW** (`0 V`):
1. Pull-up current from $+5\text{ V}$ flows straight forward through `Q1`'s base-emitter junction out into the LOW input pin, driving **`Q1` hard into saturation**!
2. With `Q1` saturated, `Q1`'s collector voltage plunges down near ground (~0.2 V)—far too low to turn on the series base-emitter junctions of `Q2` and `Q4`—so **`Q2` turns completely OFF**! (Which lets the upper totem-pole transistor pull the NAND output HIGH—matching the NAND truth table: *any input LOW $\implies$ output HIGH*!)

Therefore, **in Fig. 8A6, with either A or B low, Q1 is saturated and Q2 is off** {{< q "8-10A3" >}}.

{{< diagram src="figures/element8/fig-8a6.jpg" caption="Official FCC Figure 8A6: TTL multi-emitter NAND gate (Q1/Q2) showing input/output switching action (8-10A3, 8-10A4)." >}}

---

## 4. Figure 8A7 — LED Current-Limiting Series Resistor Math (`8-10A4`)

In **Fig. 8A7**, a $5.0\text{ V}$ supply drives an LED (forward drop $V_{\text{LED}} = 1.9\text{ V}$) through a series protective resistor $R_S$ at a maximum forward current of $I_{f(\max)} = 40\text{ mA}$ ($0.040\text{ A}$). Apply Kirchhoff's Voltage Law and Ohm's Law directly:

$$R_S = \frac{V_{\text{supply}} - V_{\text{LED}}}{I_{f(\max)}} = \frac{5.0\text{ V} - 1.9\text{ V}}{0.040\text{ A}} = \frac{3.1\text{ V}}{0.040\text{ A}} = 77.5\ \Omega \approx \mathbf{77\text{ ohms}}$$ {{< q "8-10A4" >}}

{{< diagram src="figures/element8/fig-8a7.png" caption="Official FCC Figure 8A7: 5 V LED circuit with 1.9 V forward drop at 40 mA yielding series resistor RS = 77 Ω (8-10A5)." >}}

---

## 5. Figure 8A2 (Continued) & Figure 8A8 Truth Table (`8-10A5` & `8-10A6`)

* **Microprocessor Address Pointers in Fig. 8A2 (`8-10A5`):** Returning to the microprocessor diagram **Fig. 8A2** from Key Topic 9, while the ALU executes arithmetic and the Control Unit sequences instructions, **address pointers are contained in the general registers** {{< q "8-10A5" >}} (such as stack pointer, index registers, and program/data pointer registers holding memory addresses!).
* **Decoding the IC Truth Table in Fig. 8A8 (`8-10A6`):** Every digital datasheet truth table gives away the exact IC type through three unmistakable clues:
  1. Inputs labeled `D` (Data) and `CLK` (rising/falling clock edge `↑`) $\implies$ **D-type Flip-Flop**!
  2. Output column labeled $\bar{Q}$ (showing `H` input $\rightarrow$ `L` output, and `L` input $\rightarrow$ `H` output) $\implies$ **Inverting**!
  3. An Output Enable (`OE` / `OC`) row displaying **`Z`** (High-Impedance floating bus disconnect state alongside `H` and `L`) $\implies$ **3-State**!
  - Putting all three datasheet clues together: **the integrated circuit represented by the Truth Table in Fig. 8A8 is a D-type Flip-Flop, 3-State, Inverting** {{< q "8-10A6" >}} *(note: "Q-type Flip-Flop" and "D to Q Convertor" don't even exist in digital electronics!)*.

{{< diagram src="figures/element8/fig-8a8.png" caption="Official FCC Figure 8A8: Truth table for a 3-state inverting D-type flip-flop (8-10A6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Photodiode Reverse Polarity Is NORMAL (`8-10A2`):** Never choose *"wrong polarity"* for a reverse-biased photodiode—more light cleanly increases reverse photocurrent (**More diode current**)!
- **LED Math (`8-10A4`):** Always subtract the LED forward voltage *before* dividing by current: $(5.0 - 1.9) / 0.040 = \mathbf{77\text{ ohms}}$ (dividing $5.0/0.040 = 125\ \Omega$ is wrong!).
- **Fig. 8A8 Instant Elimination (`8-10A6`):** There is no such thing as a "Q-type flip-flop"—spotting `D`, `Z` (3-state), and inverted outputs instantly locks in **D-type Flip-Flop, 3-State, Inverting**!

{{< pool-quiz >}}
