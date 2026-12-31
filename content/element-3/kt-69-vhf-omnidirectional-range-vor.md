---
title: "VHF Omnidirectional Range (VOR)"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 69
weight: 69
status: "draft"
summary: "VOR azimuth navigation using phase difference between a 30 Hz FM reference and a rotating AM variable signal referenced to Magnetic North."
questions:
  - "3-69K1"
  - "3-69K2"
  - "3-69K3"
  - "3-69K4"
  - "3-69K5"
  - "3-69K6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

While DME tells a pilot *how far* they are from a ground navigation station, **VOR (Very-High-Frequency Omnidirectional Range)** tells them *which compass direction (azimuth)* they sit from the station! For decades, VOR stations have formed the backbone of Victor airways across North America—providing crystal-clear, static-free VHF bearing guidance through an ingenious phase-comparison trick modeled on a lighthouse with two synchronized lights.

---

## The Lighthouse Analogy & Core Phase-Difference Operating Principle

Imagine a lighthouse with two lights:
1. An **omnidirectional strobe** that flashes simultaneously in all $360^\circ$ directions exactly **30 times per second** whenever the rotating beam passes **Magnetic North ($360^\circ$)**—this represents the VOR's **30 Hz FM Reference Phase signal** (modulated onto a 9,960 Hz subcarrier so its phase is identical at every compass point around the station!).
2. A **directional rotating spotlight** sweeping smoothly clockwise around the horizon at **30 revolutions per second** ($1{,}800\text{ RPM}$)—this represents the VOR's **30 Hz AM Variable Phase signal** (produced electronically by an antenna array whose cardioid pattern rotates at 30 Hz!).

Because both signals oscillate at the exact same $30\text{ Hz}$ rate, an aircraft's VOR receiver simply measures the **phase difference (in degrees)** between the two $30\text{ Hz}$ AC sine waves:
- Due **Magnetic North ($360^\circ / 0^\circ$)**: Both signals arrive **in phase ($0^\circ$ difference)**!
- Due **Magnetic East ($090^\circ$)**: Variable signal lags reference by **$90^\circ$**!
- Due **Magnetic South ($180^\circ$)**: Variable signal lags reference by **$180^\circ$**!
- Due **Magnetic West ($270^\circ$)**: Variable signal lags reference by **$270^\circ$**!

Check every official FCC Element 3 VOR fact packed into that single elegance:
1. **Underlying Operating Principle:** **The main underlying operating principle of the VOR aircraft navigational system is that a phase difference between two AC voltages may be used to determine an aircraft's azimuth position in relation to a selected VOR station** {{< q "3-69K6" >}} (azimuth = compass direction, NOT distance!).
2. **Rotation Rate:** **The rate that the transmitted VOR variable signal rotates is equivalent to 30 revolutions per second** {{< q "3-69K2" >}} *(watch out for `1800`, which is revolutions per **minute**, NOT per second!)*.
3. **Zero-Phase Synchronization Alignment:** **The amplitude-modulated variable phase signal and the frequency-modulated reference phase signal of a VOR station are synchronized so that both signals are in phase with each other at 360 degrees North, magnetic bearing position of the VOR station** {{< q "3-69K5" >}}.

---

## Magnetic North, Radials, and VHF Frequency Range

* **Magnetic North Alignment:** Because aircraft cockpit compasses and runway numbers align with Earth's magnetic field, VOR bearings and courses are referenced strictly to **Magnetic north** {{< q "3-69K1" >}} (never true North Pole).
* **Radials:** Picture 360 compass lines fanning *outward* like bicycle spokes from the center of the ground station—each outgoing line along a specific magnetic bearing is a **radial** {{< q "3-69K4" >}}. (For example, an aircraft sitting due east of a VOR is on the `090° radial`, regardless of which direction the airplane's nose happens to be pointing!)
* **Frequency Range:** **The frequency range of ground-based VOR stations is 108.00 MHz to 117.95 MHz** {{< q "3-69K3" >}}. *(Precision detail: Within the lower slice $108.00\text{–}111.95\text{ MHz}$, **even tenths** like `108.2`, `108.4`, `110.6 MHz` are assigned to VORs, while **odd tenths** like `108.1`, `108.3`, `111.95 MHz` are reserved for ILS Localizers; from $112.00\text{–}117.95\text{ MHz}$, all channels are VORs!)*

{{< diagram src="diagrams/e3-kt69/vor-phase-radials.svg" caption="VOR compass rose showing 30 RPS rotating variable signal and cardinal phase differences relative to Magnetic North (3-69K1–3-69K6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **30 rev/sec vs. 1800 RPM (`3-69K2`):** Read the units! The question asks for revolutions per **second** $\implies$ **`30`** (NOT `1800`, which is per *minute*!).
- **Magnetic North vs. True North (`3-69K1`, `3-69K5`):** VOR is ALWAYS aligned to **Magnetic north** (**360 degrees North, magnetic bearing position**), never true north!
- **Azimuth vs. Distance (`3-69K6`):** Choices C and D look nearly identical—VOR determines **azimuth position** (direction), whereas DME determines *distance*!
- **MHz vs. kHz (`3-69K3`):** VOR is **VHF** (**108.00 MHz to 117.95 MHz**)—watch out for Choice A's sneaky `kHz` units!

{{< pool-quiz >}}
