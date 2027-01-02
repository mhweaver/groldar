---
title: "Subelement O: RADAR"
element: 3
subelement: "O"
subelement_title: "RADAR"
weight: 15
status: "fact-checked"
summary: "An architectural bridge into marine pulse radar—connecting echo-delay ranging, pulse-width and PRR trade-offs, microwave waveguides and slotted arrays, core subsystems, and shipboard safety."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement O: Key Topics 90–94)"
  - "47 CFR Part 80 (§ 80.169 — Operators required to adjust transmitters or radar)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"
---

Even though internally servicing shipboard navigation radar requires adding the [Element 8 Ship Radar Endorsement]({{< relref "/element-8/_index.md" >}}) under **47 CFR § 80.169**, every GROL technician encounters marine radar on commercial vessels—interfacing with bridge NMEA and gyro networks, sharing masts and power buses, and managing microwave radiation hazards for personnel working aloft. Subelement O (**Key Topics 90 through 94**) establishes the system-level foundation of marine pulse radar and serves as the direct conceptual bridge to Element 8.

## The Pulse-Echo-Display Loop

Unlike continuous-wave voice radios, marine navigation radar uses brief microwave bursts to paint a live map of coastlines, buoys, and surrounding traffic. These five Key Topics are grouped thematically—timing physics first (KT 90 and KT 92), microwave hardware and antennas next (KT 91 and KT 93), and shipboard operation and safety last (KT 94):

### 1. Time Equals Distance — And the Timing Trade-Off (KT 90, KT 92)

Radio waves travel at a constant speed, so measuring the round-trip travel time of a reflected SHF microwave pulse yields exact target range—roughly **12.346 µs per nautical mile** in standard marine ranging problems *(exact speed of light gives 12.355 µs/NM, often rounded to 12.36 µs/NM; see [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}}))*. That timing physics creates a fundamental design trade-off across range scales (explored in [Range, Pulse Width & Repetition Rate]({{< relref "/element-3/kt-92-range-pulse-width-repetition-rate.md" >}})):

- On **short range scales** (harbors and congested channels), the radar uses **narrow pulse widths** so closely spaced boats do not blur into one echo, paired with a **high pulse repetition rate (PRR)** to refresh targets rapidly.
- On **long range scales** (open ocean), the radar switches to **wider pulses** to place more energy onto distant targets and a **lower PRR** so faraway echoes have enough listening time to return before the next transmit pulse fires.

### 2. Moving Kilowatts of Microwaves Around a Closed Loop (KT 91, KT 93)

Generating and routing SHF pulses requires microwave hardware very different from VHF coax and transistors. Inside the transmitter-receiver core ([Components]({{< relref "/element-3/kt-91-components.md" >}})), a **magnetron** produces high-power microwave bursts, a **duplexer/circulator and TR/ATR switch** lets transmitter and receiver safely share one antenna without damaging the receiver front end, a **synchro** reports antenna azimuth to the display, DSP sharpens weak echoes, and a resonant **echo box** verifies overall system health.

To carry those microwave bursts up the mast without heavy coaxial loss, energy travels through hollow **rectangular waveguides** excited by probes or J-hooks into a rotating **slotted waveguide array** ([Antennas & Waveguides]({{< relref "/element-3/kt-93-antennas-waveguides.md" >}})). Because horizontal aperture width directly controls horizontal beamwidth and gain, a wider scanner separates side-by-side targets more sharply—just as doubling operating frequency sharpens a parabolic dish's beam.

### 3. Hardware Care, Collision Avoidance, and Microwave Safety (KT 94)

[RADAR Equipment]({{< relref "/element-3/kt-94-radar-equipment.md" >}}) places radar hardware back onto a working vessel: protecting sensitive microwave tubes (**magnetrons** and magnetically focused **TWTs**), feeding speed, heading, and GPS inputs into **ARPA** collision-avoidance processors, and respecting microwave beam hazards—introducing the occupational/controlled RF power-density limit (**5.0 mW/cm²**, versus 1.0 mW/cm² for the general public) that ties directly into the formal exposure limits of [Subelement Q]({{< relref "/element-3/subelement-q/_index.md" >}}).

## Three Relationships That Govern Every Pulse Radar

Across Key Topics 90–94, nearly every design choice traces back to three linked trade-offs: *pulse width controls minimum range and range resolution, PRR controls maximum unambiguous range, and antenna width controls bearing resolution*. Keeping that cause-and-effect chain in focus turns Element 3's radar systems into intuitive engineering and gives you a solid head start if you continue on to Element 8.

