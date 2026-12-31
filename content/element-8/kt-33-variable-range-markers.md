---
title: "Variable Range Markers"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 33
weight: 33
status: "draft"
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

## Overview & Shipboard Context

Fixed range rings spaced every 2 miles tell you an approaching freighter sits somewhere *between* 4 and 6 nautical miles away—too rough when navigating a fog-bound shipping channel! Every commercial marine radar gives the navigator a **Variable Range Marker (VRM)**: a single, continuously expandable dashed circle that the officer dials outward until it touches the exact inner leading edge of any target blip, instantly reading precise target distance (like `4.73 NM`) on a digital readout!

---

## VRM Function, Signal Path, Hardware Controls, and Calibration

Master all six Element 8 VRM essentials cleanly:

1. **What the VRM Displays (`8-33D6`):** Unlike fixed range markers (which paint multiple evenly spaced circles across the whole screen), **the VRM system develops a single adjustable range ring** {{< q "8-33D6" >}}.
2. **Primary Navigational Purpose (`8-33D2`):** By expanding or shrinking that single ring continuously onto an approaching ship's leading edge, **its job is to accurately measure the distance to a moving target** {{< q "8-33D2" >}}.
3. **Where the VRM Signal Connects (`8-33D1`):** Because the VRM ring paints visually right on top of the radar screen alongside target echoes and fixed range rings, **the generated VRM pulse routes into the video amplifier input** {{< q "8-33D1" >}}.
4. **Front-Panel Operator Control (`8-33D4`):** On traditional commercial radar consoles, twisting the VRM knob smoothly varies a precision DC control voltage (or rotary encoder value) controlling the delay timing before the single ring pulse fires: **operators normally dial the VRM knob using a variable resistor (potentiometer)** {{< q "8-33D4" >}}.
5. **Digital Timing Hardware — Shift Register (`8-33D5`):** In digital radar displays, generating a precise adjustable delay pulse and driving the VRM digital range counter/readout relies heavily on sequential digital clocking logic: **the shift register is a key building block inside the VRM timing chain** {{< q "8-33D5" >}} *(notice the distractors—resolver, interference rejection, and STC—all belong to completely unrelated radar sections!)*.
6. **Field Calibration Procedure (`8-33D3`):** Because the fixed range rings are derived directly from a rock-steady crystal-controlled timer/oscillator, technicians use those fixed range rings as an on-screen ruler to verify and calibrate the VRM's zero-offset and full-scale span! Specifically, **the variable range marker is usually adjusted for accuracy by aligning the minimum and maximum ranges with the matching fixed range ring** {{< q "8-33D3" >}} (expanding the VRM down to the innermost fixed ring to set zero/minimum trim, then expanding it out to the outermost fixed ring to set maximum/span trim—ensuring dead-on linearity from bow to horizon!).

{{< diagram src="diagrams/e8-kt33/variable-range-marker-vrm.svg" caption="Variable Range Marker (VRM) PPI display showing one adjustable dashed ring touching a moving target, calibrated against fixed rings, with potentiometer → shift register → video amplifier chain (8-33D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **VRM Calibration Rule (`8-33D3`):** Align **BOTH** the **minimum and maximum ranges** with the matching **fixed range ring** (not just max alone, not just min alone, and not with an external frequency counter!).
- **VRM Key Component (`8-33D5`):** **Shift register** (eliminates resolver, interference rejection, and STC immediately!).
- **VRM Panel Control (`8-33D4`):** **Variable resistor** (potentiometer).

{{< pool-quiz >}}
