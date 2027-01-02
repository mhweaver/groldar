---
title: "Subelement K: Aircraft"
element: 3
subelement: "K"
subelement_title: "Aircraft"
weight: 11
status: "fact-checked"
summary: "How airborne navigation, instrument landing, surveillance transponders, and specialized airframe antennas and 400 Hz power systems work together in commercial aviation."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement K: Key Topics 68–73)"
  - "47 CFR Part 87 — Aviation Services (§ 87.73)"
  - "FAA Instrument Flying Handbook (FAA-H-8083-15B) and Aviation Maintenance Technician Handbook (public domain)"
---

Aviation electronics is one of the primary real-world domains authorized by a GROL under **47 CFR Part 87** (§ 87.73). When an airliner descends through solid cloud cover toward a busy airport, radio does far more than carry voice to Air Traffic Control—it tells the flight crew their exact bearing, distance, and descent path while simultaneously reporting the aircraft's identity and altitude to controllers and nearby traffic. Subelement K (**Key Topics 68 through 73**) connects those airborne navigation, surveillance, and airframe systems into one operational picture.

## Avionics From Takeoff to Touchdown

These six Key Topics map directly onto the three operational challenges avionics solves on every instrument flight:

### 1. En-Route Positioning — Bearing and Distance (KT 68, KT 69, KT 71)
To fix a position on a chart from a ground station, a pilot needs **azimuth** (which direction) and **range** (how far). **[VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}})** (KT 69) supplies precision azimuth relative to Magnetic North by measuring the phase angle between a 30 Hz FM reference signal and a rotating 30 Hz AM variable signal—applying the phase-comparison physics covered in [Subelement B]({{< relref "/element-3/subelement-b/_index.md" >}}). Paired with VOR on the same cockpit tuner, **[DME]({{< relref "/element-3/kt-68-distance-measuring-equipment.md" >}})** (KT 68) supplies slant-range distance by timing round-trip UHF pulse pairs in the 962–1213 MHz band and subtracting a standardized 50 µs ground-station turnaround delay. At lower frequencies, **LF/MF [ADF]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}})** (KT 71) provides long-range over-the-horizon groundwave bearings, though skywave reflections introduce classic **night effect** bearing wander after dark.

### 2. Precision Approach and Traffic Surveillance (KT 70, KT 71)
En-route navigation gets an aircraft near the airport; landing in zero visibility demands tighter lateral and vertical guidance. The **[Instrument Landing System (ILS)]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}})** (KT 70) layers three separate radio cues onto one approach: overlapping 90 Hz and 150 Hz **localizer** lobes align the nose with the runway centerline, a paired UHF **glideslope** defines the descent angle, and 75 MHz **Outer, Middle, and Inner marker beacons** mark fixed checkpoints down final approach.

At the same time, ATC and surrounding aircraft must know where each airplane sits in three-dimensional airspace. **ATCRBS Mode A/C** transponders (KT 71) reply on 1090 MHz to 1030 MHz ground interrogations using pulse-position modulation to report squawk code (Mode A) and pressure altitude (Mode C), while **Mode S** adds discrete aircraft addressing to support airborne **TCAS** collision-avoidance coordination.

### 3. Integrating Radios Into a Flying Airframe (KT 72, KT 73)
Mounting a dozen radio systems onto an aluminum or composite fuselage brings unique engineering constraints. [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}}) (KT 72) maps the commercial avionics spectrum—from 75 MHz marker beacons and VHF voice up through L-band transponders and microwave radio altimeters—to the specialized low-drag antennas required for each band. [Equipment Functions]({{< relref "/element-3/kt-73-equipment-functions.md" >}}) (KT 73) links those radios to airframe-wide design choices: why aircraft AC power runs at **400 Hz** to cut transformer core weight, why VOR/LOC antennas are horizontally polarized, how **SELCAL** lets transoceanic crews silence noisy HF static until called selectively, and why ground technicians enforce strict standoff safety around energized airborne weather radar.

## Shared Radio Physics Across the Flight Deck

Every system in Key Topics 68–73 adapts foundational electronics from earlier chapters to a flight-deck role: phase comparison in VOR, round-trip pulse timing in DME and Mode C transponders, modulation-depth balance in ILS, and polarization matching across the fuselage. Organizing those systems by *flight phase*—en route, approach, surveillance, and airframe integration—turns disparate frequencies and antenna shapes into one coherent aircraft architecture.
