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

Schematic analysis brings individual component rules and circuit theory together under realistic bench conditions. Five of the six questions in this topic refer directly to official FCC circuit diagrams (**Figures 3D7 through 3D11**), covering an inverting summing op-amp, a multi-branch lamp-and-diode matrix, an open input coupling capacitor, a linear series-pass power supply audit, and oscilloscope waveform shaping in RC and diode networks. These circuit-tracing skills—verifying DC operating points before chasing AC signal faults and confirming component polarity—form the foundation of systematic [troubleshooting]({{< relref "/element-3/kt-81-troubleshooting.md" >}}).

## 1. Open Input Signal Coupling Capacitor Failure

An **input coupling capacitor** sits in *series* with the incoming AC signal ahead of an amplifier stage's base or gate biasing network, blocking external DC (as discussed in [Capacitors]({{< relref "/element-3/kt-20-capacitors.md" >}})) while passing AC audio or RF into the active device.

If that input coupling capacitor **fails open** (due to an internal break or cracked solder joint):
- **DC Bias Check:** Because a healthy coupling capacitor already blocks DC completely, opening it changes nothing about the transistor's DC bias voltages—collector, base, and emitter DC voltages all measure **normal** on a multimeter.
- **AC Signal Check:** Because the open capacitor breaks the only path for the incoming AC signal to reach the transistor input, the amplifier receives no input signal and produces no amplified output.

