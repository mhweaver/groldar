---
title: "Electrical Measurements"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 6
weight: 6
status: "fact-checked"
summary: "Effective (RMS) AC voltage and sine wave conversion multipliers for peak, average, and peak-to-peak measurements including the 117 V household example."
questions:
  - "3-6A1"
  - "3-6A2"
  - "3-6A3"
  - "3-6A4"
  - "3-6A5"
  - "3-6A6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement A, Key Topic 6 — 3-6A1 through 3-6A6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), AC Voltage Values"
  - "U.S. Navy NEETS Module 3: Introduction to Circuit Protection, Control, and Measurement (NAVEDTRA 14175), Meters"
---

An alternating sine wave continually changes amplitude, sweeping from zero to a positive crest, back through zero to a negative trough, and returning to zero each cycle. Because it has no single constant voltage or current, technicians express its magnitude in four standard ways: **RMS (effective)**, **peak**, **peak-to-peak**, and **average**. Keeping these conversions distinct prevents under-rating power-supply components for peak stress or miscalculating RF power from oscilloscope measurements.

## RMS (Effective) Values and Standard AC Meters

When you connect a standard AC voltmeter or AC ammeter (discussed further in [Indicating Meters]({{< relref "/element-3/kt-74-indicating-meters.md" >}})) to a sinusoidal circuit, the scale displays **effective (RMS)** values—so an AC ammeter reports effective (RMS) current {{< q "3-6A1" >}}, and a standard AC voltmeter reports effective (RMS) voltage.

**RMS** stands for **Root Mean Square** (the square root of the mean of the squared instantaneous values over a full cycle). Engineers call RMS the **effective** value because an AC sine wave with an RMS value of $10\text{ V}$ produces the *exact same heating power* in a resistor as $10\text{ V}$ of steady DC. That lets technicians plug RMS readings straight into Ohm's law and DC power formulas ($P = E_{\text{RMS}} \times I_{\text{RMS}}$ for resistive loads) without extra conversion factors.

For a pure sine wave, the mathematical relationships among Peak ($V_p$), Peak-to-Peak ($V_{pp}$), RMS ($V_{\text{RMS}}$), and half-cycle Average ($V_{\text{avg}}$) are exact constants derived from calculus:

- $V_{\text{RMS}} = \frac{1}{\sqrt{2}} V_p \approx 0.707 \times V_p$
- $V_p = \sqrt{2} \times V_{\text{RMS}} \approx \mathbf{1.414} \times V_{\text{RMS}}$
- $V_{pp} = 2 \times V_p = 2\sqrt{2} \times V_{\text{RMS}} \approx 2.828 \times V_{\text{RMS}}$
- $V_{\text{avg}} = \frac{2}{\pi} V_p \approx 0.637 \times V_p$

## Converting From an AC Voltmeter (RMS) Reading

Because standard AC voltmeters read RMS directly, two conversions show up constantly on the service bench:

### 1. RMS to Peak Voltage (Multiply by 1.414)
To determine the highest instantaneous stress placed on insulation, rectifier diodes, or filter capacitors, you need the **peak** voltage. Multiply the AC voltmeter (RMS) reading by **1.414** ($\sqrt{2}$) {{< q "3-6A2" >}}:

$$V_{\text{peak}} = 1.414 \times V_{\text{RMS}}$$

### 2. RMS to Average Voltage (Multiply by 0.9)
Note that over one *complete* $360^\circ$ cycle, the mathematical average of a pure sine wave is zero (the positive half cancels the negative half). In electrical engineering, "average value" of an AC sine wave always means the average of one *half-cycle* (equivalent to the DC average after ideal full-wave rectification): $V_{\text{avg}} = 0.637 \times V_p$.

Substituting $V_p = 1.414 \times V_{\text{RMS}}$ gives:
$$V_{\text{avg}} = \frac{2}{\pi} \times \left(\sqrt{2} \times V_{\text{RMS}}\right) = 0.9003 \times V_{\text{RMS}} \approx \mathbf{0.9} \times V_{\text{RMS}}$$

