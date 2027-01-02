---
title: "Aircraft Antenna Systems and Frequencies"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 72
weight: 72
status: "ai-reviewed"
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
  - "47 CFR Part 87 — Aviation Services (§ 87.73)"
  - "FAA Instrument Flying Handbook (FAA-H-8083-15B) and Aviation Maintenance Technician Handbook (public domain)"

---

A commercial airliner carries over a dozen specialized low-drag fins, blades, loops, and radomes across its belly, spine, and tail—each engineered for a specific aviation radio band spanning from $190\text{ kHz}$ up to $4.35\text{ GHz}$. Applying the impedance-matching and radiation fundamentals from [Antenna Theory]({{< relref "/element-3/kt-63-antenna-theory.md" >}}), this chapter ties together the aircraft's **VHF voice**, **ELT distress**, and **C-band radio altimeter** bands alongside the airborne and ground **antenna architectures** that complete the marker-beacon and secondary-surveillance links.

## Key Aircraft Frequency Bands

1. **Aircraft VHF Voice Communications:**
   Sitting immediately above the VHF [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}) navigation band ($108.00\text{–}117.95\text{ MHz}$), civil aircraft Very High Frequency (VHF) air-ground voice communications span **118.000 MHz to 136.975 MHz** *(legacy pool wording extends the upper end to $151.975\text{ MHz}$, though standard ICAO civil airband voice stops at $136.975\text{ MHz}$ and higher frequencies hold military/other allocations)* {{< q "3-72K3" >}}. Civil aviation uses AM voice (`A3E`) so that two simultaneous transmissions produce an audible heterodyne warning rather than one signal completely capturing and silencing the other.

2. **Emergency Locator Transmitters (ELTs):**
   Triggered automatically by impact deceleration (or manually from the cockpit), aircraft **Emergency Locator Transmitters (ELTs)** operate on **121.5, 243, and 406 MHz** {{< q "3-72K4" >}}:
   - **$406\text{ MHz}$:** Digital distress burst monitored globally by COSPAS-SARSAT satellites, carrying the aircraft's registered hex identifier and optional GPS coordinates.
   - **$121.5\text{ MHz}$** (civil VHF guard) and **$243.0\text{ MHz}$** (military UHF guard, the second harmonic of $121.5\text{ MHz}$): Low-power homing beacons used by search-and-rescue aircraft and ground teams for final close-in direction finding.

3. **Radio Altimeter:**
   Unlike a barometric altimeter (which infers altitude from static air pressure), a **radio altimeter** bounces downward-pointing microwave FMCW or pulsed signals directly off terrain to measure exact height *Above Ground Level (AGL)* during low-visibility instrument landings and autoland flare. Aircraft radio altimeters operate in the C-band range from **4250 MHz to 4350 MHz** {{< q "3-72K5" >}} (centered at $4.3\text{ GHz}$ within the broader $4{,}200\text{–}4{,}400\text{ MHz}$ **47 CFR § 87.173** and ITU allocation).

## Specialized Aviation Antenna Types & Patterns

### Completing the Airborne–Ground Link: Ground Mode S Array
An airframe's transponder antenna only handles half of the surveillance link; the matching ground interrogator completes it. As established in [ADF & Transponders]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}}), ground interrogations transmit on $1{,}030\text{ MHz}$ while airborne replies return on $1{,}090\text{ MHz}$. When a ground station uses a **phased-array directional antenna** to transmit Mode S interrogations, it steers its beam selectively toward specific aircraft sectors rather than flooding the entire sky—radiating a **1030 MHz directional pattern** {{< q "3-72K1" >}}. *(Note: Per ICAO Annex 10, Mode S $1{,}030\text{ MHz}$ selective interrogations modulate the data block with **DPSK**, while $1{,}090\text{ MHz}$ replies use **PPM**; TCAS interrogations originate air-to-air from aircraft rather than from ground stations.)*

### Aircraft ILS Marker Beacon Antenna
Mounted flush inside a low-drag fiberglass canoe fairing on the belly of the fuselage to look straight down at $75\text{ MHz}$ [ILS]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}) marker beacons as the aircraft passes overhead, a **balanced loop reception antenna** is used in an aircraft's ILS marker beacon installation {{< q "3-72K2" >}}.

### Aircraft Mode C Transponder Antenna
Operating in L-band ($1{,}030\text{ MHz}$ RX / $1{,}090\text{ MHz}$ TX, where a quarter-wavelength is roughly $2.7\text{ in.}$), an airborne transponder requires $360^\circ$ horizontal coverage so surrounding ATC radar sites can interrogate it from any azimuth. Mounted beneath the fuselage belly, an **L-band monopole blade-type omnidirectional antenna** serves a Mode C transponder installation to receive $1{,}030\text{ MHz}$ interrogation signals {{< q "3-72K6" >}}.

### Aviation Frequency and Antenna Quick-Reference

| Avionics System | Frequency Band | Aircraft Antenna Type |
| :--- | :--- | :--- |
| **[ADF / NDB]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}})** | `190 – 1,750 kHz` | Directional loop + omnidirectional sense |
| **[ILS Marker Beacons]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** | `75 MHz` (400 / 1300 / 3000 Hz AM) | Balanced loop reception antenna |
| **[VOR Navigation]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}})** | `108.00 – 117.95 MHz` | Horizontally polarized omnidirectional |
| **[ILS Localizer (LOC)]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** | `108.10 – 111.95 MHz` | Horizontally polarized omnidirectional |
| **VHF Voice Comms** | `118.000 – 136.975 MHz` | Vertically polarized VHF blade/whip |
| **ELT Distress Beacon** | `121.5, 243, and 406 MHz` | Crash-mounted whip/blade |
| **[ILS Glideslope]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** | `329.15 – 335.00 MHz` | Folded dipole reception antenna |
| **[DME (Slant Range)]({{< relref "/element-3/kt-68-distance-measuring-equipment.md" >}})** | `962 – 1,213 MHz` | L-band blade (belly) |
| **[ATCRBS Transponder]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}})** | `RX 1030 MHz / TX 1090 MHz` | L-band monopole blade-type omnidirectional |
| **Radio Altimeter** | `4,250 – 4,350 MHz` | Flush belly patch/horn (TX & RX pair) |

{{< diagram src="diagrams/e3-kt72/aircraft-frequency-and-antenna-map.svg" caption="Side profile of a commercial aircraft mapping avionics frequency bands and antenna mounting zones (3-72K1–3-72K6, 3-70K4, 3-73K5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Ground Mode S array pattern | 1030 MHz directional pattern (DPSK interrogation / 1090 MHz PPM reply) | {{< q "3-72K1" >}} |
| ILS marker beacon antenna | Balanced loop reception antenna in belly fairing | {{< q "3-72K2" >}} |
| VHF aviation voice band | 118.000 MHz to 136.975 MHz (AM voice) | {{< q "3-72K3" >}} |
| ELT distress frequencies | 121.5, 243, and 406 MHz | {{< q "3-72K4" >}} |
| Radio altimeter band | C-band AGL ranging: 4250 MHz to 4350 MHz | {{< q "3-72K5" >}} |
| Mode C transponder antenna | L-band monopole blade-type omnidirectional antenna | {{< q "3-72K6" >}} |

{{< pool-quiz >}}
