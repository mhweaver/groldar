---
title: "Indicating Meters"
element: 3
subelement: "L"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 74
weight: 74
status: "draft"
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

## Overview & Commercial Radio Context

Every troubleshooting session—whether chasing down a blown fuse on a vessel's 24 V radio bus, verifying that a marine VHF antenna matches its coax feedline, or probing frozen TTL logic inside a PLL synthesizer—starts with picking the right **indicating meter** and reading it accurately. Subelement L kicks off with the workhorse instruments on every technician's bench: **D'Arsonval analog meter movements** (and how series multipliers and parallel shunts expand their ranges), **digital multimeters (DMMs)** with half-digit displays, **logic probes**, and **SWR meters**.

---

## Extending Analog Meter Ranges: Series Multipliers vs. Parallel Shunts

At the heart of a traditional analog VOM (Volt-Ohm-Milliammeter) sits a delicate moving-coil D'Arsonval galvanometer that deflects full scale on a tiny fixed current—commonly $50\ \mu\text{A}$ ($0.00005\text{ A}$) across a small coil resistance (such as $2{,}000\ \Omega$). How do engineers adapt that single fragile movement to measure either $500\text{ volts}$ or $20\text{ amperes}$ safely?

### 1. Voltmeter Range Extension — Series Multiplier Resistor
To measure high voltage without slamming destructive current through the delicate meter coil, you wire a high-value precision resistor **in series** with the movement so the resistor absorbs almost all of the applied voltage while limiting loop current to the meter's safe microamp rating. Accordingly, **the purpose of a series multiplier resistor used with a voltmeter is to increase the voltage-indicating range of the voltmeter** {{< q "3-74L3" >}}.

### 2. Ammeter Range Extension — Parallel Shunt Resistor
To measure heavy current (like a 25 A HF marine transmitter draw) without vaporizing the fine hair-thin coil wire, you wire a very low-resistance, heavy-duty metal bar or precision resistor **in parallel (shunt)** directly across the meter terminals! Most of the circuit's heavy current bypasses ("shunts") safely around the coil through the low-resistance shunt bar, while a tiny exact fraction passes through the meter movement. Accordingly, **the purpose of a shunt resistor used with an ammeter is to increase the ampere-indicating range of the ammeter** {{< q "3-74L4" >}}.

### 3. Half-Scale Meter Movement Deflection Calculation (`3-74L2`)
Because a D'Arsonval movement's needle deflection is directly proportional to current through its coil:
- Full-scale deflection occurs at full rated current ($I_{\text{full}}$).
- **Half-scale deflection** occurs at exactly **half** the rated current ($I_{\text{half}} = \frac{1}{2} I_{\text{full}}$)!

**Worked Exam Problem (`3-74L2`):** A $50\ \mu\text{A}$ meter movement has an internal resistance of $2{,}000\ \Omega$. What applied voltage is required to indicate **half-scale deflection**?
1. Half-scale current:
   $$I_{\text{half}} = \frac{50\ \mu\text{A}}{2} = 25\ \mu\text{A} = 25 \times 10^{-6}\text{ A}$$
2. Apply Ohm's Law ($E = I \times R$):
   $$E = (25 \times 10^{-6}\text{ A}) \times 2{,}000\ \Omega = \mathbf{0.05\text{ volts}}$$ {{< q "3-74L2" >}}
*(Trap Alert: Forgetting the word **"half-scale"** and using the full $50\ \mu\text{A}$ gives $0.10\text{ V}$—distractor B! Always check whether the stem asks for full-scale or half-scale deflection!)*

---

## Understanding the "1/2 Digit" on a Digital Multimeter (DMM)

When shopping for or reading a Digital Multimeter (DMM), specifications list display resolution as **"3½ digits"** (max count `1999`) or **"4½ digits"** (max count `19999`). Why "half" a digit?
- The right-hand **full digits** can display every numeral from `0` through `9`.
- The leftmost **1/2 digit** can only display either blank (`0`) or **`1`**! That lets a 3½-digit DMM on its "2-volt" range read all the way up to `1.999 V` (instead of forcing you to step up to the 10 V or 20 V range at `0.999 V` and lose a decimal place of precision!).

Put in the exact phrasing of the FCC Element 3 exam, **a 1/2 digit on a DMM provides partial extended accuracy on the lower part of the range** {{< q "3-74L1" >}} (for example, measuring a 12.6 V marine battery as `12.60 V` on a 20 V range—doubling resolution over a pure 3-digit meter that caps at `9.99 V`!).

---

## Picking the Right Dedicated Bench Instrument: Logic Probe & SWR Meter

* **Checking Digital Logic States:** As introduced in Key Topic 33 (`3-33E5`), **a logic probe is the instrument used to indicate high and low digital voltage states** {{< q "3-74L5" >}} (instantly lighting HIGH, LOW, or PULSE indicators on TTL/CMOS pins).
* **Verifying Antenna System Health:** A DC ohmmeter cannot verify an RF antenna's impedance match (a grounded shunt-fed marine whip or DC-grounded folded dipole reads $0\ \Omega$ on DC yet radiates perfectly at 156 MHz!). Instead, **an SWR meter may be used to verify proper radio antenna functioning** {{< q "3-74L6" >}}—measuring forward and reflected RF power on the feedline under live transmit power to confirm low Standing Wave Ratio ($< 1.5:1$ or $2:1$).

{{< diagram src="diagrams/e3-kt74/meter-multipliers-shunts-and-dmm.svg" caption="Voltmeter series multiplier vs. ammeter parallel shunt, half-scale meter math, and 3½-digit DMM with bench tools (3-74L1–3-74L6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Multiplier vs. Shunt (`3-74L3` vs. `3-74L4`):** Both **INCREASE** the meter's range! **Series multiplier** increases a **voltmeter's** voltage range; **parallel shunt** increases an **ammeter's** current range.
- **Half-Scale vs. Full-Scale (`3-74L2`):** Always divide full-scale microamps by **2** before multiplying by internal resistance: $25\ \mu\text{A} \times 2{,}000\ \Omega = \mathbf{0.05\text{ V}}$ (NOT $0.10\text{ V}$!).
- **DMM 1/2 Digit (`3-74L1`):** Refers to **partial extended accuracy on the lower part of the range** (not a physically smaller LED digit!).

{{< pool-quiz >}}
