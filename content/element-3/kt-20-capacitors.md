---
title: "Capacitors"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 20
weight: 20
status: "fact-checked"
summary: "Physical factors controlling capacitance, coupling vs. bypass capacitor roles, and schematic analysis of official FCC Figures 3C4 and 3C5."
questions:
  - "3-20C1"
  - "3-20C2"
  - "3-20C3"
  - "3-20C4"
  - "3-20C5"
  - "3-20C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 20 — 3-20C1 through 3-20C6)"
  - "Original engineering synthesis (public-domain capacitor geometry, RF neutralization, and audio circuit analysis)"
---

In commercial transceivers, linear amplifiers, and aviation audio panels, capacitors perform distinctly different jobs depending on where they are wired in the circuit. Placed in **series** between stages, a capacitor couples AC signals while blocking DC bias; wired in **shunt** to chassis ground, it establishes a low-impedance signal ground; connected from output back to input, a small variable capacitor **neutralizes** an RF stage against self-oscillation; and wired in series with a potentiometer across an audio line, it shapes **tone** by bleeding off treble frequencies.

## Physical Factors That Determine Capacitance

As introduced in [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}), a capacitor stores energy in the electrostatic field between two conductive plates separated by an insulating dielectric. Capacitance ($C$, measured in Farads) is strictly a **physical and geometrical property** of that construction—it does *not* depend on the voltage applied across the plates or the amount of charge stored on them (applying higher voltage stores proportionally more charge via $Q = C \cdot V$, leaving $C = Q / V$ unchanged).

For a parallel-plate capacitor, capacitance is governed by three physical construction parameters:

$$C = \varepsilon_0 \cdot k \cdot \frac{A}{d}$$

1. **Plate Surface Area ($A$):** Larger overlapping plate area increases capacitance directly ($C \propto A$).
2. **Distance Between the Plates ($d$):** Moving the plates closer together strengthens the electrostatic field and increases capacitance inversely ($C \propto 1/d$).
3. **Dielectric Constant ($k$, or $\varepsilon_r$) of the Material Between the Plates:** Replacing air ($k = 1$) with mica ($k \approx 6$) or ceramic multiplies capacitance directly ($C \propto k$).

Because capacitance is fixed by geometry and insulation rather than circuit operating voltage or charge, the distance between the plates and the dielectric constant of the material separating them—along with plate area—determine a capacitor's value {{< q "3-20C1" >}}.

## Coupling Capacitors vs. Bypass Capacitors

Because capacitive reactance is $X_C = \frac{1}{2\pi f C}$, a capacitor behaves as an open circuit ($X_C = \infty$) to steady DC ($f = 0\text{ Hz}$) and a low-impedance path to AC signals at the operating frequency.

* **Coupling Capacitor (Series Connection Between Stages):** Placed directly in the signal path between the output (collector, drain, or plate) of one amplifier stage and the input (base, gate, or grid) of the next. A **coupling capacitor** blocks direct current while passing alternating current {{< q "3-20C6" >}}. Stage 1's output may sit at $+9\text{ V DC}$ while Stage 2's base requires $+1.4\text{ V DC}$ bias; series coupling lets the audio or RF signal pass into Stage 2 without allowing Stage 1's $+9\text{ V}$ rail to drive Stage 2 into saturation.
* **Bypass Capacitor (Shunt Connection to Ground):** Placed from a DC bias node (such as an emitter resistor, screen grid, or $+V_{CC}$ power rail) directly to ground. As introduced in [Resistance, Capacitance & Inductance]({{< relref "/element-3/kt-04-resistance-capacitance-inductance.md" >}}), a bypass capacitor preserves the steady DC bias voltage while shunting AC or RF energy to ground, providing a solid **signal ground** without shorting out the DC supply.

{{< diagram src="diagrams/e3-kt20/capacitor-geometry-and-coupling.svg" caption="Parallel-plate factors determining capacitance C = ε₀·k·A/d (3-20C1) contrasted with series coupling (blocks DC, passes AC, 3-20C6) and shunt bypass (signal ground, 3-20C4)." >}}

## Analyzing Official Exam Schematics: Figure 3C4 and Figure 3C5

Two official FCC schematic figures illustrate these capacitor roles in practical radio circuits: an RF tuned amplifier (**Figure 3C4**) and an audio amplifier stage (**Figure 3C5**).

### 1. Figure 3C4 — Neutralizing Capacitor & RF Signal Ground
Every real RF amplifying device (whether a vacuum triode/tetrode or a high-frequency transistor) has unwanted internal **inter-electrode capacitance** between its output and input (plate-to-grid $C_{pg}$ or collector-to-base $C_{cb}$). At RF frequencies, that stray capacitance feeds energy backward from the high-level output tank circuit into the sensitive input. If that feedback arrives in phase, the amplifier turns into an unintended oscillator, generating **parasitic oscillations** that distort signals and radiate spurious energy.

