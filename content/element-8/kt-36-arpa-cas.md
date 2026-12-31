---
title: "ARPA - CAS"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 36
weight: 36
status: "draft"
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

## Overview & Shipboard Context

In busy shipping lanes like the English Channel or Singapore Strait, manually plotting 20 surrounding vessels on a grease-pencil reflection plotter is impossible. **ARPA (Automatic RADAR Plotting Aid)**—also called **CAS (Collision Avoidance System)**—automates target tracking completely: acquiring surrounding ships, drawing real-time speed/course **vectors**, alerting the watch officer to dangerous **CPA** passings, and even simulating **"what-if" evasive maneuvers** safely in **Trial Mode** before the captain touches the helm!

---

## ARPA Core Functions, Vectors, CPA, and Trial Maneuver Mode

1. **What ARPA / CAS Does (`8-36D2`):** Notice ARPA is strictly a decision-support tracking aid—it does *NOT* steer the ship automatically around hazards (reject Choice D!)! Formally, **ARPA/CAS refers to the device that acquires and tracks targets that are displayed on the RADAR indicator's CRT** {{< q "8-36D2" >}}.
2. **Target Vectors (`8-36D4`):** Once ARPA locks onto a moving vessel, it draws a straight projected line starting from that ship's blip showing where that ship will be in 6, 12, or 15 minutes: **a vector is the line on the display that indicates a target's position, with speed shown by the length of the line and course shown by the direction of the line** {{< q "8-36D4" >}} (longer vector = faster ship!).
3. **CPA — Closest Point of Approach (`8-36D6`):** Based on own ship's heading/speed and each tracked target's vector, the ARPA computer continuously calculates how close every target will pass if nobody alters course or speed: **the ARPA term CPA refers to the closest point a ship or target will approach your own ship** {{< q "8-36D6" >}} (if CPA drops below the captain's safe preset limit—say 0.5 NM—the ARPA flashes a collision alarm!).
4. **Trial Maneuver Mode (`8-36D5`):** Before ordering "Right 20 degrees rudder" in crowded fog, the watch officer can type a *proposed* new course or speed into ARPA's **Trial Mode**. The computer momentarily projects how *every* target's relative vector and CPA would shift if you made that turn—letting you verify that dodging Ship A won't steer you right into Ship B! Formally, **the purpose or function of "Trial Mode" used in most ARPA equipment is to allow results of proposed maneuvers to be assessed** {{< q "8-36D5" >}}.

---

## Bridge Sensor Inputs & Speed-Log Failure Diagnostics

* **Required Navigation Sensors vs. Non-Input (`8-36D3`):** Reinforcing Element 3 (`3-94O6`), an ARPA collision avoidance computer requires:
  - Own ship's exact position from a **navigation satellite receiver (GPS)**;
  - Own ship's **gyrocompass heading**;
  - Own ship's **speed from a Doppler/electromagnetic speed log**.
  - What sensor is **NOT** an input to a collision avoidance computer? **Own ship's wind velocity from an anemometer** {{< q "8-36D3" >}}!
* **Diagnosing a Failed Speed Log (`8-36D1`):** Suppose a ship's speed readout on the ARPA display can still be keyed in *manually* by the watch officer, yet fails to update automatically when the ship speeds up or slows down! That means the ship's **speed log** input has dropped offline (whereas a gyro failure triggers `GYRO OUT`). Therefore, **the other ARPA indicator alarm pointing to this related equipment failure is `"LOG OUT"` displayed on the ARPA indicator** {{< q "8-36D1" >}}.

{{< diagram src="diagrams/e8-kt36/arpa-vectors-cpa-and-trial-mode.svg" caption="ARPA / CAS bridge display illustrating target vectors (length = speed, direction = course), CPA, trial maneuver mode, valid GPS/gyro/Doppler speed-log inputs with LOG OUT alarm, and excluded wind anemometer (8-36D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **ARPA Tracks Targets — It Does NOT Steer the Ship (`8-36D2`):** Reject Choice D (*"automatically steer around hazards"*)—choose **Choice C (acquires and tracks targets displayed on the CRT)**.
- **`LOG OUT` vs. `GYRO OUT` (`8-36D1`):** A ship's speed sensor is called its **speed log**—so missing automatic speed updates trigger **`"LOG OUT"`**!
- **Trial Mode (`8-36D5`):** Specifically **allows results of proposed maneuvers to be assessed** (not displaying past trail dots!).

{{< pool-quiz >}}
