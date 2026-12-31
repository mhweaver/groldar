---
title: "Range, Pulse Width & Repetition Rate"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 92
weight: 92
status: "draft"
summary: "Marine RADAR range-scale pairing rules relating short, medium, and long range to pulse width and pulse repetition rate."
questions:
  - "3-92O1"
  - "3-92O2"
  - "3-92O3"
  - "3-92O4"
  - "3-92O5"
  - "3-92O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar range-resolution & unambiguous-range physics)"
---

## Overview & Commercial Radio Context

When a bridge officer twists the marine radar's **Range Scale** knob from a tight $1.5\text{-mile}$ harbor view out to a sweeping $48\text{-mile}$ offshore search, the radar does not merely zoom the display—it automatically switches both its **Pulse Width (PW)** and its **Pulse Repetition Rate (PRR / pps)**! Every single one of the six questions in Key Topic 92 flows directly from one unforgettable physics trade-off: **short ranges demand narrow, rapid pulses**, while **long ranges demand wide, slow pulses**.

---

## The Core Trade-Off: Why Pulse Width and PRR Move in Opposite Directions

### 1. Short Ranges (Harbors & River Channels) → NARROW Pulse Width & FAST Repetition Rate
At close range (0.25 to 3 miles), a ship must distinguish two channel buoys sitting mere yards apart and detect a tiny tugboat right off the bow:
- **Narrow Pulse Width (e.g., $0.05\ \mu\text{s}$):** Gives razor-sharp **range resolution** (two targets separated by half a pulse length appear cleanly separate rather than blurring into one blob!) and a tiny **minimum range** (the transmitter turns off fast enough to hear close-in echoes!).
- **Fast Pulse Repetition Rate (e.g., $2{,}000\text{ pps}$):** Because nearby echoes return in just a few microseconds, the radar does not need to wait long between pulses—firing rapidly puts dozens of microwave "hits" onto every small buoy during each antenna sweep, painting a bright, solid, reliable echo!

Accordingly, **at short ranges you should use a narrow pulse width and fast repetition rates** {{< q "3-92O5" >}}.

### 2. Long Ranges (Open Ocean Search) → WIDE Pulse Width & SLOW Repetition Rate
At long range (24 to 48+ miles), returning microwave echoes weaken dramatically with the **fourth power of distance ($1/R^4$)**, and take hundreds of microseconds to make the round trip ($48\text{ NM} \times 12.346\ \mu\text{s/NM} \approx 593\ \mu\text{s}$!):
- **Wide Pulse Width (e.g., $1.0\ \mu\text{s}$):** Pumps $20\times$ more total RF energy per burst onto distant coastlines and freighters (raising average power without exceeding magnetron peak limits) so faint echoes pop cleanly above receiver noise!
- **Slow Pulse Repetition Rate (e.g., $500\text{ pps}$):** Gives a long $2{,}000\ \mu\text{s}$ ($2\text{ ms}$) quiet listening window between bursts so distant echoes return cleanly *before* the next pulse fires (preventing confusing "second-time-around" ghost echoes!)—and keeps magnetron average duty cycle safely inside thermal limits!

Accordingly, **at long ranges you should use a wide pulse width and slow repetition rates** {{< q "3-92O4" >}}.

---

## The Three Standard Marine Radar Range-Scale Tiers

Notice how cleanly every numerical exam question in Key Topic 92 maps straight onto three textbook marine radar range tiers (all sitting right inside the `0.05–1.0 µs` PW and `500–2,000 pps` PRR envelopes from Key Topic 90!):

| Range Tier | Exam Range Setting(s) | Optimal Pulse Width (PW) | Optimal PRR (pps) | Key Characteristics |
| :--- | :--- | :---: | :---: | :--- |
| **Short Range** | **1.5 mile** {{< q "3-92O6" >}} | **$0.05\ \mu\text{s}$** (Narrow) | **$2{,}000\text{ pps}$** (Fast) | Sharp close-in resolution, short min range, bright harbor buoys |
| **Medium Range** | **6 mile** {{< q "3-92O2" >}} | **$0.25\ \mu\text{s}$** (Medium) | **$1{,}000\text{ pps}$** (Medium) | Balanced coastal cruising resolution & detection |
| **Long Range** | **25 mile** {{< q "3-92O3" >}} & **48 mile** {{< q "3-92O1" >}} | **$1.0\ \mu\text{s}$** (Wide) | **$500\text{ pps}$** (Slow) | Max energy on distant targets & long unambiguous listening window |

Check each individual exam scenario directly:
- **1.5-mile range setting:** **$0.05\ \mu\text{s}$ PW and 2,000 pps** {{< q "3-92O6" >}}.
- **6-mile range setting:** **$0.25\ \mu\text{s}$ PW and 1,000 pps** {{< q "3-92O2" >}}.
- **25-mile range setting (target 25 miles away):** **$1.0\ \mu\text{s}$ PW and 500 pps** {{< q "3-92O3" >}}.
- **48-mile range setting:** **$1.0\ \mu\text{s}$ PW and 500 pps** {{< q "3-92O1" >}}.

*(Duty Cycle Sanity Check: Notice that keeping PW and PRR moving in opposite directions keeps the magnetron's duty cycle safe! Look at the numbers: $0.05\ \mu\text{s} \times 2{,}000 = 0.0001$; $0.25\ \mu\text{s} \times 1{,}000 = 0.00025$; $1.0\ \mu\text{s} \times 500 = 0.0005$—whereas a distractor like `1.0 µs at 2,000 pps` or `2.5 µs at 2,500 pps` would overheat the magnetron AND fire a new pulse before distant echoes return!)*

{{< diagram src="diagrams/e3-kt92/radar-range-pw-prr-ladder.svg" caption="Marine RADAR range-scale pairing ladder: short range (0.05 µs, 2,000 pps), medium (0.25 µs, 1,000 pps), and long (1.0 µs, 500 pps) (3-92O1–3-92O6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **PW and PRR Always Move OPPOSITE Each Other (`3-92O4`, `3-92O5`):** Never pair "wide + fast" or "narrow + slow"!
  - **Long range** = **Wide** PW + **Slow** PRR (`1.0 µs / 500 pps` for both **25 mi** and **48 mi**!).
  - **Short range** = **Narrow** PW + **Fast** PRR (`0.05 µs / 2,000 pps` for **1.5 mi**!).
  - **Medium range** (**6 mi**) = right in the middle (`0.25 µs / 1,000 pps`).

{{< pool-quiz >}}
