---
title: "Indicating Meters"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 74
weight: 74
status: "fact-checked"
summary: "Analog voltmeter multipliers, ammeter shunts, half-scale D'Arsonval math, 3½-digit DMMs, logic probes, and SWR meters."
questions:
  - "3-74L1"
  - "3-74L2"
  - "3-74L3"
  - "3-74L4"
  - "3-74L5"
  - "3-74L6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain analog/digital meter instrumentation fundamentals)"
---

Every bench diagnosis—whether tracing a blown fuse on a vessel's 24 V radio bus, verifying a marine VHF antenna match, or checking digital logic pins inside a frequency synthesizer—relies on selecting the right **indicating meter** and interpreting its scale accurately. Alongside the AC RMS relationships covered in [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}}), practical bench work depends on **D'Arsonval analog meter movements** (extended with multipliers and shunts), **digital multimeters (DMMs)** with half-digit displays, **logic probes**, and **SWR meters**.

## Extending Analog Meter Ranges: Series Multipliers vs. Parallel Shunts

At the heart of a traditional analog VOM (Volt-Ohm-Milliammeter) sits a moving-coil D'Arsonval galvanometer that deflects full scale on a small fixed current—commonly $50\ \mu\text{A}$ ($0.00005\text{ A}$) across a small coil resistance (such as $2{,}000\ \Omega$). Adapting that single sensitive movement to measure either $500\text{ volts}$ or $20\text{ amperes}$ requires adding external precision resistors calculated with [Ohm's Law]({{< relref "/element-3/kt-09-ohms-law-1.md" >}}).

### 1. Voltmeter Range Extension — Series Multiplier Resistor
To measure high voltage without forcing destructive current through the delicate meter coil, a high-value precision resistor is wired **in series** with the movement so the resistor drops almost all of the applied voltage while limiting loop current to the meter's microamp rating. In this configuration, **a series multiplier resistor increases the voltage-indicating range of a voltmeter** {{< q "3-74L3" >}}.

### 2. Ammeter Range Extension — Parallel Shunt Resistor
To measure heavy current (such as a 25 A HF marine transmitter draw) without overheating the fine coil wire, a very low-resistance metal bar or precision resistor is wired **in parallel (shunt)** directly across the meter terminals. Most of the circuit's current bypasses ("shunts") around the coil through the low-resistance bar, while a small calibrated fraction passes through the meter movement. Thus, **a shunt resistor used with an ammeter increases the ampere-indicating range of the ammeter** {{< q "3-74L4" >}}.

### 3. Half-Scale Meter Movement Deflection Calculation
Because a D'Arsonval movement's needle deflection is directly proportional to current through its coil:
- Full-scale deflection occurs at full rated current ($I_{\text{full}}$).
- **Half-scale deflection** occurs at exactly half the rated current ($I_{\text{half}} = \frac{1}{2} I_{\text{full}}$).

**Worked Example:** A $50\ \mu\text{A}$ meter movement has an internal resistance of $2{,}000\ \Omega$. What applied voltage is required to indicate **half-scale deflection**?
1. Half-scale current:
   $$I_{\text{half}} = \frac{50\ \mu\text{A}}{2} = 25\ \mu\text{A} = 25 \times 10^{-6}\text{ A}$$
2. Apply Ohm's Law ($E = I \times R$):
   $$E = (25 \times 10^{-6}\text{ A}) \times 2{,}000\ \Omega = \mathbf{0.05\text{ volts}}$$ {{< q "3-74L2" >}}

Notice that forgetting the half-scale condition and multiplying the full $50\ \mu\text{A}$ rating by $2{,}000\ \Omega$ yields $0.10\text{ V}$, which corresponds to full-scale deflection rather than half-scale.

## Understanding the "1/2 Digit" on a Digital Multimeter (DMM)

Specifications for a Digital Multimeter (DMM) commonly list display resolution as **"3½ digits"** (maximum count `1999`) or **"4½ digits"** (maximum count `19999`). The term "half" describes the leftmost character:
- The right-hand **full digits** can display every numeral from `0` through `9`.
- The leftmost **1/2 digit** can only display either blank (`0`) or **`1`**, letting a 3½-digit DMM on its "2-volt" range read all the way up to `1.999 V` instead of stepping up to the 20 V range at `0.999 V` and losing a decimal place of resolution.

In standard DMM terminology, **a 1/2 digit provides partial extended accuracy on the lower part of the range** {{< q "3-74L1" >}}—for example, measuring a 12.6 V marine battery as `12.60 V` on a 20 V range, providing one extra decimal place (10× finer resolution) compared to a pure 3-digit meter that tops out at `9.99 V` and must step up to its next range (reading `12.6 V`).

## Dedicated Bench Instruments: Logic Probe and SWR Meter

* **Checking Digital Logic States:** As introduced in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}}), **a logic probe indicates high and low digital voltage states** {{< q "3-74L5" >}}, lighting *high*, *low*, or *pulse* indicators on TTL and CMOS pins.
* **Verifying Antenna System Health:** A DC ohmmeter cannot verify an RF antenna's impedance match—a grounded shunt-fed marine whip or DC-grounded folded dipole reads $0\ \Omega$ on DC yet radiates properly at 156 MHz. Instead, **an SWR meter is used to verify proper radio antenna functioning** {{< q "3-74L6" >}}, measuring forward and reflected RF power on the feedline under live transmit power to confirm low Standing Wave Ratio ($< 1.5:1$ or $2:1$).

{{< diagram src="diagrams/e3-kt74/meter-multipliers-shunts-and-dmm.svg" caption="Voltmeter series multiplier vs. ammeter parallel shunt, half-scale meter math, and 3½-digit DMM with bench tools (3-74L1–3-74L6)." >}}

## Quick Exam Checkpoints

- **Multiplier vs. Shunt:** Both *increase* the meter's measurement range—a **series multiplier** increases a **voltmeter's** voltage range {{< q "3-74L3" >}}, whereas a **parallel shunt** increases an **ammeter's** current range {{< q "3-74L4" >}}.
- **Half-Scale vs. Full-Scale:** Divide full-scale microamps by **2** before multiplying by internal resistance: $25\ \mu\text{A} \times 2{,}000\ \Omega = \mathbf{0.05\text{ V}}$ rather than $0.10\text{ V}$ {{< q "3-74L2" >}}.
- **DMM 1/2 Digit:** Provides **partial extended accuracy on the lower part of the range** rather than a physically smaller display character {{< q "3-74L1" >}}.

{{< pool-quiz >}}
