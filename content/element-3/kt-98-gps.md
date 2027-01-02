---
title: "GPS"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 98
weight: 98
status: "fact-checked"
summary: "GPS space segment (24 satellites, 6 planes at 55°, 12,554 mi, L1/L2 frequencies), 4-satellite fix, and DGPS corrections."
questions:
  - "3-98P1"
  - "3-98P2"
  - "3-98P3"
  - "3-98P4"
  - "3-98P5"
  - "3-98P6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Government GPS.gov / USCG NAVCEN GPS documentation (public domain)"
  - "Original engineering synthesis (public-domain GPS MEO constellation, L1/L2 frequencies, 4-satellite timing, and DGPS)"
---

The **Global Positioning System (GPS)** operates in **Medium Earth Orbit (MEO)**—circling Earth roughly twice per sidereal day between low-flying LEO satellites and stationary equatorial GEO spacecraft—so receivers anywhere on the planet view multiple navigation signals simultaneously. On commercial vessels, GPS feeds continuous latitude, longitude, course, speed, and UTC time over [NMEA]({{< relref "/element-3/kt-89-nmea-data.md" >}}) data buses to chartplotters, ARPA radars, and [DSC]({{< relref "/element-1/kt-01-equipment-requirements.md" >}}) controllers, while also serving aviation flight decks and terrestrial timing networks.

## GPS Constellation Geometry and L-Band Frequencies

Four baseline parameters define the operational GPS space segment:

- **Orbital Altitude:** GPS spacecraft operate in Medium Earth Orbit at an altitude of **12,554 miles** {{< q "3-98P1" >}} (approximately 20,200 km above Earth's surface).
- **Operational Constellation Size:** Although spare satellites are routinely maintained on orbit, the baseline operational GPS constellation consists of **24 satellites** {{< q "3-98P3" >}}.
- **Orbital Plane Geometry:** Those 24 spacecraft are distributed across **six equally spaced orbital planes inclined about 55 degrees to the equator** {{< q "3-98P4" >}}, providing continuous multi-satellite coverage from the equator to the poles.
- **L-Band Carrier Frequencies:** Each GPS satellite broadcasts spread-spectrum navigation signals derived from onboard atomic clocks on two L-band carriers—**L1 at 1575.4 MHz** (1575.42 MHz) and **L2 at 1227.6 MHz** (1227.60 MHz)—making the transmitted GPS frequencies **1227.6 MHz and 1575.4 MHz** {{< q "3-98P2" >}} *(modernized GPS satellites also broadcast a third civil carrier, L5, at 1176.45 MHz)*.

## Four-Satellite Trilateration and Clock Offset

A GPS receiver determines position by measuring the transit time of radio signals traveling at the speed of light from each satellite ($d = c \times \Delta t$). Because electromagnetic waves travel roughly 1 foot per nanosecond ($30\text{ cm/ns}$), even a 1-microsecond offset in a receiver's local quartz oscillator introduces a range error of about 1,000 feet.

Consequently, a receiver cannot simply intersect spheres from three satellites unless its own clock is already synchronized to atomic GPS time. Instead, it must solve simultaneously for four unknowns:

1. **$x$** (latitude or ECEF coordinate)
2. **$y$** (longitude or ECEF coordinate)
3. **$z$** (altitude)
4. **$\Delta t$** (receiver clock bias relative to GPS system time)

Solving for four unknowns requires four independent range equations, meaning **4 satellites** must be received to compute complete three-dimensional position and exact time {{< q "3-98P5" >}}. With only three satellites, a receiver can estimate a 2-D surface fix only by assuming a known altitude such as sea level.

## Differential GPS (DGPS)

Stand-alone GPS signals experience small timing errors as they traverse the ionosphere and troposphere, along with minor orbital ephemeris drift, leaving unaided civil fixes accurate to roughly 3–10 meters. **Differential GPS (DGPS)** narrows that error to under a meter by placing a fixed reference station at a precisely surveyed geographic coordinate. The reference receiver compares its raw GPS-derived fix against its known location, computes real-time local range corrections, and broadcasts them to nearby vessels or aircraft (historically on marine MF radiobeacon bands around 285–325 kHz, or via satellite augmentation). Thus, **DGPS is a system that provides additional correction factors to improve position accuracy** {{< q "3-98P6" >}}.

{{< diagram src="diagrams/e3-kt98/gps-constellation-and-dgps.svg" caption="GPS MEO constellation (24 satellites, 6 planes @ 55°, 12,554 mi, L1/L2 frequencies), 4-satellite trilateration, and DGPS corrections (3-98P1–3-98P6)." >}}

## Quick Exam Checkpoints

- **Constellation Parameters:** **24** baseline satellites {{< q "3-98P3" >}} orbiting at **12,554 miles** {{< q "3-98P1" >}} in **six equally spaced planes inclined ~55° to the equator** {{< q "3-98P4" >}}.
- **Frequencies:** **1227.6 MHz (L2) and 1575.4 MHz (L1)** {{< q "3-98P2" >}}.
- **Four-Satellite Solution:** **4 satellites** are required for complete 3-D position *and* exact time {{< q "3-98P5" >}} because the receiver clock offset adds a fourth unknown alongside $x$, $y$, and $z$.
- **DGPS Purpose:** Stands for **Differential GPS** and supplies **additional correction factors to improve position accuracy** {{< q "3-98P6" >}}.

{{< pool-quiz >}}