Engineers prevent this with **neutralization**: installing a small adjustable **neutralizing capacitor** ($C_N$, represented by the **dashed line** in Figure 3C4) that samples a small portion of output RF energy **$180^\circ$ out of phase** (typically from the opposite end of a split or tapped tank coil) and feeds it back to the input to cancel the internal feedback. In **Figure 3C4**, adding a small variable capacitor in place of the dashed line decreases parasitic oscillations {{< q "3-20C2" >}}.

In that same RF amplifier schematic, the DC supply feed connects to the cold RF side of the tuned tank coil, where a direct wire to chassis ground would short the power supply. Component `2` in **Figure 3C4** is a shunt capacitor wired from that supply node to chassis ground, providing a **signal ground** {{< q "3-20C3" >}} (an RF return path) while keeping the DC supply voltage intact.

{{< diagram src="figures/element3/fig-3c4.png" caption="Official FCC Figure 3C4: Three-stage tuned RF amplifier. The **dashed line** bridging the base (node `1`) and the opposite (180° out-of-phase) end of the center-tapped collector tank coil marks where a small variable **neutralizing capacitor** is installed to decrease parasitic oscillations (3-20C2). Shunt capacitor **`2`** from the `Vcc` center-tap feed to chassis ground provides the RF **signal ground** (3-20C3)." >}}

### 2. Figure 3C5 — Audio Amplifier Bypass Capacitor & Tone Control
**Figure 3C5** shows a multi-stage audio amplifier with four numbered reference points (`1` at the input terminal below the `47 µF` coupling capacitor, `2` at the interstage potentiometer wiper feeding a `47 µF` coupling capacitor, `3` at the `0.1 µF` emitter bypass capacitor, and `4` at the second stage's collector node) plus a **$1\ \mu\text{F}$ capacitor** connected between collector node `4` and the wiper of the bias potentiometer wired between the `+12 V` supply rail and the second `2N3904` base:

1. **Identifying the Bypass Capacitor (Component `3`):** Coupling capacitors sit in series along the horizontal signal path between input, transistor stages, and output. By contrast, **capacitor `3` in Figure 3C5** sits in **parallel across the emitter biasing resistor** to ground, functioning as a **bypass capacitor** {{< q "3-20C4" >}} that provides a low-impedance AC return around the bias resistor so audio gain stays high while DC bias stability is preserved.
2. **Identifying the RC Tone Control ($1\ \mu\text{F}$ Capacitor + Potentiometer):** Because $X_C = \frac{1}{2\pi f C}$, the $1\ \mu\text{F}$ capacitor presents much lower reactance to high-pitched (treble) audio frequencies than to low-pitched (bass) frequencies. Moving the potentiometer wiper toward the base feeds inverted collector signal back as **negative feedback**, attenuating treble frequencies for a warmer sound; moving it toward the `+12 V` rail shifts the capacitive path away from the base, altering the high-frequency response of this [RC network]({{< relref "/element-3/kt-15-rc-time-constants-2.md" >}}). In **Figure 3C5**, the $1\ \mu\text{F}$ capacitor is connected to a potentiometer used to adjust tone {{< q "3-20C5" >}}.

{{< diagram src="figures/element3/fig-3c5.png" caption="Official FCC Figure 3C5: Multi-stage audio amplifier. Capacitor **`3`** (`0.1 µF`) wired in parallel across the `100 Ω` emitter resistor of the second `2N3904` is a **bypass capacitor** (3-20C4). The **`1 µF` capacitor** connected from collector node `4` to the bias potentiometer wiper forms a frequency-dependent feedback and tone-control path used to **adjust tone** (3-20C5)." >}}

## Quick Exam Checkpoints

- **Physical construction sets capacitance:** Applied voltage and stored charge do not alter $C$; plate area, **plate distance**, and **dielectric constant** determine capacitance {{< q "3-20C1" >}}.
- **Coupling vs. bypass:** A **coupling** capacitor sits in *series* to block DC and pass AC {{< q "3-20C6" >}}; a **bypass** capacitor sits in *shunt* to ground to establish an AC signal ground while preserving DC {{< q "3-20C3" >}} {{< q "3-20C4" >}}.
- **Figure 3C4 vs. Figure 3C5:** In Figure 3C4, the dashed variable capacitor decreases parasitic oscillations {{< q "3-20C2" >}} and component `2` provides a signal ground {{< q "3-20C3" >}}. In Figure 3C5, capacitor `3` is a bypass capacitor {{< q "3-20C4" >}} and the $1\ \mu\text{F}$ capacitor plus potentiometer adjusts tone {{< q "3-20C5" >}}.

{{< pool-quiz >}}
