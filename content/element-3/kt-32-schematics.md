---
title: "Schematics"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 32
weight: 32
status: "fact-checked"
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

Applying this relationship to **Figure 3D7** gives a straightforward calculation:
- All three input resistors are $R_1 = R_2 = R_3 = 10\text{ k}\Omega$ and the feedback resistor is $R_f = 100\text{ k}\Omega$, giving each channel an inverting gain of $-\frac{100\text{ k}\Omega}{10\text{ k}\Omega} = -10$.
- The three positive DC inputs are $V_1 = 100\text{ mV}$, $V_2 = 200\text{ mV}$, and $V_3 = 250\text{ mV}$ (totaling $550\text{ mV} = 0.55\text{ V}$).

$$V_{\text{out}} = -\frac{100\text{ k}\Omega}{10\text{ k}\Omega}\,(0.100\text{ V} + 0.200\text{ V} + 0.250\text{ V}) = -10 \times 0.550\text{ V} = \mathbf{-5.5\text{ V}}$$ {{< q "3-32D1" >}}

{{< diagram src="figures/element3/fig-3d7.png" caption="Official FCC Figure 3D7: Inverting DC summing op-amp yielding −5.5 V at the output (3-32D1)." >}}

## 3. Figure 3D8 — Tracing Current in a Lamp & Diode Network

**Figure 3D8** presents a DC voltage source connected to a network of nine numbered indicator lamps (`LP-1` through `LP-9`) interconnected with steering [diodes]({{< relref "/element-3/kt-24-diodes.md" >}}).

To trace a lamp-and-diode schematic systematically, start at the **positive (`+`) battery terminal** (using conventional current flow, which moves *in the direction of the diode triangle arrow*, from anode to cathode) and trace every continuous path back to the **negative (`−`) terminal**:
- **Left side from `+`:**
  - **`LP-4` (lit):** Current flows down through `LP-4` and through the forward-biased diode pointing down to the `−` rail.
  - **`LP-3` and `LP-2` (lit):** Current flows left through `LP-3`, down through `LP-2`, and right through the forward-biased lower-left diode pointing toward the `−` terminal.
  - **`LP-1` (dark):** The upper-left diode points *right* (against conventional current flowing outward from `LP-3`), blocking the only entry path from `+` into `LP-1`.
- **Right side from `+`:**
  - **`LP-7` and `LP-8` (lit):** Current flows right through `LP-7`, down through `LP-8`, and left through the forward-biased lower-right diode pointing toward the `−` terminal.
  - **`LP-6` (dark):** The vertical diode directly beneath `LP-6` points *upward*, blocking conventional current from reaching `−` through `LP-6`.
  - **`LP-9` (dark):** The upper-right diode points *left* (blocking current flowing outward from `+` through `LP-7` into `LP-9`), and the lower-right return diode points left toward `−`.

*(Note on `LP-5`: In the printed schematic, the horizontal diode between the `LP-5`/`LP-6` node and the bottom of `LP-8` actually points rightward toward the lower-right return rail, which would also provide a forward-biased path for `LP-5` in real hardware. In the 2009 FCC question pool, however, every option that lists `LP-5` also wrongly includes a blocked lamp such as `LP-1` or `LP-6`.)* Accordingly, the official pool answer identifies **lamps 2, 3, 4, 7, and 8 as lit** {{< q "3-32D2" >}}.

{{< diagram src="figures/element3/fig-3d8.png" caption="Official FCC Figure 3D8: DC lamp and diode current-tracing network used to determine which lamps illuminate (3-32D2)." >}}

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

* **RC Differentiator (Series Capacitor, Shunt Resistor — Output taken across `R`):** Acts as a *high-pass* filter. Only the abrupt rising and falling edges pass through the capacitor; once it charges, output across `R` decays back toward zero, producing **sharp alternating positive and negative spikes** (shown in distractor trace `4`).
* **RC Integrator (Series Resistor, Shunt Capacitor — Output taken across `C`):** Acts as a *low-pass* filter. Because capacitor voltage cannot change instantaneously, the output rises on a **concave-down exponential charging curve** toward the high level and falls on a **concave-up exponential discharging curve** back toward zero.

**Figure 3D10** explicitly shows a series resistor and shunt capacitor—an **RC integrator**—driven by a square wave:
- Trace `1` is a barely rounded square wave (very short $\tau$).
- Trace `2` bends the wrong way (concave-up on the rising edge instead of slowing as it approaches the peak).
- Trace `3` shows the true exponential integrator shape: rapid initial rise tapering off into a rounded peak, followed by a rapid initial drop tapering off toward zero.
- Trace `4` shows bipolar spikes from a differentiator.

Therefore, **Figure 3D10** produces **waveform `3`** {{< q "3-32D5" >}}.

{{< diagram src="figures/element3/fig-3d10.png" caption="Official FCC Figure 3D10: RC integrator network with square-wave input producing Output 3 (3-32D5)." >}}

## 6. Figure 3D11 — Diode Waveform Shaping With a Pure AC Sine Input

When a pure AC sine wave enters a diode circuit, trace both half-cycles individually (a silicon diode conducts when anode voltage exceeds cathode voltage by roughly $0.7\text{ V}$ and acts as an open circuit when reverse-biased):
- **Figure 3D11** uses a **series input resistor** feeding a **shunt diode pointing downward** (anode connected to the output terminal, cathode connected to the bottom return line):
  - **Positive half-cycle:** The diode is **forward-biased**, clamping the positive output flat at its small forward voltage drop (just above $0\text{ V}$, while the series resistor drops the remaining input voltage).
  - **Negative half-cycle:** The diode is **reverse-biased** (open circuit), so the full negative sine half-cycle passes unchanged to the output.
- Comparing the four traces: `1` is an unclipped sine wave, **`2` clips the positive peaks flat while passing the full negative half-cycles**, `3` shows a reversed diode clipping the negative half-cycles, and `4` shows back-to-back antiparallel diodes clipping both peaks.

Thus, **Figure 3D11** produces oscilloscope display **waveform `2`** {{< q "3-32D6" >}}.

{{< diagram src="figures/element3/fig-3d11.png" caption="Official FCC Figure 3D11: Shunt diode positive clipper with pure AC sine input producing Output 2 (3-32D6)." >}}

## Quick Exam Checkpoints

- **Open Coupling Capacitor:** Blocks AC amplification while leaving **DC bias voltages normal** (whereas a *shorted* coupling capacitor upsets DC bias).
- **Figure 3D7 Output Sign:** Positive DC inputs to an inverting summing op-amp produce a negative output (**$-5.5\text{ V}$**).
- **Figure 3D8 Lamp Matrix:** Following forward-biased diode paths from `+` to `-` illuminates **lamps 2, 3, 4, 7, and 8**.
- **Figure 3D9 Power Supply Audit:** Rectifiers `D1`/`D2`, bias resistor `R1`, the Zener reference, and NPN pass transistor `TR1` are all configured properly, so **there is no problem with the circuit**.
- **Figures 3D10 & 3D11 Waveforms:** Square-wave RC shaping in Figure 3D10 yields output **3**; pure AC sine-wave diode shaping in Figure 3D11 yields output **2**.

{{< pool-quiz >}}
