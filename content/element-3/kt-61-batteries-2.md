---
title: "Batteries-2"
element: 3
subelement: "I"
subelement_title: "Power Sources"
key_topic: 61
weight: 61
status: "draft"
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
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

Every question in Key Topic 61 is a crisp, practical DC battery calculation drawn straight from shipboard radio rooms and emergency power planning. Four questions calculate **how many hours a reserve battery bank can power marine radios and ship radar** given total load watts, battery voltage, and ampere-hour rating; the other two calculate **exact load current when a battery's own internal resistance ($R_{\text{int}}$) is included in the circuit**. Master just two compact formulas and all six problems take seconds!

---

## Part 1: Calculating Battery Runtime From Wattage Loads

When equipment power consumption is stated in **Watts ($P_{\text{total}}$)** and the battery is rated in **Volts ($V$)** and **Ampere-Hours ($\text{Ah}$)**, you can solve runtime cleanly in one step using **Watt-Hours ($\text{Wh} = V \times \text{Ah}$)**:

$$\text{Runtime (hours)} = \frac{\text{Battery Energy (Wh)}}{\text{Total Load Power (W)}} = \frac{V_{\text{battery}} \times \text{Ah}}{P_{\text{total}}}$$

*(Equivalently, divide total watts by battery voltage to find total amps $I = P_{\text{total}} / V$, then divide $\text{Ah} / I$—both methods give the exact same answer!)*

Let's work all four Element 3 marine emergency runtime scenarios step-by-step:

### 1. Emergency Transmitter (325 W) + Receiver (50 W) on 12.6 V, 55 Ah Battery (`3-61I1`)
- Total load power: $P_{\text{total}} = 325\text{ W} + 50\text{ W} = 375\text{ W}$
- Battery energy: $12.6\text{ V} \times 55\text{ Ah} = 693\text{ Wh}$
- Runtime:
  $$t = \frac{693\text{ Wh}}{375\text{ W}} = 1.848\text{ hours} \approx \mathbf{1.8\text{ hours}}$$ {{< q "3-61I1" >}}

### 2. Ship RADAR (315 W) + Radio (50 W) on 12.6 V, 50 Ah Battery (`3-61I3`)
- Total load power: $P_{\text{total}} = 315\text{ W} + 50\text{ W} = 365\text{ W}$
- Battery energy: $12.6\text{ V} \times 50\text{ Ah} = 630\text{ Wh}$
- Runtime in hours:
  $$t = \frac{630\text{ Wh}}{365\text{ W}} = 1.726\text{ hours}$$
- Convert the decimal fraction ($0.726\text{ hr}$) to minutes: $0.726 \times 60 = 43.6\text{ minutes}$ $\implies$ **1 hour 43 minutes** {{< q "3-61I3" >}}.

### 3. Marine Receiver (75 W) + Transmitter (325 W) on 12 V, 50 Ah Battery (`3-61I4`)
- Total load power: $P_{\text{total}} = 75\text{ W} + 325\text{ W} = 400\text{ W}$
- Battery energy: $12\text{ V} \times 50\text{ Ah} = 600\text{ Wh}$
- Runtime:
  $$t = \frac{600\text{ Wh}}{400\text{ W}} = 1.5\text{ hours} = \mathbf{1\frac{1}{2}\text{ hours}}$$ {{< q "3-61I4" >}}

### 4. Receiver (50 W) + RADAR (300 W) on Small 12.6 V, 8 Ah Battery (`3-61I6`)
- Total load power: $P_{\text{total}} = 50\text{ W} + 300\text{ W} = 350\text{ W}$
- Battery energy: $12.6\text{ V} \times 8\text{ Ah} = 100.8\text{ Wh}$
- Runtime:
  $$t = \frac{100.8\text{ Wh}}{350\text{ W}} = 0.288\text{ hours} \approx \mathbf{0.3\text{ hours}}$$
