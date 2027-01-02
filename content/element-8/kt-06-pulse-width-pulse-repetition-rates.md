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

Pulse timing parameters govern both how far a marine radar can look without range ambiguity and how much energy reaches a target on each sweep. **Pulse Repetition Frequency (PRF)** and **Pulse Repetition Interval (PRI)** form an exact reciprocal pair that ties directly into the duty-cycle calculations in [Power, Pulse Width, PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}) and the range-scale limits in [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}). Pairing pulse repetition rate with pulse width also dictates the practical trade-off between separating closely spaced objects and detecting small, weak targets.

## PRF and PRI: Exact Reciprocals

* **PRF (or PRR):** Pulses per second (Hz). In marine radar terminology, **PRR identifies the pulse rate of the magnetron** {{< q "8-6A3" >}}.
* **PRI (Pulse Repetition Interval, also called PRT — Pulse Repetition Time):** The elapsed time from the start of one transmit pulse to the start of the next transmit pulse (in seconds or microseconds):

$$\text{PRI} = \frac{1}{\text{PRF}}, \qquad \text{PRF} = \frac{1}{\text{PRI}}$$

### Worked PRI & Duty Cycle Problems

1. **PRF = $2{,}500\text{ Hz}$ — Find PRI in microseconds:**
   $$\text{PRI} = \frac{1}{2{,}500\text{ Hz}} = 0.0004\text{ seconds} = \mathbf{400\text{ microseconds}}$$ {{< q "8-6A1" >}}

2. **PRF = $2{,}000\text{ Hz}$ — Find PRI in seconds:**
   $$\text{PRI} = \frac{1}{2{,}000\text{ Hz}} = \mathbf{0.0005\text{ seconds}}$$ {{< q "8-6A2" >}}
   *(Count decimal places carefully: $1 / 2{,}000 = 0.5 \times 10^{-3} = 0.0005\text{ s}$, three zeroes after the decimal point.)*

3. **PRF = $2{,}000\text{ Hz}$ and PW = $0.05\ \mu\text{s}$ — Find Duty Cycle:**
   $$\text{Duty Cycle} = 2{,}000\text{ Hz} \times (0.05 \times 10^{-6}\text{ s}) = 100 \times 10^{-6} = \mathbf{0.0001}$$ {{< q "8-6A4" >}}

## Inverse PW/PRR Pairing & Detecting Small Targets

### Inverse Relationship Between PRR and Pulse Width
When stepping across marine radar range scales, keeping magnetron average heat load within limits and giving distant echoes time to return means wider pulses must fire *less* frequently, whereas narrow harbor pulses can fire rapidly. Thus, **pulse repetition rate and pulse width follow an inverse relationship: a lower PRR is paired with a wider pulse width** {{< q "8-6A6" >}}.

### Detecting Small Targets vs. Range Resolution
It is important to distinguish **range resolution** (separating two nearby targets using a short, narrow pulse) from **weak-target detection** (reflecting enough total RF energy off a small object—such as a wooden skiff or fiberglass buoy—for its echo to rise above receiver noise).

Because total energy in a single radar pulse equals $E_{\text{pulse}} = P_{\text{peak}} \times \text{PW}$, a **longer pulse width** combined with **high output power** puts substantially more microwave energy onto a small reflector, producing a stronger return on the display. Consequently, **detecting small, weak-reflecting targets requires using a long pulse width with high output power** {{< q "8-6A5" >}}, in contrast to the short, narrow pulses used to optimize minimum range and close-in resolution in [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}).

{{< diagram src="diagrams/e8-kt06/prf-pri-duty-and-small-targets.svg" caption="PRF-to-PRI reciprocal conversions and duty cycle math (8-6A1–8-6A4), inverse PW/PRR pairing (8-6A6), and long-pulse high-power detection of small targets (8-6A5)." >}}

## Quick Exam Checkpoints

- **Small-Target Detection vs. Range Resolution:** Short, narrow pulses at a fast rate optimize close-in resolution and minimum range, whereas **small, weak targets require a long pulse width with high output power** to maximize echo energy {{< q "8-6A5" >}}.
- **Reciprocal PRF/PRI and Duty-Cycle Zeroes:** Track decimal places carefully: $1 / 2{,}500\text{ Hz} = \mathbf{400\ \mu\text{s}}$ {{< q "8-6A1" >}}, $1 / 2{,}000\text{ Hz} = \mathbf{0.0005\text{ s}}$ {{< q "8-6A2" >}}, and $2{,}000\text{ Hz} \times 0.05\ \mu\text{s} = \mathbf{0.0001}$ {{< q "8-6A4" >}}.
- **PRR Definition and PW Pairing:** **PRR** refers to the **pulse rate of the magnetron** {{< q "8-6A3" >}}, and a **lower PRR pairs with a wider pulse width** {{< q "8-6A6" >}}.

{{< pool-quiz >}}
