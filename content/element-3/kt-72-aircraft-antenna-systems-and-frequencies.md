---
title: "Aircraft Antenna Systems and Frequencies"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 72
weight: 72
status: "draft"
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

## Overview & Commercial Radio Context

Walk around a commercial airliner on the ramp and you will spot over a dozen specialized low-drag fins, blades, loops, and radomes protruding from the belly, spine, and tail—each engineered for a specific aviation radio band stretching from 190 kHz all the way up to 4.35 GHz! Key Topic 72 pulls together the key **aviation frequency allocations** (**VHF communications**, **ELT distress beacons**, and **C-band radio altimeters**) alongside three specific **antenna architectures** (**Mode S/TCAS directional interrogation**, **ILS marker beacon balanced loop**, and **Mode C L-band monopole blade**).

---

## Key Aircraft Frequency Bands

1. **Aircraft VHF Voice Communications (`3-72K3`):**
   Sitting immediately *above* the VHF VOR navigation band ($108.00\text{–}117.95\text{ MHz}$), **the frequency range of an aircraft's Very High Frequency (VHF) communications is 118.000 MHz to 136.975 MHz (worldwide up to 151.975 MHz)** {{< q "3-72K3" >}}—using AM voice (A3E) so two simultaneous transmissions heterodyne audibly instead of one completely silencing the other via FM capture effect!

2. **Emergency Locator Transmitters — ELTs (`3-72K4`):**
   Automatically triggered by impact G-forces (or manually in the cockpit) after a crash, **aircraft Emergency Locator Transmitters (ELT) operate on 121.5, 243, and 406 MHz** {{< q "3-72K4" >}}:
   - **$406\text{ MHz}$:** Digital satellite distress burst monitored globally by COSPAS-SARSAT satellites (carrying the aircraft's unique registered hex ID and optional GPS coordinates!).
   - **$121.5\text{ MHz}$ (civil VHF guard)** and **$243.0\text{ MHz}$ (military UHF guard — exact 2nd harmonic of 121.5 MHz!)**: Low-power homing beacons used by local search-and-rescue aircraft and ground teams for final close-in direction finding.

3. **Radio Altimeter (`3-72K5`):**
   Unlike a barometric altimeter (which estimates height above sea level from air pressure), a **radio altimeter** (radar altimeter) bounces downward-pointing microwave FMCW or pulsed signals directly off the ground below the aircraft to measure exact height *Above Ground Level (AGL)* during low-visibility instrument landings and autoland flare. **The frequency range of an aircraft's radio altimeter is 4250 MHz to 4350 MHz** {{< q "3-72K5" >}} (centered right around $4.3\text{ GHz}$ in C-band!).

---

## Specialized Aviation Antenna Types & Patterns

### 1. Ground Station Mode S / TCAS Interrogation Pattern (`3-72K1`)
Remember from Key Topic 71 (`3-71K3`): **interrogations ALWAYS use $1{,}030\text{ MHz}$** (while replies use $1{,}090\text{ MHz}$!). When a ground station (or directional TCAS antenna) uses a **phased-array directional antenna** to transmit Mode S PPM interrogation pulses, it focuses its beam selectively toward specific aircraft sectors rather than flooding the entire sky. Accordingly, **the antenna pattern radiated from a ground station phased-array directional antenna when transmitting the PPM pulses in a Mode S interrogation signal is a 1030 MHz directional pattern** {{< q "3-72K1" >}}.

### 2. Aircraft ILS Marker Beacon Antenna (`3-72K2`)
Mounted flush inside a low-drag fiberglass canoe fairing on the **belly** of the fuselage to look straight down at $75\text{ MHz}$ airport marker beacons as the plane flies overhead, **a balanced loop reception antenna is used in an aircraft's Instrument Landing System (ILS) marker beacon installation** {{< q "3-72K2" >}}.

### 3. Aircraft Mode C Transponder Antenna (`3-72K6`)
Operating in L-band ($1{,}030\text{ MHz}$ RX / $1{,}090\text{ MHz}$ TX, where a quarter-wavelength is barely 2.7 inches!), an aircraft's transponder needs $360^\circ$ horizontal coverage around the plane so any surrounding ATC radar site can interrogate it cleanly. Look under the fuselage belly and you will see a stubby 3-inch shark-fin or ball-tipped rod: **an L-band monopole blade-type omnidirectional antenna is attached to an aircraft's Mode C transponder installation to receive 1030 MHz interrogation signals** {{< q "3-72K6" >}}.

### Master Subelement K Aviation Frequency & Antenna Quick-Reference

| Avionics System | Frequency Band | Aircraft Antenna Type (Exam Key) |
| :--- | :--- | :--- |
| **ADF / NDB** | `190 – 1,750 kHz` (`3-71K1`) | Directional loop + omnidirectional sense |
| **ILS Marker Beacons** | `75 MHz` (400 / 1300 / 3000 Hz AM, `3-70K2`) | **Balanced loop reception antenna** (`3-72K2`) |
| **VOR Navigation** | `108.00 – 117.95 MHz` (`3-69K3`) | **Horizontally polarized omnidirectional** (`3-73K5`) |
| **ILS Localizer (LOC)** | `108.10 – 111.95 MHz` (`3-70K1`) | **Horizontally polarized omnidirectional** (`3-73K5`) |
| **VHF Voice Comms** | `118.000 – 136.975 MHz` (`3-72K3`) | Vertically polarized VHF blade/whip |
| **ELT Distress Beacon** | `121.5, 243, and 406 MHz` (`3-72K4`) | Crash-mounted whip/blade |
| **ILS Glideslope** | `329.15 – 335.00 MHz` | **Folded dipole reception antenna** (`3-70K4`) |
| **DME (Slant Range)** | `962 – 1,213 MHz` (`3-68K1`) | L-band blade (belly) |
| **ATCRBS Transponder** | `RX 1030 MHz / TX 1090 MHz` (`3-71K3`) | **L-band monopole blade-type omnidirectional** (`3-72K6`) |
| **Radio Altimeter** | `4,250 – 4,350 MHz` (`3-72K5`) | Flush belly patch/horn (TX & RX pair) |

{{< diagram src="diagrams/e3-kt72/aircraft-frequency-and-antenna-map.svg" caption="Side profile of a commercial aircraft mapping avionics frequency bands and antenna mounting zones (3-72K1–3-72K6, 3-70K4, 3-73K5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Four Aviation Antennas — Keep Them Strictly Separate!**
  - **Glideslope (`3-70K4`):** **Folded dipole**
  - **Marker Beacon (`3-72K2`):** **Balanced loop**
  - **Mode C Transponder (`3-72K6`):** **L-band monopole blade-type omnidirectional**
  - **VOR & LOC (`3-73K5`):** **Horizontally polarized omnidirectional**
- **Interrogation = 1030 MHz (`3-72K1`):** Any question asking about an **interrogation** signal (ground radar or TCAS) is ALWAYS **$1{,}030\text{ MHz}$** (and phased-array = **directional pattern**)!
- **Include All THREE ELT Frequencies (`3-72K4`):** Choose **121.5, 243, and 406 MHz** (don't stop at 121.5 alone!).

{{< pool-quiz >}}
