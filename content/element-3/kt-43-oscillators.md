---
title: "Oscillators"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 43
weight: 43
status: "fact-checked"
summary: "Positive feedback oscillation conditions, Colpitts, Hartley, and Pierce oscillators, VCOs, and Figure 3F15."
questions:
  - "3-43F1"
  - "3-43F2"
  - "3-43F3"
  - "3-43F4"
  - "3-43F5"
  - "3-43F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain RF oscillator & superheterodyne block-diagram theory)"
---

Every superheterodyne receiver relies on an internal precision RF source—the **Local Oscillator (LO)**—to beat against incoming signals in the mixer and translate them to a fixed Intermediate Frequency, just as transmitters rely on carrier oscillators and synthesizers (explored further in [Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}})) to generate assigned channels. Turning a DC power supply into a continuous, stable RF sine wave requires routing part of an amplifier's output back to its input in phase through a frequency-determining tank circuit or quartz crystal. This chapter covers the **positive feedback** condition for oscillation, the **Colpitts**, **Hartley**, and **Pierce** topologies, the **Voltage-Controlled Oscillator (VCO)** inside frequency synthesizers, and the Local Oscillator block in official FCC **Figure 3F15**.

## The Fundamental Condition for Oscillation: Positive Feedback

While linear amplifiers use *negative* feedback to stabilize gain and prevent unwanted oscillation, an **oscillator** deliberately uses **positive (regenerative) feedback**. Much like holding a live microphone in front of a loudspeaker, a tiny noise fluctuation gets amplified, returns to the input **in phase** with the original wave, and builds rapidly into a sustained signal.

Under the **Barkhausen criterion**, a circuit starts and sustains continuous oscillation when two conditions hold at the resonant frequency:
1. Total loop gain $\ge 1$ (unity or greater, so feedback overcomes tank losses).
2. Feedback arrives **in phase ($0^\circ$ or $360^\circ$)**—meaning **for a circuit to oscillate, it must have sufficient positive feedback** {{< q "3-43F5" >}}.

By contrast, a loop gain below 1 causes oscillations to decay, neutralization eliminates unwanted feedback, and negative feedback stabilizes amplifiers and suppresses oscillation.

## The Three Major Radio Oscillator Circuits & VFO Stability

Across marine, aviation, and general communications equipment, **the three major oscillator circuits found in radio equipment are Colpitts, Hartley, and Pierce** {{< q "3-43F3" >}}:

| Oscillator Family | Feedback Network Element | Signature Identification Feature | Primary Radio Role |
| :--- | :--- | :--- | :--- |
| **Colpitts** | **Split capacitive voltage divider** ($C_1, C_2$) across a single coil $L$ | Two series capacitors tapped to ground/emitter | **Variable Frequency Oscillators (VFOs)** — highly stable |
| **Hartley** | **Tapped inductor** ($L_1, L_2$) across a single capacitor $C$ | Single coil with center or intermediate tap | Tunable RF/audio LC oscillators (single-capacitor tuning) |
| **Pierce** | **Quartz crystal** bridging input and output plus two load capacitors | Crystal replaces the tank inductor ([Devices]({{< relref "/element-3/kt-28-devices.md" >}})) | Fixed crystal references, PLL standards, MCU clocks |

### Why Colpitts Dominates Variable Frequency Oscillators (VFOs)
When building an analog **VFO (Variable Frequency Oscillator)** that must remain on a narrow 2.4 kHz SSB voice channel without drifting as the chassis warms up:
- **The Colpitts oscillator circuit is commonly used in a VFO** {{< q "3-43F4" >}}.
- **The Colpitts circuit is preferred for VFOs because it is stable** {{< q "3-43F1" >}}. Large fixed swamping capacitors ($C_1, C_2$) across the transistor's internal junctions swamp out temperature-dependent junction capacitance shifts, and avoiding a mechanical tap on the coil eliminates stray tap inductance and vibration drift.

### The Oscillator Inside a Frequency Synthesizer: The VCO
In modern synthesized marine VHF and aviation transceivers, as detailed in [PLLs, VCOs, and Mixers]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}}), a mechanically tuned VFO is replaced by a PLL-controlled oscillator steered by a DC error voltage applied to a varactor diode. **The oscillator stage in a frequency synthesizer is called a VCO (Voltage-Controlled Oscillator)** {{< q "3-43F2" >}}.

{{< diagram src="diagrams/e3-kt43/three-oscillator-topologies.svg" caption="Positive feedback condition for oscillation alongside Colpitts, Hartley, and Pierce oscillator tank topologies (3-43F1–3-43F5)." >}}

## Reading Official Exam Block Diagram: Figure 3F15

**Figure 3F15** is a classic single-conversion **superheterodyne receiver block diagram** with four numbered blocks and test points (`1`, `2`, `3`, `4`), and it appears twice in Subelement F—here for the Local Oscillator and again in [Receiver Performance]({{< relref "/element-3/kt-50-receiver-performance.md" >}}) for signal-strength monitoring.

Tracing the superheterodyne architecture from antenna (left) to speaker (right):
1. **Mixer (`1`):** Receives the signal from the unlabeled front-end **RF Amplifier** triangle on the left and combines it with the Local Oscillator injection from below, passing the difference frequency to the two `I.F. AMP` stages.
2. **Local Oscillator (Block `2`):** Sits immediately below (and feeds directly into) the Mixer's second input port to supply the mixing injection frequency. Thus, **in Figure 3F15, block diagram symbol `2` is used to represent a local oscillator** {{< q "3-43F6" >}}.
3. **Detector (`3`):** Follows the two `I.F. AMP` stages and recovers the audio intelligence sent to the audio amplifier and loudspeaker.
4. **AGC / AVC Feedback Stage (`4`):** Loops a filtered DC control voltage proportional to carrier strength back from the detector output to the two **IF amplifier** stages—providing the test point where a DC voltmeter monitors signal strength in [Receiver Performance]({{< relref "/element-3/kt-50-receiver-performance.md" >}}).

{{< diagram src="figures/element3/fig-3f15.jpg" caption="Official FCC Figure 3F15: Superheterodyne receiver block diagram — block 2 identifies the Local Oscillator (3-43F6), and point 4 marks the AVC/AGC line used for DC voltmeter signal-strength monitoring (3-50F5)." >}}

## Quick Exam Checkpoints

- **Three Major Oscillator Families:** The standard radio oscillator topologies are **Colpitts, Hartley, and Pierce** (not "Taft").
- **Colpitts = VFO + Stability:** The **Colpitts** circuit is commonly used in a VFO because **it is stable**.
- **Synthesizer Oscillator:** The oscillator stage inside a frequency synthesizer is a **VCO (Voltage-Controlled Oscillator)**.
- **Positive vs. Negative Feedback:** Oscillators require **sufficient positive feedback** to sustain oscillation (negative feedback suppresses oscillation).
- **Figure 3F15 Block `2`:** Represents the **local oscillator** feeding the mixer (while point `4` is the AVC/AGC line).

{{< pool-quiz >}}
