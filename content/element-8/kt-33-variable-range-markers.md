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

## VRM Function, Signal Path, Hardware Controls, and Calibration

1. **Single adjustable ring:** Unlike fixed range markers, which display multiple evenly spaced concentric rings across the screen, the VRM system develops a **single adjustable range ring** {{< q "8-33D6" >}}.
2. **Primary navigational purpose:** Expanding or contracting that ring onto the leading edge of an echo allows the operator to accurately **measure the distance to a moving target** {{< q "8-33D2" >}}.
3. **Video amplifier connection:** Because the VRM ring paints on the display alongside target echoes and fixed range rings, the generated VRM pulse is routed to the **video amplifier** input {{< q "8-33D1" >}}.
4. **Front-panel control:** Adjusting the VRM varies the timing delay before the ring pulse fires; on conventional radar consoles, the operator sets this delay using a **variable resistor (potentiometer)** {{< q "8-33D4" >}}.
5. **Digital timing hardware:** Generating the adjustable delay pulse and driving the digital range readout relies on sequential digital clocking, making the **shift register** a key circuit block used in the VRM system {{< q "8-33D5" >}}.
6. **Calibration against fixed range rings:** Because the [fixed range rings]({{< relref "/element-8/kt-32-fixed-range-markers.md" >}}) are derived from the radar's crystal-controlled timer, technicians use them as the on-screen reference to set both zero offset and full-scale span. Specifically, the VRM is adjusted for accuracy by **aligning the minimum and maximum ranges with the matching fixed range ring** {{< q "8-33D3" >}}. (By the same dependency, drift in the underlying range-ring oscillator causes both fixed-ring calibration and charted landmark distances—such as the lighthouse range error examined in [Equipment Faults-2]({{< relref "/element-8/kt-45-equipment-faults-2.md" >}})—to read inaccurately.)

{{< diagram src="diagrams/e8-kt33/variable-range-marker-vrm.svg" caption="Variable Range Marker (VRM) PPI display showing one adjustable dashed ring touching a moving target, calibrated against fixed rings, with potentiometer → shift register → video amplifier chain (8-33D1–D6)." >}}

## Quick Exam Checkpoints

- **VRM calibration rule:** Adjust the VRM for accuracy by aligning *both* the **minimum and maximum ranges** with the matching **fixed range ring** {{< q "8-33D3" >}}.
- **Function and signal routing:** The VRM produces a **single adjustable range ring** {{< q "8-33D6" >}}, feeds the **video amplifier** {{< q "8-33D1" >}}, and measures the **distance to a moving target** {{< q "8-33D2" >}}.
- **Hardware controls:** Operators adjust the VRM with a **variable resistor (potentiometer)** {{< q "8-33D4" >}}, and digital VRM timing circuits use a **shift register** {{< q "8-33D5" >}}.

{{< pool-quiz >}}
