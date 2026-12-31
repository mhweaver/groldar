---
title: "Oscillators"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 43
weight: 43
status: "draft"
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

## Overview & Commercial Radio Context

Every superheterodyne receiver needs an internal precision RF signal source—the **Local Oscillator (LO)**—to beat against incoming signals in the mixer and convert them to a fixed Intermediate Frequency. Every transmitter needs a carrier oscillator or frequency synthesizer to generate its assigned channel. How do you turn a plain DC power supply into a continuous, rock-steady RF sine wave? By taking an amplifier, routing a portion of its output energy back to its input **in phase**, and wrapping a frequency-determining tank or quartz crystal around the loop. This Key Topic covers the Barkhausen condition for oscillation (**positive feedback**), the three classic radio oscillator families (**Colpitts, Hartley, and Pierce**), why **Colpitts** dominates variable-frequency oscillators (VFOs), the **VCO** in frequency synthesizers, and identifying the Local Oscillator block in official FCC **Figure 3F15**.

---

## The Fundamental Condition for Oscillation: Positive Feedback

While linear amplifiers use *negative* feedback to stabilize gain and prevent squealing, an **oscillator** deliberately uses **positive (regenerative) feedback**! Think of holding a live PA microphone right in front of a loudspeaker: a tiny background sound gets amplified, comes out the speaker, re-enters the microphone **in phase** with the original wave, and builds rapidly into a sustained howl.

In electronics (known formally as the **Barkhausen criterion**), a circuit will start and sustain continuous oscillation when two conditions hold at the resonant frequency:
1. Total loop gain $\ge 1$ (unity or greater, so feedback overcomes tank losses).
2. Feedback arrives **in phase ($0^\circ$ or $360^\circ$)**—meaning **for a circuit to oscillate, it must have sufficient positive feedback** {{< q "3-43F5" >}}.

*(Note why the distractors are exact opposites: a gain of less than 1 dies out; neutralization eliminates unwanted feedback; negative feedback stabilizes an amplifier and suppresses oscillation!)*

---

## The Three Major Radio Oscillator Circuits & VFO Stability

Across a century of marine, aviation, and amateur radio equipment, **the three major oscillator circuits found in radio equipment are Colpitts, Hartley, and Pierce** {{< q "3-43F3" >}} *(note: "Taft" is a fabricated exam distractor—never pick any choice containing Taft!)*:

| Oscillator Family | Feedback Network Element | Signature Identification Feature | Primary Radio Role |
| :--- | :--- | :--- | :--- |
| **Colpitts** | **Split capacitive voltage divider** ($C_1, C_2$) across a single coil $L$ | Two series capacitors tapped to ground/emitter | **Variable Frequency Oscillators (VFOs)** — **highly stable** (`3-43F1`, `3-43F4`) |
| **Hartley** | **Tapped inductor** ($L_1, L_2$) across a single capacitor $C$ | Single coil with center/intermediate tap | Tunable RF/audio LC oscillators (easy single-capacitor tuning) |
| **Pierce** | **Quartz crystal** bridging input and output + two load caps | Crystal replaces the tank inductor (`3-28C6`) | Fixed crystal references, PLL standards, MCU clocks |

### Why Colpitts Dominates Variable Frequency Oscillators (VFOs)
When building an analog **VFO (Variable Frequency Oscillator)** that must stay put on a narrow 2.4 kHz SSB voice channel without drifting as the chassis warms up:
- **The Colpitts oscillator circuit is commonly used in a VFO** {{< q "3-43F4" >}}.
- **Why is the Colpitts circuit preferred for VFOs? Because it is stable** {{< q "3-43F1" >}}. Using large fixed swamping capacitors ($C_1, C_2$) across the transistor's internal input/output junctions swamps out temperature-dependent junction capacitance shifts, and avoiding a mechanical tap on the coil eliminates stray tap inductance and mechanical vibration drift!

### The Oscillator Inside a Frequency Synthesizer: The VCO
In modern synthesized marine VHF and aviation transceivers (recall Key Topic 31), a mechanically tuned VFO is replaced by a PLL-controlled oscillator steered by a DC error voltage applied to a varactor diode. **The oscillator stage in a frequency synthesizer is called a VCO (Voltage-Controlled Oscillator)** {{< q "3-43F2" >}}.

{{< diagram src="diagrams/e3-kt43/three-oscillator-topologies.svg" caption="Positive feedback condition for oscillation alongside Colpitts, Hartley, and Pierce oscillator tank topologies (3-43F1–3-43F5)." >}}

---

## Reading Official Exam Block Diagram: Figure 3F15

**Figure 3F15** is a classic single-conversion **superheterodyne receiver block diagram** with four numbered blocks/test points (`1`, `2`, `3`, `4`)—and it gets tested twice in Subelement F (here in `3-43F6` and again in Key Topic 50 `3-50F5`!).

Trace the standard superheterodyne architecture from antenna (left) to speaker (right):
1. **RF Amplifier (`1` or front block)** receives the antenna signal and feeds the **Mixer**.
2. **Local Oscillator (Block `2`):** Sits immediately underneath (or feeding directly into) the Mixer's second input port to provide the mixing injection frequency! Thus, **in Figure 3F15, block diagram symbol `2` is used to represent a local oscillator** {{< q "3-43F6" >}}.
3. **IF Amplifier & Detector (`3`):** Filters and amplifies the difference frequency, then recovers the audio intelligence.
4. **AGC / AVC Feedback Line (Point `4`):** Loops a filtered DC control voltage proportional to carrier strength back from the detector to the RF/IF amplifiers—which is exactly where you will clip a DC voltmeter to monitor signal strength in `3-50F5`!

{{< diagram src="figures/element3/fig-3f15.jpg" caption="Official FCC Figure 3F15: Superheterodyne receiver block diagram — block 2 identifies the Local Oscillator (3-43F6), and point 4 marks the AVC/AGC line used for DC voltmeter signal-strength monitoring (3-50F5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Beware "Taft" (`3-43F3`):** Eliminate every choice containing "Taft" immediately; the three real major radio oscillators are **Colpitts, Hartley, and Pierce**.
- **Colpitts = VFO + Stability (`3-43F1`, `3-43F4`):** Both questions point to **Colpitts** and its key virtue: **it is stable**.
- **Positive vs. Negative Feedback (`3-43F5`):** Oscillators require **sufficient positive feedback** (negative feedback *prevents* oscillation!).

{{< pool-quiz >}}
