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

1. **Scope of ARPA / CAS:** ARPA is strictly a tracking and decision-support aid; it does *not* steer the vessel automatically around hazards. Specifically, **ARPA/CAS** refers to the device that **acquires and tracks targets displayed on the radar indicator's CRT** {{< q "8-36D2" >}}.
2. **Target Vectors:** Once ARPA locks onto a moving contact, it projects a straight line from that echo showing predicted motion over a selected look-ahead interval (such as 6, 12, or 15 minutes). A **vector** is the line on the display indicating a target's position, with **speed shown by the length of the line and course shown by the direction of the line** {{< q "8-36D4" >}}.
3. **CPA (Closest Point of Approach):** Combining own ship's motion with each tracked target's vector, the ARPA processor continuously computes how near every vessel will pass if no ship maneuvers. **CPA** refers to the **closest point a ship or target will approach own ship** {{< q "8-36D6" >}}; when a target's CPA falls below the watch officer's safety threshold, the system triggers a collision-avoidance alarm.
4. **Trial Maneuver Mode:** Before executing an evasive rudder or throttle command in heavy traffic, the watch officer can enter a *proposed* heading or speed into **Trial Mode**. The computer temporarily projects how every tracked target's relative vector and CPA would change under that maneuver, allowing the **results of proposed maneuvers to be assessed** {{< q "8-36D5" >}} before committing the helm.

## Bridge Sensor Inputs and Speed-Log Failure Diagnostics

- **Required Navigation Sensors vs. Excluded Inputs:** As also noted in [RADAR Equipment]({{< relref "/element-3/kt-94-radar-equipment.md" >}}), an ARPA collision-avoidance processor relies on three navigation feeds:
  - Own ship's position from a **navigation satellite receiver (GPS)**;
  - Own ship's **gyrocompass heading** (as covered in [EBL, Azimuth and True Bearing]({{< relref "/element-8/kt-34-ebl-azimuth-and-true-bearing.md" >}}));
  - Own ship's **speed from a Doppler or electromagnetic speed log**.
  
  By contrast, **own ship's wind velocity from an anemometer** is *not* an input to a collision-avoidance computer {{< q "8-36D3" >}}.
- **Diagnosing a Failed Speed Log:** If the ship's speed readout on the ARPA console can still be entered *manually* by the operator but stops updating automatically when vessel speed changes, the speed log interface has dropped offline. Unlike a compass failure (which triggers `GYRO OUT`), a missing speed-log input displays **`"LOG OUT"`** on the ARPA indicator {{< q "8-36D1" >}}.

{{< diagram src="diagrams/e8-kt36/arpa-vectors-cpa-and-trial-mode.svg" caption="ARPA / CAS bridge display illustrating target vectors (length = speed, direction = course), CPA, trial maneuver mode, valid GPS/gyro/Doppler speed-log inputs with LOG OUT alarm, and excluded wind anemometer (8-36D1–D6)." >}}

## Quick Exam Checkpoints

- **ARPA / CAS Definition:** Acquires and tracks targets displayed on the radar indicator's CRT; it does *not* automatically steer the vessel around hazards.
- **Vectors and CPA:** Vector **length** represents target **speed** and **direction** represents **course**; **CPA** is the closest point a target will approach own ship.
- **Trial Mode:** Allows **results of proposed maneuvers to be assessed** before altering course or speed (distinct from past-position trail dots).
- **Sensor Inputs and `"LOG OUT"`:** ARPA uses GPS position, gyrocompass heading, and Doppler speed log, *not* a wind **anemometer**. Failure of automatic speed-log updates triggers the **`"LOG OUT"`** alarm.

{{< pool-quiz >}}
