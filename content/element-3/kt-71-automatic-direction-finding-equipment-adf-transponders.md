---
title: "Automatic Direction Finding Equipment (ADF) & Transponders"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 71
weight: 71
status: "fact-checked"
summary: "LF/MF ADF over-the-horizon groundwave and ionospheric night effect alongside ATCRBS Mode C 1030/1090 MHz PPM transponders and Mode S TCAS."
questions:
  - "3-71K1"
  - "3-71K2"
  - "3-71K3"
  - "3-71K4"
  - "3-71K5"
  - "3-71K6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

Commercial aviation combines legacy low-frequency direction finding with modern L-band secondary radar surveillance. **Automatic Direction Finding (ADF)** receivers home on Non-Directional Beacons (NDBs) beyond the optical horizon, while **Air Traffic Control Radar Beacon System (ATCRBS) Mode C and Mode S transponders** reply to ground radar interrogations with aircraft identity, pressure altitude, and active mid-air collision-avoidance coordination.

## Automatic Direction Finding (ADF) & NDB Propagation

Unlike VHF VOR signals ($108\text{–}118\text{ MHz}$), which are limited to line-of-sight propagation and fade behind terrain or below the horizon, an **ADF** receiver tunes the Low Frequency (LF) and Medium Frequency (MF) spectrum from **190 kHz to 1750 kHz** {{< q "3-71K1" >}}. That span covers aeronautical NDBs, marine radio beacons, and commercial AM broadcast stations.

To point a cockpit bearing indicator toward a beacon without a $180^\circ$ front-to-back ambiguity, an ADF combines a directional **loop antenna** with an omnidirectional **sense antenna**. Because LF/MF signals propagate efficiently as vertically polarized **ground waves** hugging the Earth's conductive surface:

- **Over-the-Horizon Reception:** Aircraft ADF antennas can receive transmissions well over the Earth's horizon—often several hundred miles away—because LF/MF ground waves follow the curvature of the Earth {{< q "3-71K6" >}}.
- **Ionospheric "Night Effect":** During daylight, solar ionization forms the lower **D-layer** of the ionosphere, which absorbs LF/MF skywaves so only steady ground waves reach the receiver. After sunset, the D-layer dissipates, allowing distant NDB signals to refract off upper ionospheric layers (**skywaves**) and arrive from shifting angles and scrambled polarizations, causing the ADF bearing needle to wander erratically. Accordingly, **night effect** refers to NDB transmissions bouncing off the ionosphere at night and arriving from almost any direction {{< q "3-71K2" >}}.

## Aviation Transponders: ATCRBS Mode C and Mode S

Primary airport surveillance radar simply reflects microwave pulses off an airframe, displaying an unlabeled target without altitude or identity. Like [DME]({{< relref "/element-3/kt-68-distance-measuring-equipment.md" >}}), secondary surveillance radar pairs a ground interrogator with an airborne **transponder** in the **Air Traffic Control Radar Beacon System (ATCRBS)** to return crisp, coded replies.

### 1. ATCRBS Transmit and Receive Frequencies
From the aircraft's perspective, interrogation and reply frequencies are offset by $60\text{ MHz}$:

- **Ground ATC radar interrogates** the aircraft on **$1{,}030\text{ MHz}$** (so the aircraft **receives at 1030 MHz**).
- **Aircraft transponder replies** to ground ATC on **$1{,}090\text{ MHz}$** (so the aircraft **transmits at 1090 MHz**).

An aircraft's Mode C transponder operating in the ATCRBS therefore **transmits at 1090 MHz and receives at 1030 MHz** {{< q "3-71K3" >}}.

### 2. Mode C Encoding: Pulse-Position Modulation (PPM)
A Mode A/C reply consists of two framing pulses spaced $20.3\ \mu\text{s}$ apart enclosing 12 precisely timed internal pulse positions that encode either the 4-digit octal squawk code (Mode A) or barometric pressure altitude in 100-foot increments (Mode C). Applying the [pulse-modulation]({{< relref "/element-3/kt-59-pulse-modulation.md" >}}) timing principles covered in Subelement H, **Pulse Position Modulation (PPM)** is the encoding method used in a Mode C transponder transmission to an ATCRBS ground station {{< q "3-71K5" >}}.

### 3. Mode S Transponders: Selective Addressing & TCAS Mid-Air Collision Avoidance
**Mode S** ("Mode Select") extends Mode C by assigning every airframe a unique 24-bit ICAO digital address—letting ground radar interrogate individual aircraft without garbling dense traffic—and enabling direct air-to-air coordination with **TCAS (Traffic alert and Collision Avoidance System)**. Beyond standard Mode C altitude and identity reporting, Mode S therefore provides **mid-air collision avoidance** {{< q "3-71K4" >}}.

{{< diagram src="diagrams/e3-kt71/adf-night-effect-and-atcrbs.svg" caption="LF/MF ADF groundwave and night effect propagation compared with ATCRBS 1030/1090 MHz PPM transponders and Mode S collision avoidance (3-71K1–3-71K6)." >}}

## Quick Exam Checkpoints

- **ADF Frequency Span:** **190 kHz to 1750 kHz** (LF/MF in kHz, not MHz) {{< q "3-71K1" >}}; receives signals beyond the horizon via **ground waves** following Earth's curvature {{< q "3-71K6" >}}, while nighttime ionospheric reflections cause **night effect** {{< q "3-71K2" >}}.
- **ADF Antenna Pairing & Broadcast Homing:** ADF relies on both a directional loop and an omnidirectional sense antenna (a sense antenna alone cannot resolve bearing), and commercial AM stations within its band can be used for homing {{< q "3-71K6" >}}.
- **Transponder TX vs. RX Frequencies:** From the aircraft's viewpoint, a Mode C transponder **transmits at 1090 MHz** and **receives at 1030 MHz** {{< q "3-71K3" >}}.
- **Mode C & Mode S Capabilities:** Mode C encodes replies with **Pulse Position Modulation (PPM)** {{< q "3-71K5" >}}; Mode S adds selective addressing and **mid-air collision avoidance** (TCAS) {{< q "3-71K4" >}}.

{{< pool-quiz >}}
