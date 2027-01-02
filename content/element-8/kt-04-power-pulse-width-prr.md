---
title: "Power, Pulse Width, PRR"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 4
weight: 4
status: "ai-reviewed"
summary: "Duty cycle, peak power, average power, and equal-area pulse geometry linking pulse width and PRF to transmitter ratings."
questions:
  - "8-4A1"
  - "8-4A2"
  - "8-4A3"
  - "8-4A4"
  - "8-4A5"
  - "8-4A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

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

## Progressive Duty-Cycle and Power Walkthroughs

### 1. Duty Cycle Alone (From PRF and Pulse Width)
Because duty cycle is strictly a timing ratio—fraction of each cycle spent transmitting—transmitter peak power and minimum range do not enter the calculation. With **PRF = $1{,}000\text{ Hz}$** and **PW = $0.5\ \mu\text{s}$** (regardless of $150\text{ kW}$ peak power or $75\text{ m}$ minimum range) {{< q "8-4A2" >}}:

$$\text{Duty Cycle} = 1{,}000\text{ Hz} \times (0.5 \times 10^{-6}\text{ s}) = \mathbf{0.0005}$$

### 2. Average Power From PRF, PW, and Peak Power
Once you compute duty cycle, multiply by peak power in watts. For **PRF = $400\text{ Hz}$**, **PW = $1\ \mu\text{s}$**, and **$P_{\text{peak}} = 100\text{ kW}$** {{< q "8-4A1" >}}:

$$\text{Duty Cycle} = 400\text{ Hz} \times (1 \times 10^{-6}\text{ s}) = 0.0004$$
$$P_{\text{avg}} = 100{,}000\text{ W} \times 0.0004 = \mathbf{40\text{ W}}$$

The same two-step pattern applies directly across other common marine radar ratings:

| PRF (Hz) | PW (µs) | Duty Cycle ($\text{PRF} \times \text{PW}$) | Peak Power ($P_{\text{peak}}$) | Average Power ($P_{\text{avg}}$) | Ref |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 400 | 1.0 | 0.0004 | 100 kW | **40 W** | {{< q "8-4A1" >}} |
| 900 | 0.5 | 0.00045 | 15 kW | **6.75 W** | {{< q "8-4A4" >}} |
| 1,000 | 1.0 | 0.001 | 100 kW | **100 W** | {{< q "8-4A5" >}} |

### 3. Duty Cycle and Average Power From PRI
When a timing specification gives **Pulse Repetition Interval (PRI)** instead of PRF, divide $\text{PW}$ directly by $\text{PRI}$—the microsecond units cancel cleanly. For **PW = $0.5\ \mu\text{s}$**, **PRI = $1{,}600\ \mu\text{s}$**, and **$P_{\text{peak}} = 100\text{ kW}$** {{< q "8-4A3" >}}:

$$\text{Duty Cycle} = \frac{0.5\ \mu\text{s}}{1{,}600\ \mu\text{s}} = 0.0003125 \quad (= 0.03125\%, \text{ not } 3.125\%)$$
$$P_{\text{avg}} = 100{,}000\text{ W} \times 0.0003125 = \mathbf{31.25\text{ W}}$$

*(Cross-check: $\text{PRF} = 1 / 1{,}600\ \mu\text{s} = 625\text{ Hz}$, and unambiguous maximum range $= 1{,}600 \times 150\text{ m} = 240\text{ km}$.)*

### 4. Solving Backward for Peak Power
In the shop, dividing a calorimeter's average power reading by duty cycle recovers magnetron peak output. Given **PW = $1.0\ \mu\text{s}$**, **PRF = $900\text{ Hz}$**, and **$P_{\text{avg}} = 18\text{ W}$** {{< q "8-4A6" >}}:

$$\text{Duty Cycle} = 900 \times (1.0 \times 10^{-6}) = 0.0009$$
$$P_{\text{peak}} = \frac{18\text{ W}}{0.0009} = 20{,}000\text{ W} = \mathbf{20\text{ kW}}$$

{{< diagram src="diagrams/e8-kt04/duty-cycle-and-average-power.svg" caption="Equal-area pulse geometry showing why a tall narrow 100 kW pulse of 1 µs width at 400 Hz PRF yields a 0.0004 duty cycle and 40 W average power (8-4A1–8-4A6)." >}}

Those same timing quantities—pulse width and PRF—also govern how close and how far a radar can detect targets unambiguously, covered next in [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Average power (400 Hz, 1 µs, 100 kW) | $0.0004 \times 100{,}000 = 40\text{ W}$ | {{< q "8-4A1" >}} |
| Duty cycle only (1,000 Hz, 0.5 µs) | Depends only on PW & PRF: $0.0005$ (three zeroes) | {{< q "8-4A2" >}} |
| PRI-based power (0.5 µs / 1,600 µs) | $0.0003125 = 0.03125\%$; $\times 100\text{ kW} = 31.25\text{ W}$ | {{< q "8-4A3" >}} |
| Average power (900 Hz, 0.5 µs, 15 kW) | $0.00045 \times 15{,}000 = 6.75\text{ W}$ | {{< q "8-4A4" >}} |
| Average power (1,000 Hz, 1 µs, 100 kW) | $0.001 \times 100{,}000 = 100\text{ W}$ | {{< q "8-4A5" >}} |
| Peak power from avg (1 µs, 900 Hz, 18 W) | $18 / 0.0009 = 20{,}000\text{ W} = 20\text{ kW}$ | {{< q "8-4A6" >}} |

{{< pool-quiz >}}
