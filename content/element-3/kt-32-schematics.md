---
title: "Schematics"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 32
weight: 32
status: "draft"
summary: "Schematic analysis and troubleshooting across coupling capacitors and official FCC Figures 3D7 through 3D11."
questions:
  - "3-32D1"
  - "3-32D2"
  - "3-32D3"
  - "3-32D4"
  - "3-32D5"
  - "3-32D6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement D, Key Topic 32 — 3-32D1 through 3-32D6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

Key Topic 32 is the practical schematic-reading capstone of Subelement D. Five of its six questions refer directly to official FCC circuit diagrams (**Figures 3D7 through 3D11**), testing real-world troubleshooting skills every licensed commercial technician needs on the job: solving an inverting summing op-amp, tracing current through a multi-branch lamp-and-diode matrix, diagnosing an open input coupling capacitor, auditing a linear series-pass power supply for wiring errors, and predicting oscilloscope waveforms out of RC waveshapers and diode rectifiers/clippers.

---

## 1. Open Input Signal Coupling Capacitor Failure

Before diving into the five schematics, master one of the single most useful bench diagnostic symptoms in analog electronics. Remember from Key Topic 20 that an **input coupling capacitor** sits in *series* with the incoming AC signal right ahead of an amplifier stage's base/gate biasing network, blocking external DC while passing the AC audio or RF signal into the transistor.

What happens if that input coupling capacitor **fails open** (an internal break or cracked solder pad)?
- **DC Bias Check:** Because a healthy coupling capacitor already blocks DC completely, opening it changes **nothing** about the transistor's DC bias voltages—collector, base, and emitter DC voltages all still measure completely **normal** on a multimeter!
- **AC Signal Check:** Because the open capacitor breaks the only path for the incoming AC signal to reach the transistor input, the amplifier receives zero input signal and produces zero amplified output.

Therefore, **if an amplifier input signal coupling capacitor fails open, no amplification will occur, with DC within the circuit measuring normal** {{< q "3-32D3" >}}. *(Contrast with a **shorted** coupling capacitor, which would leak DC from the previous stage and upset DC biasing!)*

---

## 2. Figure 3D7 — Inverting DC Summing Op-Amp

An **inverting summing amplifier** feeds two or more DC input voltages ($V_1, V_2, \dots$) through separate input resistors ($R_1, R_2, \dots$) into the shared **inverting (`-`) input** node (which sits at "virtual ground," $0\text{ V}$), with feedback resistor $R_f$ returning from the output to `-`. Because currents from each input add directly at the summing junction and flow through $R_f$, the output voltage is the **inverted weighted sum** of the inputs:

$$V_{\text{out}} = -R_f \left( \frac{V_1}{R_1} + \frac{V_2}{R_2} + \dots \right)$$

Notice two quick exam checks on **Figure 3D7**:
1. **Polarity:** Positive DC voltages applied to an *inverting* summing amplifier always yield a **negative** output voltage (immediately eliminating positive choices `+150 mV` and `+5.5 V`).
2. **Magnitude:** Computing the weighted sum across the resistors in **Figure 3D7** gives a combined output voltage of **$-5.5\text{ V}$** {{< q "3-32D1" >}}.

{{< diagram src="figures/element3/fig-3d7.png" caption="Official FCC Figure 3D7: Inverting DC summing op-amp yielding −5.5 V at the output (3-32D2)." >}}

---

## 3. Figure 3D8 — Tracing Current in a Lamp & Diode Network

**Figure 3D8** presents a classic circuit-tracing puzzle: a DC voltage source connected to a network of nine numbered indicator lamps (`1` through `9`) interconnected with steering diodes (and/or switches).

To solve any lamp-and-diode schematic reliably without guessing:
1. Start at the **positive (`+`) battery terminal** (using conventional current flow, which moves *in the direction of the diode triangle arrow*, from Anode to Cathode) and trace every continuous path back to the **negative (`-`) terminal**.
2. Any branch blocked by a **reverse-biased diode** (arrow pointing *against* conventional current) carries zero current, leaving lamps solely in that blocked branch dark.
3. Also watch for **dead-short bypass paths**: if a closed wire or forward-biased diode parallels a lamp directly, current bypasses the lamp and it stays dark.

Tracing all active conductive loops in **Figure 3D8** shows that **lamps 2, 3, 4, 7, and 8 will be lit** {{< q "3-32D2" >}} (while lamps 1, 5, 6, and 9 remain dark due to reverse-biased diode blocking or open/bypassed paths).

{{< diagram src="figures/element3/fig-3d8.png" caption="Official FCC Figure 3D8: DC lamp and diode current-tracing network used to determine which lamps illuminate (3-32D3)." >}}

