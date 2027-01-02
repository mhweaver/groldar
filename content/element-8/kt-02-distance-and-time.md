---
title: "Distance and Time"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 2
weight: 2
status: "fact-checked"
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
   *(Note that the metric constant is **150 meters** per microsecond—roughly $164\text{ yards}$—rather than 150 yards or 300 yards.)*

## Worked Distance and Time Problems

Verify in each problem whether the wave travels **one way** ($\times 6.17\ \mu\text{s/NM}$) or **out and back** ($\times 12.34\ \mu\text{s/NM}$).

### One-Way Travel: 3 Nautical Miles
Consider a **one-way propagation** path of **3 nautical miles** {{< q "8-2A1" >}}. Because the signal does *not* travel to a target and reflect back, multiply by the one-way constant ($6.17\ \mu\text{s/NM}$) rather than the round-trip RADAR mile ($12.34\ \mu\text{s/NM}$, which would give $37.0\ \mu\text{s}$):
$$t = 3\text{ NM} \times 6.17\ \mu\text{s/NM} = \mathbf{18.51\text{ microseconds}}$$

### Round-Trip Echo: Target 5 Miles Away
For a target **5 nautical miles** away, the pulse travels 5 NM out and 5 NM back ($12.34\ \mu\text{s/NM}$):
$$t = 5\text{ NM} \times 12.34\ \mu\text{s/NM} = \mathbf{61.7\text{ microseconds}}$$ {{< q "8-2A4" >}}

### Round-Trip Echo: Target 10 Nautical Miles Away
For a target **10 nautical miles** away, the complete two-way transit time is:
$$t = 10\text{ NM} \times 12.34\ \mu\text{s/NM} = \mathbf{123.4\text{ microseconds}}$$ {{< q "8-2A5" >}}

### Solving Backward for Distance: 308.5 Microseconds Round-Trip
Given a **308.5 µs** round-trip echo delay, divide by the round-trip RADAR mile constant ($12.34\ \mu\text{s/NM}$) to compute target distance in nautical miles:
$$\text{Range} = \frac{308.5\ \mu\text{s}}{12.34\ \mu\text{s/NM}} = \mathbf{25\text{ nautical miles}}$$ {{< q "8-2A6" >}}

{{< diagram src="diagrams/e8-kt02/radar-distance-time-constants.svg" caption="Comparison of one-way radio travel (6.17 µs/NM, 8-2A1) versus two-way round-trip RADAR mile echo timing (12.34 µs/NM and metric 150 m/µs, 8-2A2–8-2A6)." >}}

## Quick Exam Checkpoints

- **One-Way vs. Round-Trip Paths:** Pure one-way radio transit over 3 nautical miles takes $3 \times 6.17 = \mathbf{18.51\ \mu\text{s}}$ (not $37.0\ \mu\text{s}$) {{< q "8-2A1" >}}, whereas a round-trip RADAR mile is **$12.34\ \mu\text{s/NM}$** {{< q "8-2A2" >}}.
- **Meters vs. Yards:** The metric RADAR range constant is **150 meters per microsecond** (not 150 yards or 300 yards) {{< q "8-2A3" >}}.
- **Echo Delay and Range Checks:** Multiply round-trip miles by $12.34\ \mu\text{s/NM}$ ($5\text{ NM} = \mathbf{61.7\ \mu\text{s}}$ {{< q "8-2A4" >}}; $10\text{ NM} = \mathbf{123.4\ \mu\text{s}}$ {{< q "8-2A5" >}}) and divide round-trip microseconds by $12.34\ \mu\text{s/NM}$ ($308.5\ \mu\text{s} = \mathbf{25\text{ NM}}$ {{< q "8-2A6" >}}).

{{< pool-quiz >}}
