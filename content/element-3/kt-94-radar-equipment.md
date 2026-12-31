---
title: "RADAR Equipment"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 94
weight: 94
status: "draft"
summary: "TWT magnetic focusing, magnetron care, radar antenna safety (5.0 mW/cm² limit), and ARPA collision-avoidance inputs."
questions:
  - "3-94O1"
  - "3-94O2"
  - "3-94O3"
  - "3-94O4"
  - "3-94O5"
  - "3-94O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 11 & Module 18 (TWTs, magnetrons, radar safety — public domain)"
  - "Original engineering synthesis (public-domain ARPA marine collision avoidance & microwave safety standards)"
---

## Overview & Commercial Radio Context

Subelement O wraps up with practical radar equipment care, microwave radiation safety, and bridge collision-avoidance integration: understanding how a **Traveling-Wave Tube (TWT)** keeps its electron beam tightly focused, protecting expensive **magnetrons** from permanent demagnetization, observing strict **microwave safety clearances and 5.0 mW/cm² limits**, and knowing what **ARPA** (*Automatic RADAR Plotting Aid*) stands for and which bridge sensors feed it.

---

## Microwave Tube Care: TWT Focusing Magnets & Magnetron Precautions

### 1. Traveling-Wave Tube (TWT) Focusing Magnet (`3-94O1`)
A **Traveling-Wave Tube (TWT)** is a wideband, high-gain microwave amplifier tube used in sophisticated radars and satellite uplinks. Inside the long evacuated glass/metal tube, a narrow beam of negatively charged electrons races right down the center of a coiled wire helix, amplifying a traveling microwave signal along the way. Because like electrical charges repel each other, that tight electron beam would immediately fly apart and crash into the fragile helix wall without external confinement!

To hold the beam razor-tight from cathode to collector, engineers wrap a strong axial magnetic structure (permanent magnets or solenoid) around the outside of the tube—that field **prevents the electron beam from spreading** {{< q "3-94O1" >}}.

### 2. Protecting a Radar Magnetron From Weakening (`3-94O4`)
A radar **magnetron** relies on a strong, calibrated permanent magnet to bend electrons into cycloidal orbits inside its copper anode cavities. If that permanent magnet loses strength, the magnetron shifts frequency, draws excessive cathode current, or stops oscillating entirely! Therefore, three mechanical/thermal precautions are strict shop gospel:
- **Keep steel/iron metal tools away from the magnet** (ferrous wrenches touching or bridging the magnet poles shunt and permanently weaken its magnetic flux!).
- **Do not subject it to excessive heat** (heat demagnetizes permanent magnets!).
- **Do not subject it to physical shocks and blows** (mechanical jarring scrambles magnetic domain alignment!).

What is **NOT** a precaution for preventing magnetron weakening? **Keeping the TR (Transmit-Receive) box properly tuned is NOT a precaution taken to ensure the magnetron is not weakened** {{< q "3-94O4" >}}—tuning the TR box protects the *receiver* front end, not the magnetron's permanent magnet!

---

## Microwave Radiation Safety Limits & Pre-Test Clearance

1. **Pre-Test Safety Check (`3-94O2`):** Just like aircraft weather radar (`3-73K4`), shipboard radar antennas blast concentrated microwave power that can cook human corneas and tissue within seconds! So before energizing any radar unit for testing, **confirm the area ahead of the scanner is clear of personnel** {{< q "3-94O2" >}}.
2. **U.S. Microwave Exposure Limit (`3-94O5`):** Under classic U.S. Health Department / FCC / OSHA microwave safety guidelines (matching the 1.5–100 GHz controlled occupational MPE ceiling!), **exposure to microwave energy from RADAR or other electronics devices is limited by U.S. Health Department regulations to 5.0 mW/cm² (milliwatts per square centimeter)** {{< q "3-94O5" >}} *(Note: the official exam stem abbreviates this unit as "mW/centimeter", referring to $5.0\text{ mW/cm}^2$ power density!).*

---

## Bridge Collision Avoidance: ARPA RADAR & Required Sensor Inputs

Modern large commercial ships carry computer-assisted **ARPA** radar displays that automatically acquire dozens of surrounding vessel echoes, compute each ship's true course, speed, Closest Point of Approach (CPA), and Time to CPA (TCPA), and sound collision alarms automatically!

* **ARPA Acronym (`3-94O3`):** **In the term "ARPA RADAR," ARPA stands for Automatic RADAR Plotting Aid** {{< q "3-94O3" >}}.
* **Required Bridge Sensor Inputs — And the One Sensor NOT Needed (`3-94O6`):** To calculate true-motion vectors and collision geometry accurately, an ARPA collision avoidance computer needs three core shipboard navigation inputs:
  1. **Gyrocompass** (own ship's exact true heading).
  2. **Speed indicator / speed log** (own ship's speed through water/over ground).
  3. **Navigation position receiver (GPS)** (own ship's geographic position and course over ground).
  - What bridge weather instrument is **NOT** fed into an ARPA collision avoidance system? **The ship's anemometer (wind speed gauge)!** Thus, **RADAR collision avoidance systems utilize inputs from the gyrocompass, navigation position receiver, and speed indicator—EXCEPT your ship's anemometer** {{< q "3-94O6" >}}.

{{< diagram src="diagrams/e3-kt94/twt-arpa-and-radar-safety.svg" caption="TWT magnetic beam focusing, magnetron handling precautions, 5.0 mW/cm² microwave safety limit, and ARPA sensor inputs (3-94O1–3-94O6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Read Both "NOT / EXCEPT" Questions Carefully (`3-94O4` & `3-94O6`):**
  - `3-94O4`: Metal tools, heat, and shocks ALL weaken a magnetron; **keeping the TR properly tuned** does NOT protect the magnetron magnet!
  - `3-94O6`: Gyrocompass, nav receiver, and speed log ALL feed ARPA; an **anemometer** (wind gauge) does NOT!
- **5.0 mW/cm² Decimal Place (`3-94O5`):** Don't misplace the decimal to `0.5` or `0.05`—the U.S. microwave limit is **`5.0`**!

{{< pool-quiz >}}
