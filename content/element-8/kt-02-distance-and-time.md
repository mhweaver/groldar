---
title: "Distance and Time"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 2
weight: 2
status: "ai-reviewed"
summary: "One-way (6.17 µs/NM) vs. round-trip RADAR mile (12.34 µs/NM) propagation constants, metric 150 m/µs ranging, and echo-delay calculations."
questions:
  - "8-2A1"
  - "8-2A2"
  - "8-2A3"
  - "8-2A4"
  - "8-2A5"
  - "8-2A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

Every distance plotted on a marine radar PPI display is a microsecond time-of-flight measurement. Because microwave pulses propagate through the lower atmosphere at virtually the speed of light ($c = 300{,}000{,}000\text{ m/s} = 300\text{ meters}/\mu\text{s}$), converting elapsed echo time into nautical miles or meters relies on the timing constants introduced in [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}})—along with careful attention to whether a problem describes **one-way radio propagation** or a **two-way (out-and-back) radar echo**.

## One-Way Radio Travel vs. Two-Way (Round-Trip) RADAR Mile

Both constants derive directly from the international nautical mile ($1\text{ NM} = 1{,}852\text{ meters}$) and the speed of light ($300\text{ meters per microsecond}$):

1. **One-Way Travel Time per Nautical Mile:**
   $$t_{\text{one-way}} = \frac{1{,}852\text{ m}}{300\text{ m}/\mu\text{s}} = \mathbf{6.17\ \mu\text{s/NM}}$$
2. **Round-Trip "RADAR Mile" (Out to Target and Back to Antenna):**
   $$1\text{ RADAR Mile} = 2 \times 6.17\ \mu\text{s} = \mathbf{12.34\ \mu\text{s/NM}}$$ {{< q "8-2A2" >}}
3. **Metric Round-Trip RADAR Range Constant (`150 meters per microsecond`):**
   A radio wave travels $300\text{ meters}$ one way in $1\ \mu\text{s}$. Because a radar pulse must travel out to the target *and* return, $1\ \mu\text{s}$ of round-trip echo time places the target at half that total path distance:
   $$\text{RADAR Range Constant (Metric)} = \frac{300\text{ m}/\mu\text{s}}{2} = \mathbf{150\text{ meters per microsecond}}$$ {{< q "8-2A3" >}}
   *(Note: The metric constant is 150 **meters** per microsecond—roughly $164\text{ yards}$—not yards.)*

{{< diagram src="diagrams/e8-kt02/radar-distance-time-constants.svg" caption="Comparison of one-way radio travel (6.17 µs/NM, 8-2A1) versus two-way round-trip RADAR mile echo timing (12.34 µs/NM and metric 150 m/µs, 8-2A2–8-2A6)." >}}

## Worked Distance and Time Problems

Before plugging numbers into a calculator, verify whether the wave travels **one way** ($\times 6.17\ \mu\text{s/NM}$) or **out and back** ($\times 12.34\ \mu\text{s/NM}$).

### One-Way Propagation vs. Round-Trip Echo Delay
For a **one-way** path of **3 nautical miles**, the signal does not reflect off a target and return, so multiply by $6.17\ \mu\text{s/NM}$ rather than the round-trip constant ($37.0\ \mu\text{s}$ would double-count the path) {{< q "8-2A1" >}}:

$$t = 3\text{ NM} \times 6.17\ \mu\text{s/NM} = \mathbf{18.51\ \mu\text{s}}$$

For **round-trip radar echoes**, multiply target range by the **12.34 µs/NM** RADAR mile:
- At **5 NM** (5 NM out and 5 NM back) {{< q "8-2A4" >}}:
  $$t = 5\text{ NM} \times 12.34\ \mu\text{s/NM} = \mathbf{61.7\ \mu\text{s}}$$
- At **10 NM** (10 NM out and 10 NM back) {{< q "8-2A5" >}}:
  $$t = 10\text{ NM} \times 12.34\ \mu\text{s/NM} = \mathbf{123.4\ \mu\text{s}}$$

### Solving Backward From Echo Delay to Range
Given a **308.5 µs** round-trip echo delay, divide by the $12.34\ \mu\text{s/NM}$ constant to find target distance {{< q "8-2A6" >}}:

$$\text{Range} = \frac{308.5\ \mu\text{s}}{12.34\ \mu\text{s/NM}} = \mathbf{25\text{ NM}}$$

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| One-way 3 NM transit | $3 \times 6.17 = 18.51\ \mu\text{s}$ (not round-trip $37.0\ \mu\text{s}$) | {{< q "8-2A1" >}} |
| Round-trip RADAR mile | $2 \times 6.17 = 12.34\ \mu\text{s/NM}$ | {{< q "8-2A2" >}} |
| Metric range constant | $300 / 2 = 150\text{ meters/}\mu\text{s}$ (meters, not yards) | {{< q "8-2A3" >}} |
| 5 NM round-trip echo | $5 \times 12.34 = 61.7\ \mu\text{s}$ | {{< q "8-2A4" >}} |
| 10 NM round-trip echo | $10 \times 12.34 = 123.4\ \mu\text{s}$ | {{< q "8-2A5" >}} |
| 308.5 µs echo to range | $308.5 / 12.34 = 25\text{ NM}$ | {{< q "8-2A6" >}} |

{{< pool-quiz >}}
