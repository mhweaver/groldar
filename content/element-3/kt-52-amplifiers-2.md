---
title: "Amplifiers-2"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 52
weight: 52
status: "ai-reviewed"
summary: "Class A peak-voltage headroom, Class AB 50% efficiency power budgets, and Class AB/B/C conduction intervals."
questions:
  - "3-52G1"
  - "3-52G2"
  - "3-52G3"
  - "3-52G4"
  - "3-52G5"
  - "3-52G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Putting the four operating classes from [Amplifiers-1]({{< relref "/element-3/kt-51-amplifiers-1.md" >}}) to work on a service bench means checking two practical limits before powering up a transmitter: how much input swing a **Class A** driver can accept before clipping, and how much DC supply power a **Class AB** linear amplifier demands to deliver rated RF output. A brief conduction-angle recap then ties those bench limits back to **Class AB**, **Class B**, and **Class C** stages.

## Class A Signal-Handling Headroom: Why Peak Voltage Matters

Suppose a Class A audio or RF driver stage has a DC quiescent bias point that allows the input signal to swing $\pm 2.0\text{ V}$ linearly before the positive crest enters saturation or the negative trough drops into cutoff. When a complex voice or RF waveform is applied, neither the *average* nor the *RMS* value indicates how high the instantaneous crests reach—for example, a $1.5\text{ V}_{\text{RMS}}$ sine wave actually reaches $2.12\text{ V}_{\text{peak}}$, flattening the tops and bottoms into distortion.

Because clipping occurs the instant a waveform crest crosses cutoff or saturation, **peak voltage** is the input-amplitude parameter most valuable for evaluating the signal-handling capability of a Class A stage {{< q "3-52G2" >}}. Keeping peak input voltage inside the linear active window keeps distortion low.

## DC Power Budgeting for a Class AB RF Linear Amplifier

Every RF transmitter amplifier converts DC electrical power drawn from the power supply ($P_{\text{DC,in}} = V_{\text{DC}} \times I_{\text{DC}}$) into useful RF output power ($P_{\text{RF,out}}$) delivered to the antenna and waste heat dissipated in the final transistors or vacuum tubes:

$$\text{Efficiency }(\eta) = \frac{P_{\text{RF,out}}}{P_{\text{DC,in}}} \implies P_{\text{DC,in}} = \frac{P_{\text{RF,out}}}{\eta}$$

For a typical **Class AB linear RF amplifier** driven by a continuous unmodulated carrier (or at full Peak Envelope Power, PEP), real-world plate or collector efficiency sits around 50% ($\eta \approx 0.50$): roughly half of the DC input power becomes RF output, and the other half heats the heatsink.

For an unmodulated-carrier Class AB stage delivering $500\text{ watts}$ of PEP output at 50% efficiency, the required DC input power is approximately:

$$P_{\text{DC,in}} \approx \frac{P_{\text{RF,out}}}{0.50} = \frac{500\text{ W}}{0.50} = \mathbf{1{,}000\text{ watts}}$$ {{< q "3-52G4" >}}

*(Note: That 2-to-1 ratio explains why a 500 W HF linear amplifier requires a 1,000 W-class power supply and forced-air cooling to shed roughly 500 W of waste heat.)*

## Conduction-Angle Recap: Classes AB, B, and C

Recapping the bias-point progression from [Amplifiers-1]({{< relref "/element-3/kt-51-amplifiers-1.md" >}}) (and the semiconductor bias states in [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}})), the table below pairs each non-Class-A stage with its exact conduction interval across a $360^\circ$ sine-wave cycle:

| Amplifier Class | Bias Relative to Cutoff | Output Conduction Interval |
| :--- | :--- | :--- |
| **Class AB** | Slightly above cutoff (small idle current) | More than $180^\circ$, less than $360^\circ$ {{< q "3-52G5" >}} |
| **Class B** | Right at cutoff (zero idle current) | Exactly $180^\circ$ {{< q "3-52G1" >}} {{< q "3-52G6" >}} |
| **Class C** | Well beyond cutoff | Less than $180^\circ$ {{< q "3-52G3" >}} |

In short, **Class AB** spans the transition between full-cycle Class A and half-cycle Class B; **Class B** is defined specifically by conducting for one $180^\circ$ half-cycle (so two matched devices in push-pull reconstruct a full sine wave); and **Class C** conducts in brief pulses under $180^\circ$, relying on a resonant tank circuit to restore the waveform.

{{< diagram src="diagrams/e3-kt52/class-ab-b-c-and-headroom.svg" caption="Class A peak-voltage headroom, Class AB 50% efficiency power budget, and Class AB/B/C conduction intervals (3-52G1–3-52G6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Class B conduction interval | Half-cycle output: exactly $180^\circ$ | {{< q "3-52G1" >}}, {{< q "3-52G6" >}} |
| Class A headroom metric | Peak voltage marks the clipping threshold | {{< q "3-52G2" >}} |
| Class C conduction interval | Short pulses: less than $180^\circ$ | {{< q "3-52G3" >}} |
| Class AB DC input power | At ~50% efficiency, $500\text{ W}$ RF needs $\approx 1{,}000\text{ W}$ DC | {{< q "3-52G4" >}} |
| Class AB conduction interval | Between half and full cycle: $>180^\circ$ and $<360^\circ$ | {{< q "3-52G5" >}} |

{{< pool-quiz >}}
