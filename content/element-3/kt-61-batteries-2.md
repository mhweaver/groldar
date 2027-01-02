---
title: "Batteries-2"
element: 3
subelement: "I"
subelement_title: "Power Sources"
key_topic: 61
weight: 61
status: "ai-reviewed"
summary: "Battery runtime watt-hour budgeting and equivalent circuit calculations with internal series resistance."
questions:
  - "3-61I1"
  - "3-61I2"
  - "3-61I3"
  - "3-61I4"
  - "3-61I5"
  - "3-61I6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 1 — Introduction to Matter, Energy, and Direct Current (NAVEDTRA 14173)"
  - "U.S. Navy NEETS Module 5 — Introduction to Generators and Motors (NAVEDTRA 14177)"

---

Evaluating a reserve battery bank under real shipboard loads requires moving beyond the resting cell voltages covered in [Batteries-1]({{< relref "/element-3/kt-60-batteries-1.md" >}}). In practice, technicians budget total runtime in watt-hours across combined transmitter, receiver, and radar loads—a core requirement of GMDSS reserve planning in [Power Sources]({{< relref "/element-1/kt-20-power-sources.md" >}})—and account for the battery's **internal series resistance ($R_{\text{int}}$)** using [Ohm's Law]({{< relref "/element-3/kt-09-ohms-law-1.md" >}}) to determine exact circuit current.

## Energy Budgeting in Watt-Hours

When equipment power consumption is stated in **Watts ($P_{\text{total}}$)** and the battery is rated in **Volts ($V$)** and **Ampere-Hours ($\text{Ah}$)**, runtime follows directly from **Watt-Hours ($\text{Wh} = V \times \text{Ah}$)**:

$$\text{Runtime (hours)} = \frac{\text{Battery Energy (Wh)}}{\text{Total Load Power (W)}} = \frac{V_{\text{battery}} \times \text{Ah}}{P_{\text{total}}}$$

*(Note: Dividing total watts by battery voltage to obtain current $I = P_{\text{total}} / V$ and then computing $\text{Ah} / I$ produces the identical result.)*

Two worked scenarios illustrate how to sum active loads and convert decimal hours into hours and minutes:

* **Decimal-hours scenario (12.6 V, 55 Ah battery feeding a 325 W transmitter + 50 W receiver):** Total load is $325 + 50 = 375\text{ W}$ drawn from $12.6 \times 55 = 693\text{ Wh}$ of stored energy, giving $t = 693 / 375 = 1.848\text{ hours} \approx \mathbf{1.8\text{ hours}}$ {{< q "3-61I1" >}}.
* **Hours-and-minutes scenario (12.6 V, 50 Ah battery feeding a 315 W radar + 50 W radio):** Total load is $315 + 50 = 365\text{ W}$ drawn from $12.6 \times 50 = 630\text{ Wh}$, yielding $t = 630 / 365 = 1.726\text{ hours}$. Converting only the decimal fraction to minutes ($0.726 \times 60 = 43.6\text{ min}$) truncates to whole minutes as **1 hour 43 minutes** {{< q "3-61I3" >}} *(rounds to 1 h 44 min)*.

The same energy-budget ratio applies across every shipboard combination—rising load power or shrinking Ah capacity lowers available runtime proportionally:

| Battery Bank | Stored Energy ($\text{Wh}$) | Combined Load ($\text{W}$) | Runtime | Pool Ref |
| :--- | :---: | :---: | :--- | --- |
| $12.6\text{ V},\ 55\text{ Ah}$ | $693\text{ Wh}$ | $325 + 50 = 375\text{ W}$ | $\approx 1.8\text{ hours}$ | {{< q "3-61I1" >}} |
| $12.6\text{ V},\ 50\text{ Ah}$ | $630\text{ Wh}$ | $315 + 50 = 365\text{ W}$ | $1.726\text{ h}$ (1 hr 43 min trunc.) | {{< q "3-61I3" >}} |
| $12\text{ V},\ 50\text{ Ah}$ | $600\text{ Wh}$ | $75 + 325 = 400\text{ W}$ | $1.5\text{ hours}$ ($1\frac{1}{2}\text{ h}$) | {{< q "3-61I4" >}} |
| $12.6\text{ V},\ 8\text{ Ah}$ | $100.8\text{ Wh}$ | $50 + 300 = 350\text{ W}$ | $0.288\text{ h}$ ($\approx 0.3\text{ h}$ / 17 min) | {{< q "3-61I6" >}} |

