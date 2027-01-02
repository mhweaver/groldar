---
title: "Op Amps"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 30
weight: 30
status: "fact-checked"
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

An **operational amplifier (op-amp)** is a high-gain, direct-coupled differential amplifier integrated circuit with two inputs—an **inverting input (`-`)** and a **non-inverting input (`+`)**—and a single-ended output. Inside marine and aviation transceivers, op-amps handle microphone preamplification, active CW and voice audio filtering without heavy iron-core inductors, squelch threshold detection, sub-audible tone generation, and DC voltage summing. This chapter examines how **external negative feedback** stabilizes closed-loop gain, why active op-amp filters outperform passive LC audio networks, how open-loop operation turns an op-amp into a comparator, and how timing capacitance controls oscillation frequency in official FCC **Figure 3D6**.

## Ideal Op-Amp Behavior, External Negative Feedback, and Closed-Loop Gain

An ideal op-amp has three defining characteristics:
1. **Enormous open-loop voltage gain** (typically $100{,}000\times$ to $1{,}000{,}000\times$, or 100–120 dB at DC).
2. **Very high input impedance** (drawing virtually zero input current).
3. **Very low output impedance** (driving loads cleanly).

Because raw open-loop gain varies widely between individual chips and drifts with temperature, linear op-amp stages are rarely operated without feedback. Instead, a precision **external feedback network** (typically resistors $R_{\text{in}}$ and $R_f$) is wired around the device.

- **Closed-Loop Gain Control:** Closed-loop op-amp voltage gain is determined by the **external feedback network** {{< q "3-30D3" >}}, making circuit gain predictable and independent of internal silicon tolerances.
- **Where Feedback Connects:** For stable, linear gain control, feedback must be **negative** (degenerative) so that a fraction of the output opposes changes at the input. Accordingly, the external feedback network is connected **from the output to the inverting (`-`) input** {{< q "3-30D4" >}}.

### Inverting vs. Non-Inverting Amplifiers
- **Inverting Op-Amp:** The input signal enters through $R_{\text{in}}$ into the **inverting (`-`) input**, while the non-inverting (`+`) input is grounded and feedback resistor $R_f$ connects output back to `-`. Voltage gain is $A_v = -\frac{R_f}{R_{\text{in}}}$. Because of that minus sign, an inverting operational amplifier circuit has input and output signals **180 degrees out of phase** {{< q "3-30D2" >}}.
- **Non-Inverting Op-Amp:** The input signal enters the **non-inverting (`+`) input**, while the feedback divider still connects from output to the **inverting (`-`) input**. Voltage gain is $A_v = 1 + \frac{R_f}{R_1}$, and input and output remain **in phase ($0^\circ$)**.

## Active Op-Amp Audio Filters vs. Passive LC Filters

Building a steep 300–3,000 Hz audio bandpass filter or a 700 Hz CW filter from passive inductors and capacitors requires large, heavy iron-core coils that are prone to picking up 60 Hz AC hum. Moreover, passive networks can only dissipate or store energy, so they inevitably attenuate the desired signal (**insertion loss**).

Combining an op-amp with small, inexpensive resistors and capacitors creates an **active audio filter** (a circuit class explored alongside passive LC designs in [Filters]({{< relref "/element-3/kt-47-filters.md" >}})) that eliminates bulky inductors and boosts weak audio signals. The main advantage of using an op-amp audio filter over a passive LC audio filter is that **op-amps exhibit gain rather than insertion loss** {{< q "3-30D1" >}}.

## Open-Loop Operation: The Voltage Comparator

When negative feedback is deliberately omitted and the op-amp runs **open-loop**, an open-loop gain above $100{,}000$ drives the output straight into its positive or negative supply rail on even a millivolt difference between the `+` and `-` inputs:
- If $V_+ > V_-$, the output switches HIGH ($+V_{\text{sat}}$).
- If $V_+ < V_-$, the output switches LOW ($-V_{\text{sat}}$ or $0\text{ V}$).

That two-state threshold detector—used in squelch gates, low-voltage battery alarms, and analog-to-digital converters—is a **comparator**. Among standard op-amp circuits (inverting amplifier, non-inverting amplifier, active filter, and comparator), the **comparator** is the circuit operated **open-loop** {{< q "3-30D5" >}}.

{{< diagram src="diagrams/e3-kt30/opamp-feedback-and-comparator.svg" caption="Closed-loop inverting op-amp using external negative feedback for 180° inverted gain (3-30D2–3-30D4) vs. an open-loop comparator without feedback (3-30D5), plus the active filter gain advantage (3-30D1)." >}}

## Analyzing Official Exam Schematic: Figure 3D6 (Op-Amp RC Oscillator)

To sustain continuous oscillation (producing an audio test tone or square-wave clock), an op-amp oscillator pairs **positive feedback** (to the `+` input to create switching hysteresis) with an **RC timing network** (`R` and capacitor `C`) on the feedback path to the `-` input.

In any RC oscillator—whether a relaxation square-wave oscillator or a Wien-bridge / phase-shift sine-wave oscillator—the oscillation frequency is **inversely proportional** to the [RC time constant]({{< relref "/element-3/kt-14-rc-time-constants-1.md" >}}) ($\tau = RC$):

$$f \propto \frac{1}{R \cdot C}$$

Physically, a larger capacitor `C` stores more charge and takes longer to charge and discharge through resistor `R`. A longer period ($T$) directly yields fewer cycles per second (**lower frequency**, $f = 1/T$).

In the op-amp oscillator circuit shown in **Figure 3D6**, if the capacitance of `C` were suddenly doubled, the **frequency would be lower** {{< q "3-30D6" >}} (cut roughly in half).

{{< diagram src="figures/element3/fig-3d6.png" caption="Official FCC Figure 3D6: Op-amp RC oscillator. Doubling the timing capacitor C halves the oscillating frequency (3-30D6)." >}}

## Quick Exam Checkpoints

- **External Negative Feedback:** Closed-loop gain is set by the *external* feedback network connected from the output back to the inverting (`-`) input, not the non-inverting (`+`) input.
- **Inverting Phase Relationship:** An inverting op-amp stage shifts the output **180 degrees out of phase** with the input.
- **Open-Loop vs. Closed-Loop:** Inverting amplifiers, non-inverting amplifiers, and active filters all rely on closed-loop negative feedback; only the **comparator** operates open-loop.
- **Active Audio Filter Advantage:** Op-amp filters exhibit signal **gain** rather than the **insertion loss** of passive LC networks.
- **Doubling Timing Capacitance:** Larger $C$ lengthens the RC charge/discharge period, producing a **lower frequency** in Figure 3D6.

{{< pool-quiz >}}
