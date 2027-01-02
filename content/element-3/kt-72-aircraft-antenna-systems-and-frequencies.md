---
title: "Aircraft Antenna Systems and Frequencies"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 72
weight: 72
status: "fact-checked"
summary: "Commercial aircraft avionics frequency bands and antenna types from 75 MHz marker beacons and VHF comms to Mode C transponders and radio altimeters."
questions:
  - "3-72K1"
  - "3-72K2"
  - "3-72K3"
  - "3-72K4"
  - "3-72K5"
  - "3-72K6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

A commercial airliner carries over a dozen specialized low-drag fins, blades, loops, and radomes across its belly, spine, and tail—each engineered for a specific aviation radio band spanning from $190\text{ kHz}$ up to $4.35\text{ GHz}$. Applying the impedance-matching and radiation fundamentals from [Antenna Theory]({{< relref "/element-3/kt-63-antenna-theory.md" >}}), this chapter maps the remaining aviation frequency allocations—**VHF voice communications**, **ELT distress beacons**, and **C-band radio altimeters**—alongside the airframe and ground **antenna architectures** used for Mode S, marker beacons, and Mode C transponders.

## Key Aircraft Frequency Bands

1. **Aircraft VHF Voice Communications:**
   Sitting immediately above the VHF [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}) navigation band ($108.00\text{–}117.95\text{ MHz}$), aircraft Very High Frequency (VHF) air-ground voice communications span **118.000 MHz to 136.975 MHz** (and worldwide up to $151.975\text{ MHz}$) {{< q "3-72K3" >}}. Civil aviation uses AM voice (`A3E`) so that two simultaneous transmissions produce an audible heterodyne warning rather than one signal completely capturing and silencing the other.

2. **Emergency Locator Transmitters (ELTs):**
   Triggered automatically by impact deceleration (or manually from the cockpit), aircraft **Emergency Locator Transmitters (ELTs)** operate on **121.5, 243, and 406 MHz** {{< q "3-72K4" >}}:
   - **$406\text{ MHz}$:** Digital distress burst monitored globally by COSPAS-SARSAT satellites, carrying the aircraft's registered hex identifier and optional GPS coordinates.
   - **$121.5\text{ MHz}$** (civil VHF guard) and **$243.0\text{ MHz}$** (military UHF guard, the second harmonic of $121.5\text{ MHz}$): Low-power homing beacons used by search-and-rescue aircraft and ground teams for final close-in direction finding.

3. **Radio Altimeter:**
   Unlike a barometric altimeter (which infers altitude from static air pressure), a **radio altimeter** bounces downward-pointing microwave FMCW or pulsed signals directly off terrain to measure exact height *Above Ground Level (AGL)* during low-visibility instrument landings and autoland flare. Aircraft radio altimeters operate in the C-band range from **4250 MHz to 4350 MHz** {{< q "3-72K5" >}} (centered at $4.3\text{ GHz}$ within the broader $4{,}200\text{–}4{,}400\text{ MHz}$ **47 CFR § 87.173** and ITU allocation).

## Specialized Aviation Antenna Types & Patterns

### 1. Ground Station Mode S / TCAS Interrogation Pattern
As established in [ADF & Transponders]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}}), ground interrogations always transmit on $1{,}030\text{ MHz}$ while airborne replies return on $1{,}090\text{ MHz}$. When a ground station uses a **phased-array directional antenna** to transmit Mode S interrogation pulses, it steers its beam selectively toward specific aircraft sectors rather than flooding the entire sky—radiating a **1030 MHz directional pattern** {{< q "3-72K1" >}}. (In ICAO Annex 10 practice, Mode S $1{,}030\text{ MHz}$ selective interrogations modulate the data block using DPSK while $1{,}090\text{ MHz}$ replies use PPM, and TCAS interrogations originate air-to-air from the aircraft rather than from a ground station.)

### 2. Aircraft ILS Marker Beacon Antenna
Mounted flush inside a low-drag fiberglass canoe fairing on the belly of the fuselage to look straight down at $75\text{ MHz}$ [ILS]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}) marker beacons as the aircraft passes overhead, a **balanced loop reception antenna** is used in an aircraft's ILS marker beacon installation {{< q "3-72K2" >}}.

### 3. Aircraft Mode C Transponder Antenna
Operating in L-band ($1{,}030\text{ MHz}$ RX / $1{,}090\text{ MHz}$ TX, where a quarter-wavelength is roughly $2.7\text{ in.}$), an airborne transponder requires $360^\circ$ horizontal coverage so surrounding ATC radar sites can interrogate it from any azimuth. Mounted beneath the fuselage belly, an **L-band monopole blade-type omnidirectional antenna** is attached to a Mode C transponder installation to receive $1{,}030\text{ MHz}$ interrogation signals {{< q "3-72K6" >}}.

### Aviation Frequency and Antenna Quick-Reference

| Avionics System | Frequency Band | Aircraft Antenna Type |
| :--- | :--- | :--- |
| **[ADF / NDB]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}})** | `190 – 1,750 kHz` | Directional loop + omnidirectional sense |
| **[ILS Marker Beacons]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** | `75 MHz` (400 / 1300 / 3000 Hz AM) | **Balanced loop reception antenna** |
| **[VOR Navigation]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}})** | `108.00 – 117.95 MHz` | **Horizontally polarized omnidirectional** |
| **[ILS Localizer (LOC)]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** | `108.10 – 111.95 MHz` | **Horizontally polarized omnidirectional** |
| **VHF Voice Comms** | `118.000 – 136.975 MHz` | Vertically polarized VHF blade/whip |
| **ELT Distress Beacon** | `121.5, 243, and 406 MHz` | Crash-mounted whip/blade |
| **[ILS Glideslope]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** | `329.15 – 335.00 MHz` | **Folded dipole reception antenna** |
| **[DME (Slant Range)]({{< relref "/element-3/kt-68-distance-measuring-equipment.md" >}})** | `962 – 1,213 MHz` | L-band blade (belly) |
| **[ATCRBS Transponder]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}})** | `RX 1030 MHz / TX 1090 MHz` | **L-band monopole blade-type omnidirectional** |
| **Radio Altimeter** | `4,250 – 4,350 MHz` | Flush belly patch/horn (TX & RX pair) |

{{< diagram src="diagrams/e3-kt72/aircraft-frequency-and-antenna-map.svg" caption="Side profile of a commercial aircraft mapping avionics frequency bands and antenna mounting zones (3-72K1–3-72K6, 3-70K4, 3-73K5)." >}}

## Quick Exam Checkpoints

- **Four Distinct Aviation Antennas:** **Glideslope** uses a **folded dipole** ([ILS]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})); **marker beacon** uses a **balanced loop** {{< q "3-72K2" >}}; **Mode C transponder** uses an **L-band monopole blade-type omnidirectional** antenna {{< q "3-72K6" >}}; **VOR & LOC** use a **horizontally polarized omnidirectional** antenna ([Equipment Functions]({{< relref "/element-3/kt-73-equipment-functions.md" >}})).
- **Mode S Interrogation Pattern:** Ground phased-array Mode S interrogation transmits PPM pulses in a **1030 MHz directional pattern** {{< q "3-72K1" >}}.
- **Core Band Ranges:** Aircraft VHF communications span **118.000 MHz to 136.975 MHz** (worldwide to `151.975 MHz`) {{< q "3-72K3" >}}; **ELTs** operate on all three frequencies **121.5, 243, and 406 MHz** {{< q "3-72K4" >}}; **radio altimeters** operate from **4250 MHz to 4350 MHz** {{< q "3-72K5" >}}.

{{< pool-quiz >}}
