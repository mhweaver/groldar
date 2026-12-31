---
title: "Pulse Width - Pulse Repetition Rates"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 6
weight: 6
status: "draft"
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

## Overview & Shipboard Context

Key Topic 6 finishes the timing fundamentals of Subelement A by connecting **Pulse Repetition Frequency (PRF)** and **Pulse Repetition Interval (PRI)** as exact reciprocals, drilling duty-cycle arithmetic, reinforcing the inverse relationship between **pulse width** and **pulse repetition rate**, and flagging one of the trickiest questions in the entire Element 8 pool—how to maximize echo energy off **small/weak targets**!

---

## PRF and PRI: Exact Reciprocals

* **PRF (or PRR):** Pulses per second (Hz) — in marine radar terminology, **PRR identifies the pulse rate of the magnetron** {{< q "8-6A3" >}}.
* **PRI (Pulse Repetition Interval, also called PRT — Pulse Repetition Time):** The exact elapsed time from the start of one transmit pulse to the start of the very next transmit pulse (in seconds or microseconds):

$$\text{PRI} = \frac{1}{\text{PRF}}, \qquad \text{PRF} = \frac{1}{\text{PRI}}$$

### Worked PRI & Duty Cycle Problems

1. **PRF = $2{,}500\text{ Hz}$ → Find PRI in Microseconds (`8-6A1`):**
   $$\text{PRI} = \frac{1}{2{,}500\text{ Hz}} = 0.0004\text{ seconds} = \mathbf{400\text{ microseconds}}$$ {{< q "8-6A1" >}}

2. **PRF = $2{,}000\text{ Hz}$ → Find PRI in Seconds (`8-6A2`):**
   $$\text{PRI} = \frac{1}{2{,}000\text{ Hz}} = \mathbf{0.0005\text{ seconds}}$$ {{< q "8-6A2" >}}
   *(Count decimal places carefully: $1 / 2{,}000 = 0.5 \times 10^{-3} = 0.0005\text{ s}$ — three zeroes after the decimal point!)*

3. **PRF = $2{,}000\text{ Hz}$ and PW = $0.05\ \mu\text{s}$ → Find Duty Cycle (`8-6A4`):**
   $$\text{Duty Cycle} = 2{,}000\text{ Hz} \times (0.05 \times 10^{-6}\text{ s}) = 100 \times 10^{-6} = \mathbf{0.0001}$$ {{< q "8-6A4" >}}

---

## Inverse PW/PRR Pairing & Detecting Small Targets

### 1. Inverse Relationship Between PRR and Pulse Width (`8-6A6`)
As you learned when stepping across marine radar range scales, keeping magnetron average heat load safe and giving distant echoes time to return means wider pulses must fire *less* frequently, while narrow harbor pulses can fire rapidly. Thus, **the relationship between pulse repetition rate and pulse width is a lower PRR with a wider pulse width** {{< q "8-6A6" >}}.

### 2. Detecting Small Targets (`8-6A5`) — Critical Element 8 Exam Watch-Out!
Wait—slow down and read `8-6A5` twice! Students often confuse **range resolution** (telling two nearby targets *apart* using a short/narrow pulse) with **target detection** (bouncing enough total RF energy off a tiny, weak-reflecting target—like a wooden fishing skiff or small fiberglass buoy—so its faint return echo rises above receiver noise!).

Remember total energy in a single radar pulse equals $E_{\text{pulse}} = P_{\text{peak}} \times \text{PW}$: a **longer pulse width** combined with **high output power** puts dramatically more total microwave energy onto a tiny target, producing a stronger, brighter return blip on the screen!

Accordingly, **maximizing echo return from small, weak targets calls for pairing a longer pulse width with higher output power** {{< q "8-6A5" >}}! *(Note the sharp contrast: **short/narrow pulses** optimize close-in **minimum range** and **range resolution** [`8-5A3`, `8-5A4`], whereas **long pulse width with high output power** maximizes total pulse energy to **detect small/weak targets** [`8-6A5`]!)*

{{< diagram src="diagrams/e8-kt06/prf-pri-duty-and-small-targets.svg" caption="PRF-to-PRI reciprocal conversions and duty cycle math (8-6A1–8-6A4), inverse PW/PRR pairing (8-6A6), and long-pulse high-power detection of small targets (8-6A5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **`8-6A5` Trap Alert!** Do *not* reflexively pick Choice A (*"Short pulses transmitted at a fast rate"*) for `8-6A5`! Short pulses separate *two* close targets (resolution), whereas **detecting small targets** requires maximum pulse energy: **Choice C — Using a long pulse width with high output power**!
- **Count Zeroes Carefully (`8-6A1`, `8-6A2`, `8-6A4`):** $1/2500 = \mathbf{400\ \mu\text{s}}$; $1/2000 = \mathbf{0.0005\text{ s}}$; $2000 \times 0.05\ \mu\text{s} = \mathbf{0.0001}$.

{{< pool-quiz >}}
