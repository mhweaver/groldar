---
title: "Distance Measuring Equipment"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 68
weight: 68
status: "ai-reviewed"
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
  - "47 CFR Part 87 — Aviation Services (§ 87.73)"
  - "FAA Instrument Flying Handbook (FAA-H-8083-15B) and Aviation Maintenance Technician Handbook (public domain)"

---

**Distance Measuring Equipment (DME)** is a UHF pulse-ranging navigation aid used aboard commercial aircraft under **47 CFR Part 87** to measure continuous nautical-mile distance to a ground VORTAC, VOR/DME, or ILS/DME station. Whereas passive navigation receivers only listen to ground broadcasts, DME operates as an active two-way transponder link whose round-trip pulse timing resembles secondary [RADAR]({{< relref "/element-3/kt-90-radar-theory.md" >}}).

## How DME Measures Distance: Round-Trip Time and Slant Range

Using the [pulse-modulation]({{< relref "/element-3/kt-59-pulse-modulation.md" >}}) timing principles introduced earlier, a DME interrogator and ground transponder complete a rapid three-step exchange:

1. The aircraft's airborne DME transceiver transmits pairs of sharp UHF interrogation pulses down to the selected ground transponder.
2. The ground DME transponder receives those pulses, waits a precise fixed delay, shifts frequency by $63\text{ MHz}$, and transmits a matching reply pulse pair back to the aircraft.
3. The airborne DME unit measures the elapsed round-trip travel time (at roughly $12.36\ \mu\text{s}$ per nautical mile round-trip) and displays the distance continuously in nautical miles.

Because radio waves propagate at a known, nearly constant speed through the atmosphere, the measurable round-trip travel time from aircraft to a selected VORTAC station and back converts directly into nautical-mile distance—the defining operating principle of **Distance Measuring Equipment (DME)** {{< q "3-68K4" >}} {{< q "3-68K5" >}}.

### Slant Range vs. Ground Distance
Because radio waves travel along a straight diagonal path from an aircraft at cruising altitude down to the ground antenna—forming the hypotenuse of a right triangle—DME does *not* measure flat horizontal ground distance. The distance measured by DME from the aircraft to the ground station is called **slant range** {{< q "3-68K2" >}}. For example, an aircraft flying directly overhead a DME station at an altitude of 6 nautical miles (roughly 36,500 ft) reads `6.0 NM` slant range on its cockpit display even though its horizontal ground distance over the station is zero.

## DME Frequencies, Paired VOR/LOC Tuning, and the Built-In Ground Delay

### 1. UHF / L-Band Operating Frequency Range
DME operates across the **962 MHz to 1213 MHz** UHF/L-band range {{< q "3-68K1" >}}, with airborne interrogations spanning $1{,}025\text{–}1{,}150\text{ MHz}$ and ground replies spanning $962\text{–}1{,}213\text{ MHz}$ (offset by $\pm 63\text{ MHz}$).

### 2. Automatic Channel Pairing With VOR/LOC
Pilots do not need to tune 1,000 MHz DME channels manually, because every civil DME channel is paired one-to-one with a co-located VHF navigation frequency. When the flight crew selects a VHF [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}) station or runway [ILS Localizer (LOC)]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}) on the cockpit NAV radio, most airborne DME systems automatically tune their transmitter and receiver frequencies to the paired **VOR/LOC** channel {{< q "3-68K6" >}}.

### 3. Why the Ground Station Has a Built-In 50-Microsecond Reply Delay
When an aircraft passes within a few hundred feet of a DME ground station, round-trip RF travel time drops below $1\ \mu\text{s}$. Without a delay, the ground reply pulse would arrive back at the aircraft before its own transmitter finished ringing and switched from transmit back to receive.

To guarantee clean separation between interrogation and reply even directly overhead the station, every ground DME transponder inserts a standardized $50\text{-microsecond}$ fixed turnaround delay (on standard X-mode channels; Y-mode channels delay the first pulse by $56\ \mu\text{s}$ and the second by $50\ \mu\text{s}$, shortening pulse spacing from $36\ \mu\text{s}$ to $30\ \mu\text{s}$), which the airborne receiver subtracts before displaying nautical miles. That built-in reply delay allows **operation at close range** {{< q "3-68K3" >}}.

{{< diagram src="diagrams/e3-kt68/dme-slant-range-and-delay.svg" caption="Aviation DME slant-range right triangle and 962–1213 MHz pulse timing with the built-in 50 µs ground reply delay (3-68K1–3-68K6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| DME operating band | UHF/L-band: 962 MHz to 1213 MHz | {{< q "3-68K1" >}} |
| Distance geometry | Measures diagonal slant range, not ground distance | {{< q "3-68K2" >}} |
| 50 µs ground reply delay | Enables reliable operation at close range | {{< q "3-68K3" >}} |
| Round-trip timing principle | Measures signal travel time to and from a VORTAC | {{< q "3-68K4" >}}, {{< q "3-68K5" >}} |
| Automatic channel pairing | Pairs automatically with the selected VOR/LOC channel | {{< q "3-68K6" >}} |

{{< pool-quiz >}}
