---
title: "ARPA - CAS"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 36
weight: 36
status: "fact-checked"
summary: "Automatic Radar Plotting Aid (ARPA/CAS) target vectors, CPA, Trial Maneuver mode, GPS/gyro/speed-log inputs, LOG OUT alarm, and excluded anemometer."
questions:
  - "8-36D1"
  - "8-36D2"
  - "8-36D3"
  - "8-36D4"
  - "8-36D5"
  - "8-36D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---
In congested waterways, manually plotting dozens of surrounding vessels on a reflection plotter is slow and prone to error. An **ARPA (Automatic RADAR Plotting Aid)**—also referred to as a **CAS (Collision Avoidance System)**—automates target tracking by acquiring surrounding echoes, plotting speed and course **vectors**, calculating **Closest Point of Approach (CPA)** warnings, and simulating proposed course or speed changes in **Trial Mode**.

## ARPA Core Functions, Vectors, CPA, and Trial Maneuver Mode

ARPA/CAS is strictly a tracking and decision-support aid; it does not steer the vessel automatically around hazards. Specifically, **ARPA/CAS** acquires and tracks targets displayed on the radar indicator's CRT {{< q "8-36D2" >}}. Once locked onto a moving contact, the system projects a straight **vector** forward over a selected look-ahead interval (such as 6, 12, or 15 minutes), with line length showing target speed and line direction showing course {{< q "8-36D4" >}}. **True vectors** display each target's actual track over ground or through water (making land stationary), whereas **relative vectors** subtract own ship's motion—so a relative vector pointing directly at own ship immediately signals a collision risk.

Combining own ship's motion with each tracked vector lets the processor continuously calculate **Closest Point of Approach (CPA)**—how near a target will pass own ship if neither vessel maneuvers {{< q "8-36D6" >}}—and **Time to CPA (TCPA)**, how many minutes remain until that closest pass, triggering an alarm whenever both breach the watch officer's safety thresholds. Before ordering an evasive helm or throttle change in heavy traffic, the operator can switch into **Trial Mode** and enter a proposed course or speed so the computer temporarily projects every relative vector and CPA, letting proposed maneuvers be assessed safely beforehand {{< q "8-36D5" >}}.

## Bridge Sensor Inputs and Speed-Log Failure Diagnostics

As also noted in [RADAR Equipment]({{< relref "/element-3/kt-94-radar-equipment.md" >}}), an ARPA collision-avoidance processor relies on three navigation feeds: own ship's position from a navigation satellite receiver (GPS), own ship's gyrocompass heading (covered in [EBL, Azimuth and True Bearing]({{< relref "/element-8/kt-34-ebl-azimuth-and-true-bearing.md" >}})), and own ship's speed from a Doppler or electromagnetic speed log. Wind velocity from an **anemometer**, by contrast, is excluded from collision-avoidance calculations {{< q "8-36D3" >}}.

If the speed readout still accepts manual operator entry but stops updating automatically when vessel speed changes, the speed-log feed has dropped offline. Unlike a compass failure (which triggers `GYRO OUT`), a lost speed-log input raises the **`LOG OUT`** alarm on the ARPA indicator {{< q "8-36D1" >}}.

{{< diagram src="diagrams/e8-kt36/arpa-vectors-cpa-and-trial-mode.svg" caption="ARPA / CAS bridge display illustrating target vectors (length = speed, direction = course), CPA, trial maneuver mode, valid GPS/gyro/Doppler speed-log inputs with LOG OUT alarm, and excluded wind anemometer (8-36D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Lost speed-log input | Triggers the `LOG OUT` alarm (manual speed entry still works) | {{< q "8-36D1" >}} |
| ARPA / CAS scope | Acquires and tracks targets on the radar indicator (no auto-steering) | {{< q "8-36D2" >}} |
| Excluded sensor feed | Wind velocity from an anemometer is not an ARPA input | {{< q "8-36D3" >}} |
| Target vector meaning | Length indicates speed; direction indicates course | {{< q "8-36D4" >}} |
| Trial Maneuver Mode | Lets watch officers assess proposed maneuvers before turning | {{< q "8-36D5" >}} |
| CPA definition | Closest point a target will approach own ship | {{< q "8-36D6" >}} |

{{< pool-quiz >}}
