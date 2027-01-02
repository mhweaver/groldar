---
title: "Amplifiers-2"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 52
weight: 52
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

Evaluating an amplifier stage on a service bench requires translating the biasing classes of [Amplifiers-1]({{< relref "/element-3/kt-51-amplifiers-1.md" >}}) into concrete numbers: exact conduction intervals for Class B, Class AB, and Class C stages, the input voltage limit that keeps a Class A stage out of distortion, and the DC supply power needed to feed a linear RF power amplifier.

## Exact Conduction Angles: Class B, Class AB, and Class C

Compare the remaining three classes by their conduction intervals across a $360^\circ$ sine-wave input cycle:

* **Class B Amplifier:** Biased right at the transistor's cutoff point with zero resting idle current, so only the positive half of a sine wave pushes the device into conduction.
  - A **Class B** amplifier's output is present for **$180^\circ$** of the input cycle {{< q "3-52G1" >}}.
  - Conversely, **Class B** is the amplifier class characterized by conduction for $180^\circ$ of the input wave {{< q "3-52G6" >}}.

* **Class AB Amplifier:** Biased slightly *above* cutoff (extending the semiconductor bias states of [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}})), so it conducts through all of the positive half-cycle ($180^\circ$) plus a small margin into the negative half-cycle before turning off.
  - A **Class AB** amplifier's output is present for **more than $180^\circ$ but less than $360^\circ$** of the input cycle {{< q "3-52G5" >}}.

* **Class C Amplifier:** Biased *well beyond* cutoff so only the upper crest of the input waveform exceeds the turn-on threshold.
  - A **Class C** amplifier's output is present for **less than $180^\circ$** of the input cycle {{< q "3-52G3" >}}.

## Evaluating Class A Signal-Handling Capability: Why Peak Voltage Matters

Suppose a Class A audio or RF driver stage has a DC quiescent bias point that allows the input signal to swing $\pm 2.0\text{ V}$ linearly before the positive crest enters saturation or the negative trough drops into cutoff. When a complex voice or RF waveform is applied, neither the *average* nor the *RMS* value indicates how high the instantaneous crests reach—for example, a $1.5\text{ V}_{\text{RMS}}$ sine wave actually reaches **$2.12\text{ V}_{\text{peak}}$**, flattening the tops and bottoms into distortion.

Because clipping occurs the instant a waveform crest crosses cutoff or saturation, **peak voltage** is the input-amplitude parameter most valuable in evaluating the signal-handling capability of a Class A amplifier {{< q "3-52G2" >}}. As long as peak input voltage stays inside the transistor's linear active window, distortion remains minimal.

## Sizing DC Input Power for a Class AB RF Power Amplifier

Every RF transmitter amplifier converts DC electrical power drawn from the power supply ($P_{\text{DC,in}} = V_{\text{DC}} \times I_{\text{DC}}$) into useful **RF output power ($P_{\text{RF,out}}$)** delivered to the antenna and waste **heat** dissipated in the final transistors or vacuum tubes:

$$\text{Efficiency }(\eta) = \frac{P_{\text{RF,out}}}{P_{\text{DC,in}}} \implies P_{\text{DC,in}} = \frac{P_{\text{RF,out}}}{\eta}$$

For a typical **Class AB RF linear power amplifier** driven by a continuous unmodulated carrier (or at full Peak Envelope Power, PEP), real-world plate or collector efficiency sits around **50%** ($\eta \approx 0.50$): roughly half of the DC input power becomes RF output, and the other half heats the heatsink.

**Worked Example:** For an unmodulated-carrier Class AB RF power amplifier delivering $500\text{ watts}$ of PEP output power at 50% efficiency, the approximate DC input power is:

$$P_{\text{DC,in}} \approx \frac{P_{\text{RF,out}}}{0.50} = \frac{500\text{ W}}{0.50} = \mathbf{1{,}000\text{ watts}}$$ {{< q "3-52G4" >}}

*(In commercial RF service practice, a Class AB linear stage typically draws roughly twice its RF output power from the DC supply, explaining why a 500 W HF linear amplifier requires a 1,000 W-class power supply and forced-air cooling to shed the remaining ~500 W of waste heat.)*

{{< diagram src="diagrams/e3-kt52/class-ab-b-c-and-headroom.svg" caption="Class A peak-voltage headroom, Class AB 50% efficiency power budget, and Class AB/B/C conduction intervals (3-52G1–3-52G6)." >}}

## Quick Exam Checkpoints

- **DC Input Exceeds RF Output:** By conservation of energy, DC input power *must* exceed RF output power; at ~50% Class AB efficiency, $500\text{ W}$ of RF output requires roughly **$1{,}000\text{ watts}$** of DC input.
- **Class A Signal-Handling Metric:** Evaluate a Class A stage using **peak voltage** (not RMS or average), because peak excursions determine whether the stage hits saturation or cutoff.
- **Conduction Intervals:** **Class B** conducts for **$180^\circ$**, **Class AB** conducts for **more than $180^\circ$ and less than $360^\circ$**, and **Class C** conducts for **less than $180^\circ$**.

{{< pool-quiz >}}
