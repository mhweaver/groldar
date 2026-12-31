---
title: "Power, Pulse Width, PRR"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 4
weight: 4
status: "draft"
summary: "Duty cycle, peak power, average power, and equal-area pulse geometry linking pulse width and PRF to transmitter ratings."
questions:
  - "8-4A1"
  - "8-4A2"
  - "8-4A3"
  - "8-4A4"
  - "8-4A5"
  - "8-4A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain pulse radar duty-cycle & power math)"
---

## Overview & Shipboard Context

Every single one of the six questions in Key Topic 4 revolves around one elegant pair of equations linking **Duty Cycle (DC)**, **Pulse Width (PW)**, **Pulse Repetition Frequency (PRF)** (or **Pulse Repetition Interval, PRI**), **Peak Power ($P_{\text{peak}}$)**, and **Average Power ($P_{\text{avg}}$)**. On the bench, this math lets a technician convert an average-reading RF calorimeter or bolometer power meter reading (say $18\text{ W}$ average) straight into true magnetron peak pulse output ($20\text{ kW}$ peak) to verify whether an aging magnetron still meets factory specifications!

---

## The Two Universal Pulse-Power Equations

**Duty Cycle** is simply the dimensionless fraction of time the radar transmitter is actively radiating ("ON time divided by total cycle time"):

$$\text{Duty Cycle} = \frac{\text{PW}}{\text{PRI}} = \text{PW} \times \text{PRF}$$

Once you know the duty cycle, **Average Power** is simply Peak Power multiplied by Duty Cycle—and conversely, **Peak Power** is Average Power divided by Duty Cycle:

$$P_{\text{avg}} = P_{\text{peak}} \times \text{Duty Cycle} = P_{\text{peak}} \times \text{PW} \times \text{PRF}$$

$$P_{\text{peak}} = \frac{P_{\text{avg}}}{\text{Duty Cycle}} = \frac{P_{\text{avg}}}{\text{PW} \times \text{PRF}}$$

**Awesome Unit-Cancellation Shortcut:** Notice that if **Peak Power is in Kilowatts ($10^3$)**, **Pulse Width is in Microseconds ($10^{-6}$)**, and **PRF is in Hertz**:
$$\text{kW} \times \mu\text{s} \times \text{Hz} = 10^3 \times 10^{-6} = 10^{-3}\text{ W} \implies \text{just divide by } 1{,}000\text{ to get Watts!}$$
*(Or convert $P_{\text{peak}}$ straight to Watts and multiply by $\mu\text{s} \times 10^{-6}$!)*

---

## All Six Worked Exam Problems

1. **PRF = $400\text{ Hz}$, PW = $1\ \mu\text{s}$, $P_{\text{peak}} = 100\text{ kW}$ → Find $P_{\text{avg}}$ (`8-4A1`):**
   $$\text{Duty Cycle} = 400\text{ Hz} \times (1 \times 10^{-6}\text{ s}) = 0.0004$$
   $$P_{\text{avg}} = 100{,}000\text{ W} \times 0.0004 = \mathbf{40\text{ watts}}$$ {{< q "8-4A1" >}}

2. **PRF = $1{,}000\text{ Hz}$, PW = $0.5\ \mu\text{s}$ (extra info: $150\text{ kW}$, $75\text{ m}$ min range) → Find Duty Cycle (`8-4A2`):**
   $$\text{Duty Cycle} = 1{,}000\text{ Hz} \times (0.5 \times 10^{-6}\text{ s}) = \mathbf{0.0005}$$ {{< q "8-4A2" >}}
   *(Notice peak power and minimum range are extra realistic details—only PW and PRF set duty cycle!)*

3. **PW = $0.5\ \mu\text{s}$, $P_{\text{peak}} = 100\text{ kW}$, transmitted every $\text{PRI} = 1{,}600\ \mu\text{s}$ (`8-4A3`):**
   First compute Duty Cycle directly from $\text{PW} / \text{PRI}$ (the $\mu\text{s}$ units cancel immediately!):
   $$\text{Duty Cycle} = \frac{0.5\ \mu\text{s}}{1{,}600\ \mu\text{s}} = 0.0003125 \quad (= 0.03125\%, \text{ NOT } 3.125\%!)$$
   Now compute Average Power:
   $$P_{\text{avg}} = 100{,}000\text{ W} \times 0.0003125 = \mathbf{31.25\text{ watts}}$$ {{< q "8-4A3" >}}
   *(Bonus check on the other distractors: $\text{PRF} = 1 / 1{,}600\ \mu\text{s} = 625\text{ Hz}$, not 3,200; unambiguous max range $= 1{,}600 \times 150\text{ m} = 240\text{ km}$, not 480 km!)*

4. **PRF = $900\text{ Hz}$, PW = $0.5\ \mu\text{s}$, $P_{\text{peak}} = 15\text{ kW}$ → Find $P_{\text{avg}}$ (`8-4A4`):**
   $$\text{Duty Cycle} = 900 \times (0.5 \times 10^{-6}) = 0.00045$$
   $$P_{\text{avg}} = 15{,}000\text{ W} \times 0.00045 = \mathbf{6.75\text{ watts}}$$ {{< q "8-4A4" >}}

5. **PRF = $1{,}000\text{ Hz}$, PW = $1\ \mu\text{s}$, $P_{\text{peak}} = 100\text{ kW}$ → Find $P_{\text{avg}}$ (`8-4A5`):**
   $$\text{Duty Cycle} = 1{,}000 \times (1 \times 10^{-6}) = 0.001$$
   $$P_{\text{avg}} = 100{,}000\text{ W} \times 0.001 = \mathbf{100\text{ watts}}$$ {{< q "8-4A5" >}}

6. **Solving Backward for Peak Power: PW = $1.0\ \mu\text{s}$, PRF = $900\text{ Hz}$, $P_{\text{avg}} = 18\text{ W}$ (`8-4A6`):**
   $$\text{Duty Cycle} = 900 \times (1.0 \times 10^{-6}) = 0.0009$$
   $$P_{\text{peak}} = \frac{18\text{ W}}{0.0009} = 20{,}000\text{ W} = \mathbf{20\text{ kilowatts}}$$ {{< q "8-4A6" >}}

{{< diagram src="diagrams/e8-kt04/duty-cycle-and-average-power.svg" caption="Equal-area pulse geometry showing why a tall narrow 100 kW pulse of 1 µs width at 400 Hz PRF yields a 0.0004 duty cycle and 40 W average power (8-4A1–8-4A6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Decimal vs. Percent Trap (`8-4A3`):** Duty cycle $0.5 / 1600 = 0.0003125$, which is **$0.03125\%$** (NOT $3.125\%$ — distractor D is off by 100×!). Always check $P_{\text{avg}} = \mathbf{31.25\text{ watts}}$!
- **Keep Zeroes Exact (`8-4A2`, `8-4A6`):** $1{,}000 \times 0.5 \times 10^{-6} = \mathbf{0.0005}$ (three zeroes after the decimal!). And $18 / 0.0009 = 20{,}000\text{ W} = \mathbf{20\text{ kW}}$ (not 200 kW!).

{{< pool-quiz >}}