Multiply the AC voltmeter (RMS) reading by **0.9** to obtain the half-cycle average voltage {{< q "3-6A5" >}}. Notice the relationship: $\frac{\text{RMS}}{\text{Average}} = \frac{0.707}{0.637} = 1.11$, known as the **form factor** of a sine wave, and its reciprocal is $\frac{1}{1.11} = 0.9$.

### Summary Conversion Matrix (Pure Sine Wave)

| Given Value | Multiply by → to get **Peak** | Multiply by → to get **Peak-to-Peak** | Multiply by → to get **RMS** | Multiply by → to get **Average** |
| :--- | :---: | :---: | :---: | :---: |
| **RMS (AC Meter)** | **1.414** | 2.828 | 1.000 | **0.900** |
| **Peak** | 1.000 | 2.000 | 0.707 | 0.637 |
| **Peak-to-Peak (Scope)** | 0.500 | 1.000 | 0.3536 | 0.318 |
| **Average** | 1.571 | 3.142 | 1.111 | 1.000 |

## Household AC Outlet Benchmark: 117 V RMS and 165.5 V Peak

Reflecting classic North American nominal utility ratings (115–120 V AC, centered on 117 V), the standard reference value for the RMS voltage at a common household outlet is **117 V AC** {{< q "3-6A3" >}}.

Applying the RMS-to-peak multiplier ($1.4142$) to that 117-V RMS benchmark gives:

$$V_{\text{peak}} = 117\text{ V} \times 1.4142 = \mathbf{165.5\text{ volts}}$$

The corresponding peak voltage at a 117-V RMS household outlet is **165.5 V** {{< q "3-6A6" >}}, with a full peak-to-peak swing from $-165.5\text{ V}$ to $+165.5\text{ V}$ of $331\text{ V}$.

## Reading Waveforms on an Oscilloscope

While an AC multimeter computes an RMS number for you, an oscilloscope draws a live picture of voltage versus time on a gridded screen (graticule). When viewing a pure sine wave on a scope, you do not need to locate the exact zero-volt centerline to read the full vertical span from the top positive crest down to the bottom negative trough: simply count vertical graticule divisions from crest to trough and multiply by the Volts/Div setting.

For that reason, **peak-to-peak** is the easiest voltage amplitude to measure directly on an oscilloscope {{< q "3-6A4" >}}. Once you read $V_{pp}$ off the screen, dividing by 2 gives $V_p$, and multiplying $V_p$ by $0.707$ (or multiplying $V_{pp}$ by $0.3536$) yields $V_{\text{RMS}}$—a technique applied in [Ohm's Law-2]({{< relref "/element-3/kt-10-ohms-law-2.md" >}}) and [Measurement Procedures]({{< relref "/element-3/kt-78-measurement-procedures.md" >}}) to compute RF transmitter PEP across a 50-ohm dummy load.

{{< diagram src="diagrams/e3-kt06/sine-amplitude-conversions.svg" caption="Figure 1. Oscilloscope view of one 360° cycle of 117 V RMS household AC showing Peak (+165.5 V), RMS (117 V), Average (105.3 V), and Peak-to-Peak (331 V) relationships (3-6A1 through 3-6A6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Standard AC ammeter reading | **Effective (RMS)** current (equal heating to DC) | {{< q "3-6A1" >}} |
| RMS-to-peak multiplier | Multiply AC voltmeter reading by **1.414** ($\sqrt{2}$) | {{< q "3-6A2" >}} |
| Household outlet RMS voltage | **117 V AC** nominal reference | {{< q "3-6A3" >}} |
| Easiest oscilloscope measurement | **Peak-to-peak** (full crest-to-trough vertical span) | {{< q "3-6A4" >}} |
| RMS-to-average multiplier | Multiply AC voltmeter reading by **0.9** | {{< q "3-6A5" >}} |
| Household outlet peak voltage | **165.5 V** ($117 \times 1.4142$; $331\text{ V}_{pp}$) | {{< q "3-6A6" >}} |

{{< pool-quiz >}}