- Convert to minutes: $0.288 \times 60 = 17.3\text{ minutes}$ $\implies$ **17 minutes or 0.3 hours** {{< q "3-61I6" >}}. *(Notice how $100.8$ appears as Choice A to trap anyone who computes Watt-Hours and forgets to divide by $350\text{ W}$!)*

---

## Part 2: Current Flow Including Battery Internal Resistance ($R_{\text{int}}$)

Every real chemical battery can be modeled as an ideal voltage source ($E_{\text{open-circuit}}$) wired in **series** with a tiny **internal resistance ($R_{\text{int}}$)** representing electrolyte and plate resistance (which grows larger as a battery ages or discharges). Total series circuit resistance is therefore $R_{\text{total}} = R_{\text{int}} + R_{\text{load}}$, and Ohm's Law gives:

$$I = \frac{E}{R_{\text{int}} + R_{\text{load}}}$$

### 1. 6 V Battery ($R_{\text{int}} = 0.01\ \Omega$) Feeding a 3-Watt, 6-Volt Lamp (`3-61I2`)
1. First find the lamp's operating resistance from its rated wattage and voltage ($R = E^2 / P$):
   $$R_{\text{lamp}} = \frac{6^2}{3\text{ W}} = \frac{36}{3} = 12\ \Omega$$
2. Add the battery's $0.01\ \Omega$ internal resistance in series:
   $$R_{\text{total}} = 12\ \Omega + 0.01\ \Omega = 12.01\ \Omega$$
3. Compute exact current:
   $$I = \frac{6\text{ V}}{12.01\ \Omega} = 0.49958\text{ A} \approx \mathbf{0.4995\text{ amps}}$$ {{< q "3-61I2" >}}
   *(Quick sanity check: An ideal battery with $R_{\text{int}} = 0$ would push exactly $3\text{ W} / 6\text{ V} = 0.5000\text{ A}$. Adding a tiny $0.01\ \Omega$ internal resistance trims current just barely below $0.5000\text{ A}$—instantly pointing to **`0.4995 amps`**!)*

### 2. 6 V Battery ($R_{\text{int}} = 1.2\ \Omega$) Feeding Two 12-Ohm Bulbs in Parallel (`3-61I5`)
1. Combine the two $12\ \Omega$ parallel bulbs first:
   $$R_{\text{load}} = \frac{12\ \Omega}{2} = 6.0\ \Omega$$
2. Add the battery's $1.2\ \Omega$ internal resistance in series with the parallel load:
   $$R_{\text{total}} = 6.0\ \Omega + 1.2\ \Omega = 7.2\ \Omega$$
3. Apply Ohm's Law:
   $$I = \frac{6\text{ V}}{7.2\ \Omega} = 0.8333\text{ A} \approx \mathbf{0.83\text{ amps}}$$ {{< q "3-61I5" >}}

{{< diagram src="diagrams/e3-kt61/battery-runtime-and-internal-r.svg" caption="Battery runtime budget formula with all four exam scenarios and internal resistance equivalent circuit (3-61I1–3-61I6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Converting Decimal Hours to Minutes (`3-61I3`, `3-61I6`):** Multiply only the *decimal* part by **60** ($0.726 \times 60 = 43.6\text{ min}$; $0.288 \times 60 = 17.3\text{ min}$)—never read `1.73 hours` as "1 hour 73 minutes"!
- **Don't Forget to Sum BOTH Loads (`3-61I1`, `I3`, `I4`, `I6`):** Always add the receiver watts AND the transmitter/radar watts before dividing!
- **Parallel Bulbs First, Then Series $R_{\text{int}}$ (`3-61I5`):** $12\ \Omega \parallel 12\ \Omega = 6\ \Omega$, then $+ 1.2\ \Omega = 7.2\ \Omega \implies 6 / 7.2 = \mathbf{0.83\text{ A}}$ (forgetting parallel reduction gives $6 / 25.2 = 0.24\text{ A}$; forgetting $R_{\text{int}}$ gives $1.0\text{ A}$—distractor C!).

{{< pool-quiz >}}
