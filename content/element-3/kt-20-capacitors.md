---
title: "Capacitors"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 20
weight: 20
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"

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

## Neutralization, Signal Ground, Bypass & Tone: Figures 3C4 and 3C5

Two schematic figures show these capacitor roles inside real radio stages: a tuned RF amplifier (**Figure 3C4**) and a multi-stage audio amplifier (**Figure 3C5**).

### 1. Figure 3C4 — Neutralizing Capacitor & RF Signal Ground
Every real RF amplifying device (whether a vacuum triode/tetrode or a high-frequency transistor) has unwanted internal **inter-electrode capacitance** between its output and input (plate-to-grid $C_{pg}$ or collector-to-base $C_{cb}$). At RF frequencies, that stray capacitance feeds energy backward from the high-level output tank circuit into the sensitive input. If that feedback arrives in phase, the amplifier turns into an unintended oscillator, generating **parasitic oscillations** that distort signals and radiate spurious energy.

Engineers prevent this with **neutralization**: installing a small adjustable **neutralizing capacitor** ($C_N$, represented by the **dashed line** in Figure 3C4) that samples a small portion of output RF energy **$180^\circ$ out of phase** (typically from the opposite end of a split or tapped tank coil) and feeds it back to the input to cancel the internal feedback. In **Figure 3C4**, adding a small variable capacitor across the dashed line decreases parasitic oscillations {{< q "3-20C2" >}}.

In that same RF amplifier schematic, the DC supply feed connects to the center tap (AC-cold point) of the tuned tank coil, where a direct wire to chassis ground would short the power supply. Component `2` in **Figure 3C4** is a shunt capacitor wired from that supply node to chassis ground, providing a **signal ground** {{< q "3-20C3" >}} (an RF return path) while keeping the DC supply voltage intact.

{{< diagram src="figures/element3/fig-3c4.png" caption="Official FCC Figure 3C4: Tuned RF amplifier. The dashed line marks a variable neutralizing capacitor that reduces parasitic oscillations (3-20C2); shunt capacitor 2 provides the RF signal ground (3-20C3)." >}}

### 2. Figure 3C5 — Audio Amplifier Bypass Capacitor & Tone Control
**Figure 3C5** shows a multi-stage audio amplifier with numbered points `1`–`4` (capacitors `1`–`3` and collector node `4`) and a **$1\ \mu\text{F}$ capacitor** wired from collector node `4` to a bias potentiometer between the `+12 V` rail and the second `2N3904` base:

1. **Bypass Capacitor (Component `3`):** Coupling capacitors sit in series along the signal path between stages. By contrast, capacitor `3` (`0.1 µF`) sits in **parallel across the emitter resistor** to ground, acting as a **bypass capacitor** {{< q "3-20C4" >}} that gives audio current a low-impedance return without disturbing DC bias.
2. **RC Tone Control ($1\ \mu\text{F}$ Capacitor + Potentiometer):** Because $X_C = \frac{1}{2\pi f C}$, the $1\ \mu\text{F}$ capacitor passes treble frequencies more easily than bass. Turning the potentiometer shifts how much inverted collector signal feeds back to the base—forming a variable high-frequency [RC network]({{< relref "/element-3/kt-15-rc-time-constants-2.md" >}}) used to **adjust tone** {{< q "3-20C5" >}}.

{{< diagram src="figures/element3/fig-3c5.png" caption="Official FCC Figure 3C5: Multi-stage audio amplifier. Capacitor 3 (0.1 µF) bypasses the emitter resistor (3-20C4), and the 1 µF capacitor with bias potentiometer adjusts tone (3-20C5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Factors setting capacitance | Plate area, **plate distance**, and **dielectric constant** | {{< q "3-20C1" >}} |
| Figure 3C4 dashed capacitor | Variable **neutralizing capacitor**; decreases parasitic oscillations | {{< q "3-20C2" >}} |
| Figure 3C4 component `2` | Shunt capacitor providing an RF **signal ground** | {{< q "3-20C3" >}} |
| Figure 3C5 component `3` | Emitter **bypass capacitor** (AC return, preserves DC bias) | {{< q "3-20C4" >}} |
| Figure 3C5 $1\ \mu\text{F}$ + pot | Frequency-dependent feedback path to **adjust tone** | {{< q "3-20C5" >}} |
| Coupling capacitor role | Series path that **blocks DC** and **passes AC** | {{< q "3-20C6" >}} |

{{< pool-quiz >}}
