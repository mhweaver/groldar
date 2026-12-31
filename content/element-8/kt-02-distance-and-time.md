---
title: "Distance and Time"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 2
weight: 2
status: "draft"
summary: "One-way (6.17 µs/NM) vs. round-trip RADAR mile (12.34 µs/NM) propagation constants, metric 150 m/µs ranging, and echo-delay calculations."
questions:
  - "8-2A1"
  - "8-2A2"
  - "8-2A3"
  - "8-2A4"
  - "8-2A5"
  - "8-2A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain electromagnetic ranging constants)"
---

## Overview & Shipboard Context

Every distance plotted on a marine radar PPI screen is fundamentally a **microsecond stopwatch measurement**. Because microwave radar pulses travel through the lower atmosphere at practically the exact speed of light ($c = 300{,}000{,}000\text{ m/s} = 300\text{ meters}/\mu\text{s}$), converting elapsed echo time into nautical miles or meters requires just two precision constants—and careful attention to whether a question asks for **one-way radio travel** or a **two-way (out-and-back) radar echo**!

---

## One-Way Radio Travel vs. Two-Way (Round-Trip) RADAR Mile

Let's derive both numbers cleanly from the international nautical mile ($1\text{ NM} = 1{,}852\text{ meters}$) and the speed of light ($300\text{ meters per microsecond}$):

1. **One-Way Travel Time per Nautical Mile:**
   $$t_{\text{one-way}} = \frac{1{,}852\text{ m}}{300\text{ m}/\mu\text{s}} = \mathbf{6.17\ \mu\text{s/NM}}$$
2. **Round-Trip "RADAR Mile" (Out to Target AND Back to Antenna):**
   $$1\text{ RADAR Mile} = 2 \times 6.17\ \mu\text{s} = \mathbf{12.34\ \mu\text{s/NM}}$$ {{< q "8-2A2" >}}
3. **Metric Round-Trip RADAR Range Constant (`150 meters per microsecond`):**
   A radio wave travels $300\text{ meters}$ one way in $1\ \mu\text{s}$. Because a radar pulse must travel **out AND back**, in $1\ \mu\text{s}$ of round-trip echo time the target sits half that total path distance away:
   $$\text{RADAR Range Constant (Metric)} = \frac{300\text{ m}/\mu\text{s}}{2} = \mathbf{150\text{ meters per microsecond}}$$ {{< q "8-2A3" >}}
   *(Watch out for Choice B `150 yards per microsecond`! $300\text{ meters}/2 = 150\text{ METERS}$, which is roughly $164\text{ yards}$—always choose **150 meters per microsecond**!)*

---

## All Four Worked Distance & Time Exam Problems

Read every single stem carefully to verify whether the wave is traveling **one way** (`× 6.17 µs/NM`) or **out and back** (`× 12.34 µs/NM`)!

### 1. One-Way Travel: 3 Nautical Miles (`8-2A1`) — Classic Reading Trap!
Consider a **one-way propagation** problem covering **3 nautical miles** {{< q "8-2A1" >}}:
Notice it does **NOT** say "travel to a target 3 miles away and return"—it simply asks how long a radio wave takes to travel **3 nautical miles one way**!
$$t = 3\text{ NM} \times 6.17\ \mu\text{s/NM} = \mathbf{18.51\text{ microseconds}}$$ {{< q "8-2A1" >}}
*(Notice distractor `37.0 microseconds` is the round-trip time $3 \times 12.34$—always catch whether the question mentions a returning echo!)*

### 2. Round-Trip Echo: Target 5 Miles Away (`8-2A4`)
For a target **5 nautical miles** away, find the total **echo return time**:
Here the wave goes out 5 NM and returns 5 NM (round trip = $12.34\ \mu\text{s/NM}$):
$$t = 5\text{ NM} \times 12.34\ \mu\text{s/NM} = \mathbf{61.7\text{ microseconds}}$$ {{< q "8-2A4" >}}

### 3. Round-Trip Echo: Target 10 Nautical Miles Away (`8-2A5`)
For a target **10 nautical miles** away, find the complete **two-way pulse transit time**:
$$t = 10\text{ NM} \times 12.34\ \mu\text{s/NM} = \mathbf{123.4\text{ microseconds}}$$ {{< q "8-2A5" >}}

### 4. Solving Backward for Distance: 308.5 Microseconds Round-Trip (`8-2A6`)
Given a **308.5 µs** round-trip echo delay, compute the target distance in nautical miles:
Divide round-trip echo time by $12.34\ \mu\text{s/NM}$:
$$\text{Range} = \frac{308.5\ \mu\text{s}}{12.34\ \mu\text{s/NM}} = \mathbf{25\text{ nautical miles}}$$ {{< q "8-2A6" >}}

{{< diagram src="diagrams/e8-kt02/radar-distance-time-constants.svg" caption="Comparison of one-way radio travel (6.17 µs/NM, 8-2A1) versus two-way round-trip RADAR mile echo timing (12.34 µs/NM and metric 150 m/µs, 8-2A2–8-2A6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **One-Way Trap in `8-2A1`:** Read carefully! Pure radio-wave transit over 3 nautical miles = **one-way** ($3 \times 6.17 = \mathbf{18.51\ \mu\text{s}}$), NOT round-trip ($37.0\ \mu\text{s}$)!
- **Meters vs. Yards (`8-2A3`):** RADAR range is measured by **150 meters per microsecond** (NOT 150 yards or 300 yards!).
- **Decimal Point Check (`8-2A5`):** $10\text{ NM} \times 12.34 = \mathbf{123.4\ \mu\text{s}}$ (watch out for `12.34` and `1.234` distractors!).

{{< pool-quiz >}}