## Real Batteries Under Load: Internal Resistance ($R_{\text{int}}$)

Watt-hour math predicts *how long* a healthy bank can supply power, yet aging or discharged batteries also suffer growing voltage sag whenever a heavy load keys down. Electrically, every chemical battery behaves as an ideal voltage source ($E_{\text{open-circuit}}$) in series with a small **internal resistance ($R_{\text{int}}$)** caused by electrolyte and plate resistance. Total series circuit resistance is therefore $R_{\text{total}} = R_{\text{int}} + R_{\text{load}}$, giving:

$$I = \frac{E}{R_{\text{int}} + R_{\text{load}}}$$

Even a tiny internal resistance noticeably trims current from its ideal value. Consider a $6\text{ V}$ battery with $R_{\text{int}} = 0.01\ \Omega$ feeding a $3\text{ W}$, $6\text{ V}$ lamp: the lamp's operating resistance is $R_{\text{lamp}} = E^2 / P = 36 / 3 = 12\ \Omega$, so total series resistance becomes $12.01\ \Omega$ and actual current drops just below the ideal $0.500\text{ A}$ to $I = 6 / 12.01 = 0.49958\text{ A}$, truncated in the pool to **0.4995 amps** {{< q "3-61I2" >}} *(rounds to `0.4996 A`)*.

As plates age or sulfate and $R_{\text{int}}$ climbs into the ohm range, load current drops dramatically—especially across parallel loads. First combine any parallel branches before adding $R_{\text{int}}$ in series: for a $6\text{ V}$ battery with $R_{\text{int}} = 1.2\ \Omega$ feeding two $12\ \Omega$ bulbs in parallel, the load reduces to $R_{\text{load}} = 12 / 2 = 6.0\ \Omega$. Adding $1.2\ \Omega$ gives $R_{\text{total}} = 7.2\ \Omega$, and Ohm's Law yields $I = 6 / 7.2 = 0.8333\text{ A} \approx \mathbf{0.83\text{ amps}}$ {{< q "3-61I5" >}}.

{{< diagram src="diagrams/e3-kt61/battery-runtime-and-internal-r.svg" caption="Battery runtime budget formula with all four runtime scenarios and internal resistance equivalent circuit (3-61I1–3-61I6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| 12.6 V / 55 Ah runtime | Sum loads ($375\text{ W}$); $693\text{ Wh} / 375\text{ W} \approx 1.8\text{ h}$ | {{< q "3-61I1" >}} |
| Small $R_{\text{int}}$ lamp load | $6 / (12 + 0.01) \approx 0.4995\text{ A}$ (just under $0.5\text{ A}$) | {{< q "3-61I2" >}} |
| Decimal-to-minute runtime | Multiply fractional hours by 60: $1.726\text{ h} \approx 1\text{ h } 43\text{ min}$ | {{< q "3-61I3" >}} |
| 12 V / 50 Ah runtime | $600\text{ Wh} / 400\text{ W} = 1.5\text{ h}$ | {{< q "3-61I4" >}} |
| Parallel load with $R_{\text{int}}$ | Reduce $12 \parallel 12 = 6\ \Omega$, then $6 / (6 + 1.2) \approx 0.83\text{ A}$ | {{< q "3-61I5" >}} |
| Small 12.6 V / 8 Ah bank | $100.8\text{ Wh} / 350\text{ W} \approx 0.3\text{ h}$ ($\approx 17\text{ min}$) | {{< q "3-61I6" >}} |

{{< pool-quiz >}}
