---
title: "Power, Pulse Width, PRR"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 4
weight: 4
status: "fact-checked"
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

Pulse-radar power calculations link transmitter timing directly to magnetron thermal and RF output limits. Extending the duty-cycle trade-offs introduced in [Range, Pulse Width & Repetition Rate]({{< relref "/element-3/kt-92-range-pulse-width-repetition-rate.md" >}}), one pair of equations relates **Duty Cycle**, **Pulse Width (PW)**, **Pulse Repetition Frequency (PRF)** (or **Pulse Repetition Interval, PRI**), **Peak Power ($P_{\text{peak}}$)**, and **Average Power ($P_{\text{avg}}$)**. On the bench, this relationship lets a technician convert an average-reading RF calorimeter or power-meter measurement (such as $18\text{ W}$) into true magnetron peak pulse output ($20\text{ kW}$) to verify whether an aging magnetron still meets factory specifications.

## The Two Universal Pulse-Power Equations

**Duty Cycle** is the dimensionless fraction of time the radar transmitter is actively radiating ("ON time divided by total cycle time"):

$$\text{Duty Cycle} = \frac{\text{PW}}{\text{PRI}} = \text{PW} \times \text{PRF}$$

Once duty cycle is known, **Average Power** is Peak Power multiplied by Duty Cycle—and conversely, **Peak Power** is Average Power divided by Duty Cycle:

$$P_{\text{avg}} = P_{\text{peak}} \times \text{Duty Cycle} = P_{\text{peak}} \times \text{PW} \times \text{PRF}$$

$$P_{\text{peak}} = \frac{P_{\text{avg}}}{\text{Duty Cycle}} = \frac{P_{\text{avg}}}{\text{PW} \times \text{PRF}}$$

**Unit-Cancellation Shortcut:** When **Peak Power is in kilowatts ($10^3$)**, **Pulse Width is in microseconds ($10^{-6}$)**, and **PRF is in Hertz**:
$$\text{kW} \times \mu\text{s} \times \text{Hz} = 10^3 \times 10^{-6} = 10^{-3}\text{ W} \implies \text{divide by } 1{,}000\text{ to obtain Watts}$$
*(Alternatively, convert $P_{\text{peak}}$ directly to Watts and multiply by $\mu\text{s} \times 10^{-6}$.)*

## Worked Duty-Cycle and Power Problems

1. **PRF = $400\text{ Hz}$, PW = $1\ \mu\text{s}$, $P_{\text{peak}} = 100\text{ kW}$ → Find $P_{\text{avg}}$:**
   $$\text{Duty Cycle} = 400\text{ Hz} \times (1 \times 10^{-6}\text{ s}) = 0.0004$$
   $$P_{\text{avg}} = 100{,}000\text{ W} \times 0.0004 = \mathbf{40\text{ watts}}$$ {{< q "8-4A1" >}}

2. **PRF = $1{,}000\text{ Hz}$, PW = $0.5\ \mu\text{s}$ (with $150\text{ kW}$ peak power and $75\text{ m}$ min range) → Find Duty Cycle:**
   $$\text{Duty Cycle} = 1{,}000\text{ Hz} \times (0.5 \times 10^{-6}\text{ s}) = \mathbf{0.0005}$$ {{< q "8-4A2" >}}
   *(Peak power and minimum range are extraneous operating details here—only PW and PRF determine duty cycle.)*

3. **PW = $0.5\ \mu\text{s}$, $P_{\text{peak}} = 100\text{ kW}$, transmitted every $\text{PRI} = 1{,}600\ \mu\text{s}$ → Find Duty Cycle and $P_{\text{avg}}$:**
   First compute Duty Cycle directly from $\text{PW} / \text{PRI}$ (the $\mu\text{s}$ units cancel):
   $$\text{Duty Cycle} = \frac{0.5\ \mu\text{s}}{1{,}600\ \mu\text{s}} = 0.0003125 \quad (= 0.03125\%, \text{ not } 3.125\%)$$
   Then compute Average Power:
   $$P_{\text{avg}} = 100{,}000\text{ W} \times 0.0003125 = \mathbf{31.25\text{ watts}}$$ {{< q "8-4A3" >}}
   *(Checking the other system parameters confirms $\text{PRF} = 1 / 1{,}600\ \mu\text{s} = 625\text{ Hz}$ and unambiguous maximum range $= 1{,}600 \times 150\text{ m} = 240\text{ km}$.)*

4. **PRF = $900\text{ Hz}$, PW = $0.5\ \mu\text{s}$, $P_{\text{peak}} = 15\text{ kW}$ → Find $P_{\text{avg}}$:**
   $$\text{Duty Cycle} = 900 \times (0.5 \times 10^{-6}) = 0.00045$$
   $$P_{\text{avg}} = 15{,}000\text{ W} \times 0.00045 = \mathbf{6.75\text{ watts}}$$ {{< q "8-4A4" >}}

5. **PRF = $1{,}000\text{ Hz}$, PW = $1\ \mu\text{s}$, $P_{\text{peak}} = 100\text{ kW}$ → Find $P_{\text{avg}}$:**
   $$\text{Duty Cycle} = 1{,}000 \times (1 \times 10^{-6}) = 0.001$$
   $$P_{\text{avg}} = 100{,}000\text{ W} \times 0.001 = \mathbf{100\text{ watts}}$$ {{< q "8-4A5" >}}

6. **Solving Backward for Peak Power: PW = $1.0\ \mu\text{s}$, PRF = $900\text{ Hz}$, $P_{\text{avg}} = 18\text{ W}$:**
   $$\text{Duty Cycle} = 900 \times (1.0 \times 10^{-6}) = 0.0009$$
   $$P_{\text{peak}} = \frac{18\text{ W}}{0.0009} = 20{,}000\text{ W} = \mathbf{20\text{ kilowatts}}$$ {{< q "8-4A6" >}}

Those same timing quantities—pulse width and PRF—also govern how close and how far a radar can detect targets unambiguously, covered in [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}).

{{< diagram src="diagrams/e8-kt04/duty-cycle-and-average-power.svg" caption="Equal-area pulse geometry showing why a tall narrow 100 kW pulse of 1 µs width at 400 Hz PRF yields a 0.0004 duty cycle and 40 W average power (8-4A1–8-4A6)." >}}

## Quick Exam Checkpoints

- **Decimal vs. Percent Conversion:** Duty cycle $0.5 / 1{,}600 = 0.0003125$ equals **$0.03125\%$** (not $3.125\%$), giving $P_{\text{avg}} = \mathbf{31.25\text{ watts}}$ at $100\text{ kW}$ peak {{< q "8-4A3" >}}.
- **Keeping Powers of Ten Exact:** $1{,}000 \times 0.5 \times 10^{-6} = \mathbf{0.0005}$ (three zeroes after the decimal) {{< q "8-4A2" >}}; $400 \times 1\ \mu\text{s} \times 100\text{ kW} = \mathbf{40\text{ W}}$ {{< q "8-4A1" >}}; $900 \times 0.5\ \mu\text{s} \times 15\text{ kW} = \mathbf{6.75\text{ W}}$ {{< q "8-4A4" >}}; $1{,}000 \times 1\ \mu\text{s} \times 100\text{ kW} = \mathbf{100\text{ W}}$ {{< q "8-4A5" >}}; and $18 / 0.0009 = 20{,}000\text{ W} = \mathbf{20\text{ kW}}$ {{< q "8-4A6" >}}.

{{< pool-quiz >}}
