---
title: "Variable Range Markers"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 33
weight: 33
status: "fact-checked"
summary: "Single adjustable dashed VRM ring controlled by a panel potentiometer and digital shift register, fed to the video amplifier and calibrated against fixed rings."
questions:
  - "8-33D1"
  - "8-33D2"
  - "8-33D3"
  - "8-33D4"
  - "8-33D5"
  - "8-33D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

While [Fixed Range Markers]({{< relref "/element-8/kt-32-fixed-range-markers.md" >}}) provide discrete concentric reference rings, restricted-water navigation often requires a continuous measurement to a specific target. Every commercial marine radar therefore includes a **Variable Range Marker (VRM)**—a single expandable dashed circle that the watch officer adjusts until it touches the inner leading edge of a target echo, providing an immediate distance readout.

## User Operation & Signal Path

Unlike fixed range markers, which paint multiple evenly spaced concentric rings across the screen, the VRM system generates a **single adjustable ring** {{< q "8-33D6" >}}. Expanding or contracting that dashed circle until it touches the **inner leading edge** of an echo—rather than the center or trailing edge, which stretch outward with pulse width and beamwidth—lets the watch officer measure the distance to a **moving target** {{< q "8-33D2" >}} with far greater precision than estimating between fixed rings. Because the VRM appears directly on the indicator alongside echoes and fixed range rings, its marker pulse feeds the **video amplifier** input {{< q "8-33D1" >}}.

## Delay Generation & Calibration

To move that single ring smoothly in range, conventional radar consoles vary the delay before the ring pulse fires using a front-panel **variable resistor (potentiometer)** {{< q "8-33D4" >}} *(newer consoles use a digital rotary encoder feeding a presettable counter)*. Inside the timing electronics, sequential digital clocking—typically built around a **shift register** {{< q "8-33D5" >}} clocked from the timer's range reference—steps a pulse through a selectable number of stages to produce the adjustable delay and update the numerical range readout simultaneously.

Because the [fixed range rings]({{< relref "/element-8/kt-32-fixed-range-markers.md" >}}) derive from the radar's crystal-controlled timer, technicians use them as the on-screen yardstick for setting both zero offset and full-scale span. Calibrating the VRM means aligning both its **minimum and maximum ranges** with the matching fixed range ring {{< q "8-33D3" >}}. Drift in that underlying range-ring oscillator skews both fixed rings and charted landmark readings—a fault traced further in [Equipment Faults-2]({{< relref "/element-8/kt-45-equipment-faults-2.md" >}}).

{{< diagram src="diagrams/e8-kt33/variable-range-marker-vrm.svg" caption="Variable Range Marker (VRM) PPI display showing one adjustable dashed ring touching a moving target, calibrated against fixed rings, with potentiometer → shift register → video amplifier chain (8-33D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Signal routing | VRM pulse feeds the video amplifier input | {{< q "8-33D1" >}} |
| Navigational purpose | Measures distance to a moving target | {{< q "8-33D2" >}} |
| Calibration procedure | Align minimum and maximum ranges with matching fixed range rings | {{< q "8-33D3" >}} |
| Front-panel control | Variable resistor (potentiometer) sets ring delay | {{< q "8-33D4" >}} |
| Digital timing block | Shift register generates delay and readout timing | {{< q "8-33D5" >}} |
| Ring presentation | Produces a single adjustable dashed ring | {{< q "8-33D6" >}} |

{{< pool-quiz >}}
