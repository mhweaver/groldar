---
title: "Capacitors"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 20
weight: 20
status: "draft"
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

## Overview & Commercial Radio Context

Look at any schematic of a marine VHF transceiver, HF linear amplifier, or aviation audio panel, and capacitors outnumber almost every other component on the board—yet they perform remarkably different jobs depending purely on *where* they are wired. A capacitor placed in **series** between stages couples AC signals while isolating DC bias; a capacitor wired in **shunt** to ground acts as an RF/audio bypass or signal ground; a tiny variable capacitor wired back from output to input **neutralizes** an RF amplifier against self-oscillation; and a capacitor wired in series with a potentiometer across an audio line shapes **tone** by bleeding off high frequencies. This Key Topic covers the physical geometry that sets capacitance, contrasts coupling vs. bypass functions, and walks through two official FCC schematic figures (**Figure 3C4** and **Figure 3C5**).

---

## Physical Factors That Determine Capacitance

Capacitance ($C$, measured in Farads) is strictly a **physical/geometrical property** of the capacitor's construction—it does *not* depend on the voltage applied across the plates or the amount of charge currently stored on them! (Applying more voltage stores proportionally more charge via $Q = C \cdot V$, leaving the ratio $C = Q / V$ unchanged.)

For a standard parallel-plate capacitor, capacitance is governed by exactly three physical construction parameters:

$$C = \varepsilon_0 \cdot k \cdot \frac{A}{d}$$

1. **Plate Surface Area ($A$):** Larger overlapping plate area increases capacitance directly ($C \propto A$).
2. **Distance Between the Plates ($d$):** Moving the plates closer together strengthens the electrostatic field and increases capacitance inversely ($C \propto 1/d$).
3. **Dielectric Constant ($k$, or $\varepsilon_r$) of the Material Between the Plates:** Replacing air ($k = 1$) with mica ($k \approx 6$) or ceramic multiplies capacitance directly ($C \propto k$).

On the exam, eliminating any choice that mentions "voltage on the plates" or "amount of charge on the plates" immediately identifies the physical factors: **the distance between the plates and the dielectric constant of the material between the plates determine the capacitance of a capacitor** {{< q "3-20C1" >}}.

---

## Coupling Capacitors vs. Bypass Capacitors

Because a capacitor's reactance is $X_C = \frac{1}{2\pi f C}$, it behaves as an open circuit ($X_C = \infty$) to steady DC ($f = 0\text{ Hz}$) and a low-impedance short to AC signals at the operating frequency.

* **Coupling Capacitor (Series Connection Between Stages):** Placed directly in the signal path between the output (collector, drain, or plate) of one amplifier stage and the input (base, gate, or grid) of the next stage. **The purpose of a coupling capacitor is to block direct current and pass alternating current** {{< q "3-20C6" >}}. Why is this essential? Stage 1's output might sit at $+9\text{ V DC}$ while Stage 2's input base needs $+1.4\text{ V DC}$ bias. A coupling capacitor lets the audio or RF AC signal ride seamlessly into Stage 2 without allowing Stage 1's $+9\text{ V DC}$ rail to slam Stage 2 into saturation!
* **Bypass Capacitor (Shunt Connection to Ground):** Placed from a DC bias node (such as an emitter resistor, screen grid, or $+V_{CC}$ power rail) straight to ground. It preserves the steady DC bias voltage while shunting AC/RF signals to ground—providing a solid **signal ground** (AC ground) without shorting out the DC supply.

{{< diagram src="diagrams/e3-kt20/capacitor-geometry-and-coupling.svg" caption="Parallel-plate factors determining capacitance C = ε₀·k·A/d (3-20C1) contrasted with series coupling (blocks DC, passes AC, 3-20C6) and shunt bypass (signal ground, 3-20C4)." >}}

---

## Analyzing Official Exam Schematics: Figure 3C4 and Figure 3C5

Four questions in Key Topic 20 test practical schematic reading across two classic radio circuits: an RF tuned amplifier (**Figure 3C4**) and an audio amplifier stage (**Figure 3C5**).

### 1. Figure 3C4 — Neutralizing Capacitor & RF Signal Ground
Every real RF amplifying device (whether a vacuum triode/tetrode or a high-frequency transistor) possesses unwanted internal **inter-electrode capacitance** between its output and input (plate-to-grid $C_{pg}$ or collector-to-base $C_{cb}$). At RF frequencies, that stray internal capacitance feeds energy backward from the high-level output tank circuit into the sensitive input. If that stray feedback arrives in phase (positive feedback), the amplifier turns into an unintended oscillator, bursting into violent **parasitic oscillations** that distort transmissions and radiate illegal spurious signals across the spectrum.

