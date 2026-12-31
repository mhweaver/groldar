---
title: "Distance Measuring Equipment"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 68
weight: 68
status: "draft"
summary: "Aviation DME slant-range geometry, 962–1213 MHz pulse round-trip timing, built-in 50 µs reply delay, and VOR/LOC channel pairing."
questions:
  - "3-68K1"
  - "3-68K2"
  - "3-68K3"
  - "3-68K4"
  - "3-68K5"
  - "3-68K6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

Subelement K shifts focus to **aeronautical radio and avionics**—the systems that GROL holders maintain and certify aboard commercial airliners, corporate jets, and airport ground stations under FCC Part 87. First up is **Distance Measuring Equipment (DME)**, the UHF pulse-ranging navigation aid that tells a flight crew exactly how many nautical miles separate their aircraft from a ground VORTAC or VOR/DME station or runway localizer.

---

## How DME Measures Distance: Round-Trip Time and Slant Range

Unlike passive navigation receivers that only listen to ground broadcasts, **DME** is an active two-way interrogation/reply pulse transponder system operating just like secondary radar in reverse:
1. The aircraft's airborne DME transceiver transmits pairs of sharp UHF interrogation pulses down to the selected ground transponder.
2. The ground DME transponder receives those pulses, waits a precise fixed delay, shifts frequency by $63\text{ MHz}$, and transmits a matching reply pulse pair back up to the aircraft.
3. The airborne DME unit measures the elapsed round-trip travel time (at roughly $12.36\ \mu\text{s}$ per nautical mile round-trip) and displays the distance continuously in nautical miles!

Check both core principle questions:
- **Underlying Principle:** **The main underlying operating principle of an aircraft's Distance Measuring Equipment (DME) is that a measurable amount of time is required to send and receive a radio signal through the Earth's atmosphere** {{< q "3-68K4" >}}.
- **System Name:** **Distance Measuring Equipment (DME) is the radio navigation aid that determines the distance from an aircraft to a selected VORTAC station by measuring the length of time the radio signal takes to travel to and from the station** {{< q "3-68K5" >}}.

### Slant Range vs. Ground Distance
Because radio waves travel in a straight diagonal line from an aircraft cruising at 35,000 feet directly down to the ground antenna—forming the hypotenuse of a right triangle—DME does *not* measure flat horizontal ground distance! Specifically, **the distance measured by DME from the aircraft to the DME ground station is referred to as the slant range** {{< q "3-68K2" >}}. *(For instance, an airliner flying directly overhead a DME station at 6 nautical miles altitude—about 36,500 ft—reads `6.0 NM` slant range on its DME cockpit display even though its horizontal ground distance is zero!)*

---

## DME Frequencies, Paired VOR/LOC Tuning, and the Built-In Ground Delay

### 1. UHF / L-Band Operating Frequency Range
**The frequency range of Distance Measuring Equipment (DME) is 962 MHz to 1213 MHz** {{< q "3-68K1" >}} (with airborne interrogations spanning $1{,}025\text{–}1{,}150\text{ MHz}$ and ground replies spanning $962\text{–}1{,}213\text{ MHz}$, offset by $\pm 63\text{ MHz}$).

### 2. Automatic Channel Pairing With VOR/LOC
Pilots never have to memorize separate 1,000 MHz DME frequencies! Every civil DME channel is paired one-to-one with its co-located VHF navigation frequency. When the pilot dials in a VHF VOR station or runway ILS Localizer (LOC) on the cockpit NAV radio, **the majority of airborne Distance Measuring Equipment systems automatically tune their transmitter and receiver frequencies to the paired VOR/LOC channel** {{< q "3-68K6" >}}.

### 3. Why the Ground Station Has a Built-In 50-Microsecond Reply Delay
Imagine an aircraft passing very close to a DME ground station—just a few hundred feet away! Round-trip radio travel time would drop to less than 1 microsecond, meaning the reply pulse would slam back into the aircraft's receiver before its own transmitter finished ringing and switched from Transmit back to Receive!

To guarantee clean separation between interrogation and reply even right next to the antenna, every ground DME transponder introduces a standardized **$50\text{-microsecond}$ fixed turnaround delay** (which the airborne DME receiver automatically subtracts before calculating nautical miles!). Therefore, **the DME ground station has a built-in delay between reception of an interrogation and transmission of the reply to allow operation at close range** {{< q "3-68K3" >}}.

{{< diagram src="diagrams/e3-kt68/dme-slant-range-and-delay.svg" caption="Aviation DME slant-range right triangle and 962–1213 MHz pulse timing with the built-in 50 µs ground reply delay (3-68K1–3-68K6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Aviation Frequency Bands Quick Anchor (`3-68K1` vs. later KT 69–72):**
  - **DME:** **962 MHz to 1213 MHz** (`3-68K1`).
  - **VOR:** 108.00–117.95 MHz (`3-69K3`).
  - **ILS Localizer:** 108.10–111.95 MHz (`3-70K1`).
  - **ILS Glideslope:** 329.15–335.00 MHz (common distractor in DME/VOR/LOC questions!).
- **Built-In Delay Purpose (`3-68K3`):** Specifically to allow **operation at close range** (NOT to clear traffic or hook up VOR!).
- **Paired Channel (`3-68K6`):** Always **VOR/LOC** (never marker beacon or glideslope directly!).

{{< pool-quiz >}}
