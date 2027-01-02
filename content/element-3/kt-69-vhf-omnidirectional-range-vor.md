---
title: "VHF Omnidirectional Range (VOR)"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 69
weight: 69
status: "fact-checked"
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

While [DME]({{< relref "/element-3/kt-68-distance-measuring-equipment.md" >}}) tells a pilot how far an aircraft sits from a ground station, **VHF Omnidirectional Range (VOR)** provides the aircraft's compass direction (**azimuth**) relative to that station. Operating in the static-resistant VHF band, VOR stations form the backbone of civil en-route airways by encoding bearing as the phase difference between two synchronized $30\text{ Hz}$ signals.

## The Lighthouse Analogy & Core Phase-Difference Operating Principle

VOR operation can be pictured as a lighthouse equipped with two synchronized lights:

1. An **omnidirectional strobe** that flashes simultaneously in all $360^\circ$ directions **30 times per second** whenever the rotating beam passes **Magnetic North ($360^\circ$)**—representing the VOR's **30 Hz FM Reference Phase signal**, modulated onto a $9{,}960\text{ Hz}$ subcarrier so its phase is identical at every compass point around the station.
2. A **directional rotating beam** sweeping smoothly clockwise around the horizon at **30 revolutions per second** ($1{,}800\text{ RPM}$)—representing the VOR's **30 Hz AM Variable Phase signal**, produced electronically by an antenna array whose cardioid pattern rotates at $30\text{ Hz}$.

Because both signals oscillate at $30\text{ Hz}$, an aircraft's VOR receiver simply measures the **phase difference (in degrees)** between the two $30\text{ Hz}$ AC sine waves:

- Due **Magnetic North ($360^\circ / 0^\circ$)**: Both signals arrive **in phase ($0^\circ$ difference)**.
- Due **Magnetic East ($090^\circ$)**: The variable signal lags the reference by **$90^\circ$**.
- Due **Magnetic South ($180^\circ$)**: The variable signal lags the reference by **$180^\circ$**.
- Due **Magnetic West ($270^\circ$)**: The variable signal lags the reference by **$270^\circ$**.

Three core operating principles follow directly from this geometry:

- **Phase-Difference Azimuth:** The VOR navigation system uses the **phase difference between two AC voltages** to determine an aircraft's **azimuth position** in relation to a selected VOR station {{< q "3-69K6" >}}.
- **Variable-Signal Rotation Rate:** The transmitted VOR variable signal rotates at a rate equivalent to **30 revolutions per second** {{< q "3-69K2" >}} (equal to $1{,}800\text{ RPM}$—watch the per-second versus per-minute unit).
- **Magnetic North Synchronization:** The AM variable-phase signal and FM reference-phase signal are synchronized so that both signals are in phase at the **$360^\circ$ North magnetic bearing** position of the VOR station {{< q "3-69K5" >}}.

## Magnetic North, Radials, and VHF Frequency Range

- **Magnetic North Alignment:** Because aircraft cockpit compasses and runway headings align with Earth's magnetic field, VOR bearings and courses are referenced strictly to **Magnetic north** {{< q "3-69K1" >}} rather than true north.
- **Radials:** Think of 360 compass lines fanning outward like spokes from the ground station; each outgoing magnetic bearing line is called a **radial** {{< q "3-69K4" >}}. An aircraft located due east of a VOR sits on the `090°` radial regardless of which heading the aircraft's nose is pointed.
- **Frequency Range:** Ground-based VOR stations operate from **108.00 MHz to 117.95 MHz** {{< q "3-69K3" >}}. Within the lower slice ($108.00\text{–}111.95\text{ MHz}$), even-tenth frequencies (`108.2`, `108.4`, `110.6 MHz`) are assigned to VORs while odd-tenth channels are reserved for [ILS Localizers]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}); from $112.00\text{–}117.95\text{ MHz}$, all channels serve VORs, sitting immediately below the VHF air-ground communications band detailed in [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}}).

{{< diagram src="diagrams/e3-kt69/vor-phase-radials.svg" caption="VOR compass rose showing 30 RPS rotating variable signal and cardinal phase differences relative to Magnetic North (3-69K1–3-69K6)." >}}

## Quick Exam Checkpoints

- **Rotation Rate Units:** The variable-phase signal rotates at **30 revolutions per second** {{< q "3-69K2" >}} (not 1,800 per second, which confuses RPM with RPS).
- **Magnetic North Reference:** VOR stations and zero-phase synchronization align to **Magnetic north** ($360^\circ$ magnetic bearing) rather than true north {{< q "3-69K1" >}} {{< q "3-69K5" >}}.
- **Azimuth vs. Distance:** VOR phase comparison measures **azimuth position** (compass direction) {{< q "3-69K6" >}}, whereas DME measures slant-range distance.
- **VHF Frequency Band:** Ground VOR stations operate in VHF from **108.00 MHz to 117.95 MHz** (MHz, not kHz) {{< q "3-69K3" >}}.

{{< pool-quiz >}}
