---
title: "Op Amps"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 30
weight: 30
status: "draft"
summary: "Op-amp negative feedback, closed-loop inverting gain and 180° phase shift, active audio filters, open-loop comparators, and Figure 3D6."
questions:
  - "3-30D1"
  - "3-30D2"
  - "3-30D3"
  - "3-30D4"
  - "3-30D5"
  - "3-30D6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement D, Key Topic 30 — 3-30D1 through 3-30D6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

An **operational amplifier (op-amp)** is a high-gain, direct-coupled differential amplifier integrated circuit with two inputs—an **inverting input (`-`)** and a **non-inverting input (`+`)**—and a single-ended output. Inside marine and aviation transceivers, op-amps perform almost every baseband and audio job: shaping microphone preamplifier response, building razor-sharp active CW/voice audio filters without heavy iron-core inductors, squelch threshold detection, CTCSS sub-audible tone generation, and DC voltage summing. This Key Topic explains why op-amp active filters beat passive LC audio filters, how **external negative feedback** governs closed-loop gain, when an op-amp runs **open-loop** as a comparator, and how capacitor changes tune an op-amp oscillator (**Figure 3D6**).

---

## Ideal Op-Amp Behavior, External Negative Feedback, and Closed-Loop Gain

An ideal op-amp has three extreme characteristics:
1. **Enormous open-loop voltage gain** (typically $100{,}000\times$ to $1{,}000{,}000\times$, or 100–120 dB at DC).
2. **Very high input impedance** (drawing virtually zero input current).
3. **Very low output impedance** (driving loads cleanly).

Because the raw open-loop gain is astronomically high and varies wildly from chip to chip and with temperature, engineers almost never use a linear op-amp without feedback. Instead, they wire a precision **external feedback network** (typically two resistors, $R_{\text{in}}$ and $R_f$) around the chip.

- **Closed-Loop Gain Control:** **Closed-loop op-amp voltage gain is set by the external feedback network** {{< q "3-30D3" >}}—making the circuit's gain rock-steady, predictable, and independent of the silicon chip's internal tolerances!
- **Where Feedback Connects:** To achieve stable, linear gain control, feedback must be **negative** (degenerative)—meaning a fraction of the output is fed back to oppose changes at the input. Therefore, **to control the gain of a closed-loop op-amp circuit, the external feedback network is connected from the output to the inverting (`-`) input** {{< q "3-30D4" >}}.

### Inverting vs. Non-Inverting Amplifiers
- **Inverting Op-Amp:** The input signal enters through $R_{\text{in}}$ into the **inverting (`-`) input**, while the non-inverting (`+`) input is grounded and feedback resistor $R_f$ connects output back to `-`. Voltage gain is $A_v = -\frac{R_f}{R_{\text{in}}}$. That minus sign means a positive-going input drives the output negative and vice versa: **an inverting operational amplifier circuit has input and output signals 180 degrees out of phase** {{< q "3-30D2" >}}.
- **Non-Inverting Op-Amp:** The input signal enters the **non-inverting (`+`) input**, while the feedback divider still connects from output to the **inverting (`-`) input**. Voltage gain is $A_v = 1 + \frac{R_f}{R_1}$, and input/output remain **in phase ($0^\circ$)**.

---

## Active Op-Amp Audio Filters vs. Passive LC Filters

Try building a steep 300–3,000 Hz audio bandpass filter or a 700 Hz CW filter out of passive inductors and capacitors: at audio frequencies, inductors must be massive, heavy, expensive iron-core coils prone to picking up 60 Hz AC hum—and because passive components contain only resistance, inductance, and capacitance, they inevitably attenuate (lose) part of your desired signal (**insertion loss**).

By combining an op-amp with tiny, inexpensive resistors and capacitors (no inductors needed!), you get an **active audio filter** that boosts weak signals while carving away noise. Thus, **the main advantage of using an op-amp audio filter over a passive LC audio filter is that op-amps exhibit gain rather than insertion loss** {{< q "3-30D1" >}}.

---

## Open-Loop Operation: The Voltage Comparator

What happens if you deliberately remove the negative feedback resistor and run an op-amp **open-loop**? With an open-loop gain of $100{,}000+$, even a $1\text{-millivolt}$ difference between the `+` and `-` inputs slams the output straight into its positive or negative power-supply rail!
- If $V_+ > V_-$, output snaps HIGH ($+V_{\text{sat}}$).
- If $V_+ < V_-$, output snaps LOW ($-V_{\text{sat}}$ or $0\text{ V}$).

That binary threshold detector—used in squelch gates, battery low-voltage alarms, and analog-to-digital converters—is a **comparator**. Among standard op-amp circuits (inverting amp, non-inverting amp, active filter, comparator), **the comparator is the op-amp circuit operated open-loop** {{< q "3-30D5" >}}.

{{< diagram src="diagrams/e3-kt30/opamp-feedback-and-comparator.svg" caption="Closed-loop inverting op-amp using external negative feedback for 180° inverted gain (3-30D2–3-30D4) vs. an open-loop comparator without feedback (3-30D5), plus the active filter gain advantage (3-30D1)." >}}

---

## Analyzing Official Exam Schematic: Figure 3D6 (Op-Amp RC Oscillator)

To make an op-amp oscillate continuously (producing an audio test tone or digital clock square wave), the circuit adds **positive feedback** (to the `+` input) paired with an **RC timing network** (`R` and capacitor `C`) on the feedback path.

In any RC oscillator—whether a relaxation square-wave oscillator (Schmitt trigger + RC loop) or a Wien-bridge / phase-shift sine-wave oscillator—the oscillation frequency is **inversely proportional** to the RC time constant ($\tau = RC$):

$$f \propto \frac{1}{R \cdot C}$$

Think physically: a larger capacitor `C` holds more charge and takes **longer** to charge up and discharge through resistor `R`. Longer period ($T$) directly means fewer cycles per second (**lower frequency**, $f = 1/T$)!

Therefore, **in the op-amp oscillator circuit shown in Figure 3D6, if the capacitance of C were suddenly doubled, the most noticeable effect would be that the frequency would be lower** {{< q "3-30D6" >}} (specifically, cut roughly in half!). *(And ignore distractor C claiming the inputs are reversed—an op-amp relaxation oscillator legitimately uses positive feedback to the `+` input alongside RC negative feedback to the `-` input!)*

{{< diagram src="figures/element3/fig-3d6.png" caption="Official FCC Figure 3D6: Op-amp RC oscillator. Doubling the timing capacitor C halves the oscillating frequency (3-30D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **External vs. Internal Feedback (`3-30D3`, `3-30D4`):** Closed-loop gain is set by the **external** feedback network wired from output back to the **inverting (`-`)** input—never the non-inverting (`+`) input for linear gain control!
- **Open-Loop Circuit (`3-30D5`):** Inverting amps, non-inverting amps, and active filters all rely on closed-loop negative feedback; only the **comparator** runs **open-loop**.
- **Doubling Capacitance (`3-30D6`):** Bigger $C \implies$ slower charging $\implies$ **lower frequency** (in both RC and LC oscillators!).

{{< pool-quiz >}}