---

## 4. Figure 3D9 — Auditing a Linear Regulated Power Supply

Real troubleshooting is not only about finding broken circuits—it is equally important not to "fix" a healthy design! **Figure 3D9** shows a complete linear series-pass DC regulated power supply containing rectifier diodes (`D1`, `D2`), a filter capacitor, a Zener voltage reference, a base bias resistor (`R1`), and an NPN series-pass transistor (`TR1`).

When auditing a linear regulated power supply schematic, check four fundamentals:
1. **Rectifier Polarity (`D1`, `D2`):** Cathodes point toward the positive filter rail (supplying positive unregulated DC to the collector of the NPN pass transistor).
2. **Zener Reference Orientation:** Reverse-biased (cathode tied to the base node of `TR1`, anode to ground) so it clamps the base to a steady $+V_Z$.
3. **Pass Transistor Polarity (`TR1`):** An **NPN** transistor wired as an emitter-follower (`Collector` to positive unregulated input, `Base` clamped by Zener, `Emitter` supplying regulated $+V_{\text{out}} = V_Z - 0.7\text{ V}$) is completely standard and self-stabilizing!
4. **Bias Resistor (`R1`):** Properly sized between the unregulated positive rail and the Zener/base node to supply safe Zener breakdown current plus small base drive current without destroying `TR1`.

Every single element in **Figure 3D9** passes all four checks cleanly: **there is no problem with the circuit** {{< q "3-32D4" >}}.

{{< diagram src="figures/element3/fig-3d9.png" caption="Official FCC Figure 3D9: Properly designed NPN series-pass regulated linear DC power supply (3-32D4)." >}}

---

## 5. Figure 3D10 — RC Waveshaping With a Square-Wave Input

When you feed a clean square wave into a passive resistor-capacitor (RC) network, the output waveform depends entirely on **which component you measure across** and how the RC time constant ($\tau = RC$) compares to the pulse width:

* **RC Differentiator (Series Capacitor, Shunt Resistor — Output taken across `R`):** Acts as a *high-pass* filter. Only the abrupt rising and falling vertical edges of the square wave pass through the capacitor; once the capacitor charges quickly, output across `R` decays exponentially back to zero—producing **sharp alternating positive and negative spikes** at every square-wave transition!
* **RC Integrator (Series Resistor, Shunt Capacitor — Output taken across `C`):** Acts as a *low-pass* filter. Because capacitor voltage cannot jump instantaneously, the output across `C` rounds off the sharp square corners into **exponentially rising and falling ramps** (sawtooth-like / shark-fin charging and discharging curves).

Applying these exact RC waveshaping rules to the specific circuit and four candidate oscilloscope traces (`1`, `2`, `3`, `4`) in **Figure 3D10** identifies **waveform `3`** as the correct output {{< q "3-32D5" >}}.

{{< diagram src="figures/element3/fig-3d10.png" caption="Official FCC Figure 3D10: RC waveshaping network with square-wave input producing Output 3 (3-32D5)." >}}

---

## 6. Figure 3D11 — Diode Waveform Shaping With a Pure AC Sine Input

When a pure AC sine wave enters a diode circuit, trace both half-cycles individually (remember: ideal diode conducts freely when Anode > Cathode, and acts as an open circuit when reverse-biased):
- **Series Diode (Half-Wave Rectifier):** Passes only the positive (or negative, if reversed) half-cycles and clips the opposite half completely flat at zero volts.
- **Full-Wave Bridge / Center-Tapped Rectifier:** Flips the negative half-cycles upward so every half-cycle appears as a positive pulse.
- **Shunt Clipper / Clamper:** Limits amplitude at a diode/battery threshold or shifts the entire AC wave upward/downward onto a DC offset.

Tracing the diode orientation in **Figure 3D11** with a pure AC sine-wave input produces oscilloscope display **waveform `2`** {{< q "3-32D6" >}}.

{{< diagram src="figures/element3/fig-3d11.png" caption="Official FCC Figure 3D11: Diode rectifier/clipper network with pure AC sine input producing Output 2 (3-32D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Open Coupling Cap (`3-32D3`):** Leaves **DC normal** while killing **AC amplification**. (Only a *shorted* coupling cap upsets DC bias!)
- **Figure 3D7 Sign (`3-32D1`):** Inverting summing op-amp flips sign to **$-5.5\text{ V}$** (not $+5.5\text{ V}$).
- **Figure 3D9 "No Problem" Trap (`3-32D4`):** Don't overthink a clean circuit—confirm `D1`/`D2`, `R1`, and NPN `TR1` are all valid, so **"There is no problem with the circuit."**

{{< pool-quiz >}}
