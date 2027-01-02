---
title: "RADAR Equipment"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 94
weight: 94
status: "fact-checked"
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

Practical radar maintenance and bridge integration bring together microwave tube handling, RF safety clearances, and collision-avoidance data processing. This chapter covers **Traveling-Wave Tube (TWT)** magnetic beam focusing, precautions against **magnetron** demagnetization, the **5.0 mW/cm²** microwave exposure ceiling, and the bridge navigation sensors required by **ARPA** (*Automatic RADAR Plotting Aid*) systems.

## Microwave Tube Care: TWT Focusing Magnets & Magnetron Precautions

### 1. Traveling-Wave Tube (TWT) Focusing Magnet
A **Traveling-Wave Tube (TWT)** is a wideband, high-gain microwave amplifier tube used in specialized radars and satellite uplinks. Inside the evacuated glass or metal envelope, a narrow beam of negatively charged electrons races down the center of a coiled wire helix, amplifying a traveling microwave signal along the way. Because like electrical charges repel each other, that tight electron beam would spread outward and strike the fragile helix wall without external confinement.

Wrapping an axial magnetic structure (permanent magnets or a solenoid) around the outside of the tube **prevents the electron beam from spreading** {{< q "3-94O1" >}}.

### 2. Protecting a Radar Magnetron From Weakening
A radar **magnetron** relies on a strong, calibrated permanent magnet to bend electrons into cycloidal orbits inside its copper anode cavities. If that permanent magnet loses strength, the magnetron shifts frequency, draws excessive cathode current, or stops oscillating altogether. Three mechanical and thermal precautions protect the magnet:
- **Keep steel or iron tools away from the magnet:** Ferrous wrenches touching or bridging the magnet poles shunt and permanently weaken its magnetic flux.
- **Do not subject it to excessive heat:** Elevated temperatures demagnetize permanent magnets.
- **Do not subject it to physical shocks and blows:** Mechanical jarring disrupts magnetic domain alignment.

By contrast, **keeping the TR (Transmit-Receive) box properly tuned** is *not* a precaution taken to ensure the magnetron is not weakened {{< q "3-94O4" >}}—tuning the TR box protects the receiver front end rather than the magnetron's permanent magnet.

## Microwave Radiation Safety Limits & Pre-Test Clearance

1. **Pre-Test Safety Check:** Concentrated microwave power from a shipboard radar antenna can cause severe thermal injury to eyes and tissue, just as with aircraft weather radar and other high-power emitters discussed in [RF Radiation Exposure]({{< relref "/element-3/kt-99-radiation-exposure.md" >}}). Before energizing any radar unit for testing, always **confirm the area ahead of the scanner is clear of personnel** {{< q "3-94O2" >}}.
2. **U.S. Microwave Exposure Limit:** Under U.S. Health Department guidelines reflected in the Element 3 pool, **exposure to microwave energy from RADAR or other electronics devices is limited to 5.0 mW/cm² (milliwatts per square centimeter)** {{< q "3-94O5" >}} *(abbreviated in the exam wording as "5.0 mW/centimeter", referring to $5.0\text{ mW/cm}^2$ power density)*.

## Bridge Collision Avoidance: ARPA RADAR & Required Sensor Inputs

Modern commercial vessels carry computer-assisted **ARPA** radar displays (explored in detail in [ARPA & CAS]({{< relref "/element-8/kt-36-arpa-cas.md" >}})) that acquire surrounding vessel echoes automatically, compute each ship's true course, speed, Closest Point of Approach (CPA), and Time to CPA (TCPA), and sound collision alarms.

* **ARPA Acronym:** In the term "ARPA RADAR," **ARPA** stands for **Automatic RADAR Plotting Aid** {{< q "3-94O3" >}}.
* **Required Bridge Sensor Inputs:** To calculate true-motion vectors and collision geometry—typically supplied over bridge [NMEA]({{< relref "/element-3/kt-89-nmea-data.md" >}}) networks—an ARPA collision-avoidance computer requires three core navigation inputs:
  1. **Gyrocompass** (own ship's true heading).
  2. **Speed indicator / speed log** (own ship's speed through water or over ground).
  3. **Navigation position receiver (GPS)** (own ship's geographic position and course over ground).
  - A ship's **anemometer** (wind-speed gauge) is *not* part of that navigation-sensor set: RADAR collision-avoidance systems utilize inputs from the gyrocompass, navigation position receiver, and speed indicator, **except the ship's anemometer** {{< q "3-94O6" >}}.

{{< diagram src="diagrams/e3-kt94/twt-arpa-and-radar-safety.svg" caption="TWT magnetic beam focusing, magnetron handling precautions, 5.0 mW/cm² microwave safety limit, and ARPA sensor inputs (3-94O1–3-94O6)." >}}

## Quick Exam Checkpoints

- **TWT Magnetic Field:** The axial focusing magnet on a Traveling-Wave Tube **prevents the electron beam from spreading**.
- **Magnetron Precautions:** Keep ferrous tools away from the magnet and avoid excessive heat or physical shocks; **keeping the TR box properly tuned** is *not* a precaution against magnetron weakening.
- **Microwave Safety:** Confirm the area ahead of the scanner is clear of personnel before energizing the radar; the U.S. microwave exposure limit is **5.0 mW/cm²** (not 0.5 or 0.05).
- **ARPA and Sensor Inputs:** **ARPA** stands for **Automatic RADAR Plotting Aid** and uses gyrocompass, navigation position receiver, and speed indicator inputs—*not* the ship's **anemometer**.

{{< pool-quiz >}}
