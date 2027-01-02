---
title: "VHF Omnidirectional Range (VOR)"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 69
weight: 69
status: "ai-reviewed"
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
  - "47 CFR Part 87 — Aviation Services (§ 87.73)"
  - "FAA Instrument Flying Handbook (FAA-H-8083-15B) and Aviation Maintenance Technician Handbook (public domain)"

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

That phase-difference geometry establishes the defining rules of VOR operation. Rather than timing pulse echoes like DME, the VOR system compares the phase difference between two $30\text{ Hz}$ AC signals to determine an aircraft's **azimuth position** relative to the selected ground station {{< q "3-69K6" >}}. The ground station's variable-phase signal sweeps around the horizon at **30 revolutions per second** {{< q "3-69K2" >}} (equivalent to $1{,}800\text{ RPM}$), synchronized so the AM variable-phase and FM reference-phase signals arrive exactly in phase along the **$360^\circ$ North magnetic bearing** {{< q "3-69K5" >}}.

## Magnetic North, Radials, and VHF Frequency Range

Because aircraft cockpit compasses and runway headings align with Earth's magnetic field, VOR bearings and courses are referenced strictly to **Magnetic north** {{< q "3-69K1" >}} rather than true north. Imagine 360 magnetic bearing lines radiating outward like spokes from the station antenna; each outgoing course line is called a **radial** {{< q "3-69K4" >}}, so an aircraft positioned due east of a VOR sits on the `090°` radial regardless of which way its nose points.

Ground-based VOR transmitters operate in the VHF navigation band from **108.00 MHz to 117.95 MHz** {{< q "3-69K3" >}}. Across the lower slice ($108.00\text{–}111.95\text{ MHz}$), even-tenth frequencies and their `+50 kHz` pairings (`108.20`, `108.25`, `108.40`, `108.45`, `110.60`, `110.65 MHz`, etc.) serve VORs while odd-tenth frequencies and their `+50 kHz` pairings are reserved for [ILS Localizers]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}). From $112.00\text{–}117.95\text{ MHz}$, every channel serves VORs, sitting directly below the VHF air-ground voice communications band detailed in [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}}).

{{< diagram src="diagrams/e3-kt69/vor-phase-radials.svg" caption="VOR compass rose showing 30 RPS rotating variable signal and cardinal phase differences relative to Magnetic North (3-69K1–3-69K6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| VOR compass reference | Aligned to Magnetic north, not true north | {{< q "3-69K1" >}} |
| Variable-signal sweep rate | Rotates at 30 revolutions per second (1,800 RPM) | {{< q "3-69K2" >}} |
| VOR frequency band | VHF: 108.00 MHz to 117.95 MHz | {{< q "3-69K3" >}} |
| Outgoing bearing lines | Spokes radiating outward are called radials | {{< q "3-69K4" >}} |
| Zero-phase alignment | Variable and reference signals match at $360^\circ$ magnetic north | {{< q "3-69K5" >}} |
| Navigation parameter | Phase difference between two AC voltages yields azimuth | {{< q "3-69K6" >}} |

{{< pool-quiz >}}
