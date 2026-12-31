---
title: "Amplifiers-2"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 52
weight: 52
status: "draft"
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

## Overview & Commercial Radio Context

Key Topic 52 builds directly on the amplifier classes from Key Topic 51 by drilling the exact conduction angles of **Class B**, **Class AB**, and **Class C** stages, explaining why **peak input voltage**—not RMS or average—governs whether a Class A amplifier clips, and showing how to estimate **DC input power** when sizing power supplies and cooling fans for a 500-watt Class AB RF linear amplifier.

---

## Exact Conduction Angles: Class B, Class AB, and Class C

Review the remaining three classes side-by-side so you can answer any angle question in two seconds flat:

* **Class B Amplifier:** Biased right at the transistor's cutoff point with zero resting idle current, so only the positive half of a sine wave pushes the device into conduction.
  - **The Class B amplifier output is present for 180 degrees of the input cycle** {{< q "3-52G1" >}}.
  - Stated in reverse, **Class B is the class of amplifier characterized by conduction for 180 degrees of the input wave** {{< q "3-52G6" >}}.

* **Class AB Amplifier:** Biased slightly *above* cutoff so it conducts through all of the positive half-cycle ($180^\circ$) plus a small margin into the negative half-cycle before turning off.
  - **The Class AB amplifier output is present for more than 180 degrees but less than 360 degrees of the input cycle** {{< q "3-52G5" >}}.

* **Class C Amplifier:** Biased *well beyond* cutoff so only the extreme crest of the input waveform exceeds turn-on threshold.
  - **The Class C amplifier output is present for less than 180 degrees of the input cycle** {{< q "3-52G3" >}}.

---

## Evaluating Class A Signal-Handling Capability: Why Peak Voltage Matters

Suppose a Class A audio or RF driver stage has a DC quiescent bias point that allows the input signal to swing $\pm 2.0\text{ V}$ linearly before the positive crest slams into saturation or the negative trough drops into cutoff. Now suppose you feed in a complex voice or RF waveform. What amplitude parameter tells you whether the amplifier will clip?

Neither the *average* nor the *RMS* value tells you how high the sharpest instantaneous crests reach—for example, a $1.5\text{ V}_{\text{RMS}}$ sine wave actually hits **$2.12\text{ V}_{\text{peak}}$**, instantly flattening the tops and bottoms into ugly distortion!

Therefore, **peak voltage is the input-amplitude parameter most valuable in evaluating the signal-handling capability of a Class A amplifier** {{< q "3-52G2" >}}. Whenever peak input voltage stays inside the transistor's linear active window, distortion remains minimal; the moment *peak* voltage crosses either cutoff or saturation, clipping begins.

---

## Sizing DC Input Power for a Class AB RF Power Amplifier

Every RF transmitter amplifier converts DC electrical power drawn from the power supply ($P_{\text{DC,in}} = V_{\text{DC}} \times I_{\text{DC}}$) into two things: useful **RF output power ($P_{\text{RF,out}}$)** delivered to the antenna, and waste **heat** dissipated in the final transistors or vacuum tubes:

$$\text{Efficiency }(\eta) = \frac{P_{\text{RF,out}}}{P_{\text{DC,in}}} \implies P_{\text{DC,in}} = \frac{P_{\text{RF,out}}}{\eta}$$

For a typical **Class AB RF linear power amplifier** driven by a continuous unmodulated carrier (or at full Peak Envelope Power, PEP), real-world plate/collector efficiency sits right around **50%** ($\eta \approx 0.50$): roughly half of the DC input power becomes radiated RF output, and the other half heats the heatsink!

**Worked Exam Problem (`3-52G4`):** What is the approximate DC input power to a Class AB RF power amplifier stage in an unmodulated carrier transmitter when the PEP output power is $500\text{ watts}$?

$$P_{\text{DC,in}} \approx \frac{P_{\text{RF,out}}}{0.50} = \frac{500\text{ W}}{0.50} = \mathbf{1{,}000\text{ watts}}$$ {{< q "3-52G4" >}}

*(Rule of thumb for commercial RF linear benches: For a Class AB amplifier, **DC input power $\approx 2 \times$ RF output power**! That immediately explains why a 500 W marine/HF linear amplifier needs a 1,000+ W power supply and serious forced-air cooling to shed the remaining ~500 W of waste heat!)*

{{< diagram src="diagrams/e3-kt52/class-ab-b-c-and-headroom.svg" caption="Class A peak-voltage headroom, Class AB 50% efficiency power budget, and Class AB/B/C conduction intervals (3-52G1–3-52G6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **DC Input MUST Exceed RF Output (`3-52G4`):** Conservation of energy instantly eliminates `250 watts`! At ~50% Class AB efficiency, $500\text{ W}$ RF out demands approximately **$1{,}000\text{ watts}$** DC in.
- **Class A Input Metric (`3-52G2`):** Always **Peak voltage** (not RMS or average), because peak excursions determine whether the stage hits saturation or cutoff!
- **Exact Angle Matching (`3-52G1`, `3-52G3`, `3-52G5`, `3-52G6`):** Class B = **180°**; Class AB = **more than 180° and less than 360°**; Class C = **less than 180°**.

{{< pool-quiz >}}
