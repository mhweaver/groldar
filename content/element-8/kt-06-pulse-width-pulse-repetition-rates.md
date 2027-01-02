---
title: "Pulse Width - Pulse Repetition Rates"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 6
weight: 6
status: "fact-checked"
summary: "Reciprocal PRF/PRI conversions, duty cycle calculations, inverse PW/PRR pairing, and long-pulse energy detection of small targets."
questions:
  - "8-6A1"
  - "8-6A2"
  - "8-6A3"
  - "8-6A4"
  - "8-6A5"
  - "8-6A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain radar PRI/PRF timing & target detection energy)"
---

Pulse timing links [duty-cycle power]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}) directly to [range-scale performance]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}). Working fluidly between frequency (**PRF**) and period (**PRI**) sets up the core marine radar trade-off: separating closely spaced targets versus putting enough energy onto small, weak reflectors.

## PRF and PRI: Exact Reciprocals

* **PRF (or PRR):** Pulses per second (Hz). In marine radar terminology, **PRR** identifies the **magnetron pulse rate** {{< q "8-6A3" >}}.
* **PRI (Pulse Repetition Interval, also called PRT — Pulse Repetition Time):** The elapsed time from the start of one transmit pulse to the start of the next transmit pulse (in seconds or microseconds):

$$\text{PRI} = \frac{1}{\text{PRF}}, \qquad \text{PRF} = \frac{1}{\text{PRI}}$$

### Worked PRI & Duty Cycle Problems

1. **PRF = $2{,}500\text{ Hz}$ — Find PRI in microseconds:**
   $$\text{PRI} = \frac{1}{2{,}500\text{ Hz}} = 0.0004\text{ seconds} = \mathbf{400\ \mu\text{s}}$$ {{< q "8-6A1" >}}

2. **PRF = $2{,}000\text{ Hz}$ — Find PRI in seconds:**
   $$\text{PRI} = \frac{1}{2{,}000\text{ Hz}} = \mathbf{0.0005\text{ s}}$$ {{< q "8-6A2" >}}
   *(Count decimal places carefully: $1 / 2{,}000 = 0.5 \times 10^{-3} = 0.0005\text{ s}$, three zeroes after the decimal point.)*

3. **PRF = $2{,}000\text{ Hz}$ and PW = $0.05\ \mu\text{s}$ — Find Duty Cycle:**
   $$\text{Duty Cycle} = 2{,}000\text{ Hz} \times (0.05 \times 10^{-6}\text{ s}) = 100 \times 10^{-6} = \mathbf{0.0001}$$ {{< q "8-6A4" >}}

## Inverse PW/PRR Pairing & Detecting Small Targets

### Inverse Relationship Between PRR and Pulse Width
When stepping across marine radar range scales, keeping magnetron average heat load within limits and giving distant echoes time to return means wider pulses must fire *less* frequently, whereas narrow harbor pulses can fire rapidly. Pulse repetition rate and pulse width therefore move inversely: a **lower PRR** pairs with a **wider pulse width** {{< q "8-6A6" >}}.

### Detecting Small Targets vs. Range Resolution
**Range resolution** (separating two nearby buoys with a narrow pulse) differs sharply from **weak-target detection** (bouncing enough total RF energy off a wooden skiff or fiberglass buoy so its echo rises above receiver noise).

Because total energy in one pulse equals $E_{\text{pulse}} = P_{\text{peak}} \times \text{PW}$, pairing a **long pulse width** with **high output power** puts far more microwave energy onto a small reflector {{< q "8-6A5" >}}—the exact opposite of the short, narrow harbor pulse strategy in [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}).

{{< diagram src="diagrams/e8-kt06/prf-pri-duty-and-small-targets.svg" caption="PRF-to-PRI reciprocal conversions and duty cycle math (8-6A1–8-6A4), inverse PW/PRR pairing (8-6A6), and long-pulse high-power detection of small targets (8-6A5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| PRI from 2,500 Hz | $1 / 2{,}500 = 0.0004\text{ s} = 400\ \mu\text{s}$ | {{< q "8-6A1" >}} |
| PRI from 2,000 Hz | $1 / 2{,}000 = 0.0005\text{ s}$ (three zeroes) | {{< q "8-6A2" >}} |
| PRR definition | Pulse rate of the magnetron | {{< q "8-6A3" >}} |
| Duty cycle (2,000 Hz, 0.05 µs) | $2{,}000 \times 0.05 \times 10^{-6} = 0.0001$ | {{< q "8-6A4" >}} |
| Detecting small weak targets | Long pulse width + high output power (maximizes energy) | {{< q "8-6A5" >}} |
| PW/PRR pairing | Inverse: lower PRR pairs with wider pulse width | {{< q "8-6A6" >}} |

{{< pool-quiz >}}