How do engineers stop this? By **neutralization**: installing a small adjustable **neutralizing capacitor** ($C_N$, represented by the **dashed line** in Figure 3C4) that samples a tiny portion of output RF energy that is **$180^\circ$ out of phase** (typically from the opposite end of a split/tapped tank coil or balanced bridge) and feeds it back to the input to exactly cancel the unwanted internal feedback. Therefore, **in Figure 3C4, installing a small variable capacitor in place of the dashed line would decrease parasitic oscillations** {{< q "3-20C2" >}}.

In that same RF amplifier schematic, look at the four numbered components (1 through 4):
- The DC supply feed (or bias return) connects to the "cold" RF side of the tuned circuit/stage, where you cannot tie directly to chassis ground without shorting the DC power supply.
- Instead, **component labeled `2` in Figure 3C4** is a bypass capacitor wired straight from that circuit node to chassis ground, so it is **used to provide a signal ground** {{< q "3-20C3" >}} (an RF ground path) while holding the DC supply voltage intact.

{{< diagram src="figures/element3/fig-3c4.png" caption="Official FCC Figure 3C4: Three-stage tuned RF amplifier. The **dashed line** bridging the base (node `1`) and the cold end of the collector tank coil marks where a small variable **neutralizing capacitor** is installed to decrease parasitic oscillations (3-20C2). Shunt capacitor **`2`** from the `Vcc` feed to chassis ground provides the RF **signal ground** (3-20C3)." >}}

### 2. Figure 3C5 — Audio Amplifier Bypass Capacitor & Tone Control
**Figure 3C5** shows a classic multi-capacitor audio amplifier stage with four numbered capacitors (`1`, `2`, `3`, `4`) plus a **$1\ \mu\text{F}$ capacitor wired in series with a variable potentiometer** shunting the audio signal line to ground:

1. **Identifying the Bypass Capacitor (Component `3`):** Look for the capacitor wired in **parallel across the emitter (or cathode) biasing resistor** to ground. Coupling capacitors sit in series along the horizontal signal path between input, active device, and output; by contrast, **capacitor `3` in Figure 3C5 is being used as a bypass capacitor** {{< q "3-20C4" >}}, providing a low-impedance AC return path around the bias resistor so audio gain is preserved while DC bias stability remains intact.
2. **Identifying the RC Tone Control ($1\ \mu\text{F}$ Capacitor + Potentiometer):** Now inspect the **$1\ \mu\text{F}$ capacitor connected in series with a potentiometer** across the audio output/signal line to ground. Remember $X_C = \frac{1}{2\pi f C}$: that $1\ \mu\text{F}$ capacitor presents much lower reactance to high-pitched (treble) audio frequencies than to low-pitched (bass) frequencies. Turning the potentiometer toward minimum resistance allows treble frequencies to bleed to ground through the $1\ \mu\text{F}$ capacitor (producing a warmer, bass-heavy sound); turning the potentiometer toward maximum resistance keeps the highs in the signal path (brighter treble). Therefore, **in Figure 3C5, the $1\ \mu\text{F}$ capacitor is connected to a potentiometer that is used to adjust tone** {{< q "3-20C5" >}}.

{{< diagram src="figures/element3/fig-3c5.png" caption="Official FCC Figure 3C5: Multi-stage audio amplifier. Capacitor **`3`** (`0.1 µF`) wired in parallel across the `100 Ω` emitter resistor of the second `2N3904` is a **bypass capacitor** (3-20C4). The **`1 µF` capacitor** connected from node `4` to the potentiometer wiper forms a variable high-frequency shunt used to **adjust tone** (3-20C5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Voltage Does NOT Change Capacitance (`3-20C1`):** Eliminate any answer mentioning "voltage on the plates" or "charge on the plates"—only physical geometry (**plate distance**, **plate area**) and **dielectric constant** set capacitance.
- **Coupling vs. Bypass (`3-20C6` vs. `3-4A4`):** A **coupling** capacitor sits in *series* to **block DC and pass AC** (`3-20C6`). A **bypass** capacitor sits in *shunt* to ground to shunt AC to ground while preserving DC (`3-20C4`).
- **Figure 3C4 vs. Figure 3C5 Memory Check:**
  - **Fig. 3C4:** Dashed variable cap = **decrease parasitic oscillations** (`3-20C2`); Component **`2`** = **signal ground** (`3-20C3`).
  - **Fig. 3C5:** Capacitor **`3`** = **bypass capacitor** (`3-20C4`); `1 µF` + potentiometer = **adjust tone** (`3-20C5`).

{{< pool-quiz >}}