Thus, if an amplifier input signal coupling capacitor fails open, **no amplification occurs, with DC within the circuit measuring normal** {{< q "3-32D3" >}}. *(By contrast, a shorted coupling capacitor leaks DC from the preceding stage and upsets the transistor's DC biasing.)*

## 2. Figure 3D7 — Inverting DC Summing Op-Amp

An **inverting summing amplifier** feeds two or more DC input voltages ($V_1, V_2, \dots$) through separate input resistors ($R_1, R_2, \dots$) into the shared **inverting (`-`) input** node (which sits at virtual ground, $0\text{ V}$), with feedback resistor $R_f$ returning from the output to `-`. Because currents from each input add directly at the summing junction and flow through $R_f$, the output voltage is the **inverted weighted sum** of the inputs:

$$V_{\text{out}} = -R_f \left( \frac{V_1}{R_1} + \frac{V_2}{R_2} + \dots \right)$$

Applying this relationship to **Figure 3D7** gives two immediate checks:
1. **Polarity:** Positive DC voltages applied to an *inverting* summing amplifier always yield a **negative** output voltage.
2. **Magnitude:** Computing the weighted sum across the resistors in **Figure 3D7** yields a combined output voltage of **$-5.5\text{ V}$** {{< q "3-32D1" >}}.

{{< diagram src="figures/element3/fig-3d7.png" caption="Official FCC Figure 3D7: Inverting DC summing op-amp yielding −5.5 V at the output (3-32D2)." >}}

## 3. Figure 3D8 — Tracing Current in a Lamp & Diode Network

**Figure 3D8** presents a DC voltage source connected to a network of nine numbered indicator lamps (`1` through `9`) interconnected with steering [diodes]({{< relref "/element-3/kt-24-diodes.md" >}}).

To trace a lamp-and-diode schematic systematically:
1. Start at the **positive (`+`) battery terminal** (using conventional current flow, which moves *in the direction of the diode triangle arrow*, from anode to cathode) and trace every continuous path back to the **negative (`-`) terminal**.
2. Any branch blocked by a **reverse-biased diode** (arrow pointing *against* conventional current) carries zero current, leaving lamps solely in that blocked branch dark.
3. Watch for **bypass paths**: if a direct wire or forward-biased diode parallels a lamp, current bypasses the lamp and it stays dark.

Tracing all active conductive loops in **Figure 3D8** shows that **lamps 2, 3, 4, 7, and 8 are lit** {{< q "3-32D2" >}}, while lamps 1, 5, 6, and 9 remain dark behind reverse-biased diodes or open/bypassed branches.

{{< diagram src="figures/element3/fig-3d8.png" caption="Official FCC Figure 3D8: DC lamp and diode current-tracing network used to determine which lamps illuminate (3-32D3)." >}}

## 4. Figure 3D9 — Auditing a Linear Regulated Power Supply

Effective troubleshooting includes confirming when a circuit is already wired properly rather than altering a healthy design. **Figure 3D9** shows a linear series-pass DC regulated power supply containing rectifier diodes (`D1`, `D2`), a filter capacitor, a Zener voltage reference, a base bias resistor (`R1`), and an NPN series-pass transistor (`TR1`).

Auditing a linear regulated power supply schematic checks four fundamentals:
1. **Rectifier Polarity (`D1`, `D2`):** Cathodes point toward the positive filter rail, supplying positive unregulated DC to the collector of the NPN pass transistor.
2. **Zener Reference Orientation:** Reverse-biased (cathode tied to the base node of `TR1`, anode to ground) so it clamps the base to a steady $+V_Z$.
3. **Pass Transistor Polarity (`TR1`):** An **NPN** transistor wired as an emitter-follower (`Collector` to positive unregulated input, `Base` clamped by the Zener, `Emitter` supplying regulated $+V_{\text{out}} = V_Z - 0.7\text{ V}$) is standard and self-stabilizing.
4. **Bias Resistor (`R1`):** Connected between the unregulated positive rail and the Zener/base node to supply safe Zener breakdown current plus base drive current for `TR1`.

Every component in **Figure 3D9** passes all four checks, meaning **there is no problem with the circuit** {{< q "3-32D4" >}}.

{{< diagram src="figures/element3/fig-3d9.png" caption="Official FCC Figure 3D9: Properly designed NPN series-pass regulated linear DC power supply (3-32D4)." >}}

## 5. Figure 3D10 — RC Waveshaping With a Square-Wave Input

When a clean square wave drives a passive resistor-capacitor (RC) network, the output waveform depends on **which component the output is measured across** and how the RC time constant ($\tau = RC$) compares to the pulse width:

* **RC Differentiator (Series Capacitor, Shunt Resistor — Output taken across `R`):** Acts as a *high-pass* filter. Only the abrupt rising and falling edges of the square wave pass through the capacitor; once the capacitor charges, output across `R` decays exponentially back toward zero, producing **sharp alternating positive and negative spikes** at every square-wave transition.
* **RC Integrator (Series Resistor, Shunt Capacitor — Output taken across `C`):** Acts as a *low-pass* filter. Because capacitor voltage cannot change instantaneously, the output across `C` rounds off the square corners into **exponentially rising and falling ramps** (charging and discharging curves).

Applying these RC waveshaping rules to **Figure 3D10** with a square-wave input identifies **waveform `3`** as the expected output {{< q "3-32D5" >}}.

{{< diagram src="figures/element3/fig-3d10.png" caption="Official FCC Figure 3D10: RC waveshaping network with square-wave input producing Output 3 (3-32D5)." >}}

## 6. Figure 3D11 — Diode Waveform Shaping With a Pure AC Sine Input

When a pure AC sine wave enters a diode circuit, trace both half-cycles individually (an ideal diode conducts when anode voltage exceeds cathode voltage and blocks when reverse-biased):
- **Series Diode (Half-Wave Rectifier):** Passes only the positive (or negative, if reversed) half-cycles and clips the opposite half flat at zero volts.
- **Full-Wave Bridge / Center-Tapped Rectifier:** Flips the negative half-cycles upward so every half-cycle appears as a positive pulse.
- **Shunt Clipper / Clamper:** Limits amplitude at a diode/bias threshold or shifts the AC wave onto a DC offset.

Tracing the diode orientation in **Figure 3D11** with a pure AC sine-wave input produces oscilloscope display **waveform `2`** {{< q "3-32D6" >}}.

{{< diagram src="figures/element3/fig-3d11.png" caption="Official FCC Figure 3D11: Diode rectifier/clipper network with pure AC sine input producing Output 2 (3-32D6)." >}}

## Quick Exam Checkpoints

- **Open Coupling Capacitor:** Blocks AC amplification while leaving **DC bias voltages normal** (whereas a *shorted* coupling capacitor upsets DC bias).
- **Figure 3D7 Output Sign:** Positive DC inputs to an inverting summing op-amp produce a negative output (**$-5.5\text{ V}$**).
- **Figure 3D8 Lamp Matrix:** Following forward-biased diode paths from `+` to `-` illuminates **lamps 2, 3, 4, 7, and 8**.
- **Figure 3D9 Power Supply Audit:** Rectifiers `D1`/`D2`, bias resistor `R1`, the Zener reference, and NPN pass transistor `TR1` are all configured properly, so **there is no problem with the circuit**.
- **Figures 3D10 & 3D11 Waveforms:** Square-wave RC shaping in Figure 3D10 yields output **3**; pure AC sine-wave diode shaping in Figure 3D11 yields output **2**.

{{< pool-quiz >}}
