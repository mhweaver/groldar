---
title: "GPS"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 98
weight: 98
status: "draft"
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

## Overview & Commercial Radio Context

The **Global Positioning System (GPS)** feeds precise latitude, longitude, altitude, speed, and nanosecond UTC time to shipboard DSC distress radios, ARPA radars, chartplotters, aviation FMS flight decks, and even cellular base-station timing references! Unlike low-flying LEO satellites (485 miles) or stationary equatorial GEO satellites (22,177 miles), GPS operates in **Medium Earth Orbit (MEO)**—circling Earth twice every sidereal day so every point on the planet sees multiple satellites overhead simultaneously.

---

## GPS Constellation Geometry & L-Band Frequencies

Memorize the four core baseline specifications of the operational GPS space segment:

1. **Orbiting Altitude (`3-98P1`):** GPS satellites orbit at **12,554 miles** {{< q "3-98P1" >}} (~20,200 km above Earth's surface—right in Medium Earth Orbit, halfway between LEO and GEO!).
2. **Baseline Operational Constellation Size (`3-98P3`):** While the U.S. Space Force flies extra on-orbit spares, the nominal baseline constellation specifies **24 GPS satellites normally in operation** {{< q "3-98P3" >}}.
3. **Orbital Plane Geometry (`3-98P4`):** Those 24 satellites are distributed (4 baseline satellites per ring) across **six orbital planes equally spaced (60° apart) and inclined about 55 degrees to the equator** {{< q "3-98P4" >}}—guaranteeing that at least 4 to 8 satellites stay above the horizon simultaneously from every point on Earth, from the equator to the poles!
4. **Dual L-Band Transmitted Frequencies (`3-98P2`):** Every GPS satellite broadcasts Direct-Sequence Spread Spectrum (DSSS) navigation signals on two precision atomic-clock-derived L-band carriers:
   - **L1 (Primary Civil + Military):** **$1{,}575.42\text{ MHz}$** ($154 \times 10.23\text{ MHz}$)
   - **L2 (Dual-Frequency Ionospheric Correction + Military):** **$1{,}227.60\text{ MHz}$** ($120 \times 10.23\text{ MHz}$)
   - Those two broadcast carriers are **1227.6 MHz and 1575.4 MHz** {{< q "3-98P2" >}}.

---

## Why 4 Satellites Are Required for Complete Position & Time (`3-98P5`)

GPS calculates your position by **trilateration**: measuring the tiny millisecond transit time of radio signals traveling at the speed of light from each satellite to your receiver ($d = c \times \Delta t$). Because light travels roughly **1 foot per nanosecond** ($30\text{ cm/ns}$), even a tiny 1-microsecond error in your handheld GPS receiver's cheap quartz clock would throw your computed position off by **1,000 feet**!

Therefore, a GPS receiver must solve for **four** simultaneous mathematical unknowns:
1. **X** (Latitude)
2. **Y** (Longitude)
3. **Z** (Altitude)
4. **$\Delta t$** (Receiver clock offset error relative to GPS atomic time!)

From basic algebra, solving for **4 unknowns** requires **4 independent equations**—meaning **4 satellites must be received to provide complete 3-D position and exact time** {{< q "3-98P5" >}}! *(With only 3 satellites, a receiver can estimate a rough 2-D surface fix only by assuming a known fixed altitude like sea level!)*

---

## Differential GPS (DGPS) (`3-98P6`)

Even with atomic clocks aboard the satellites, GPS signals suffer tiny slowing delays as they pass through Earth's shifting ionosphere and troposphere, plus slight satellite orbital drift—leaving standard stand-alone GPS accurate to roughly 3–10 meters.

**Differential GPS (DGPS)** installs a fixed ground **reference station** at an *exact, professionally surveyed* latitude and longitude. That reference station compares its raw GPS-computed position against its true surveyed position, calculates the exact real-time local error vector ("correction factors"), and broadcasts those corrections to nearby ships and aircraft (historically via coastal MF radiobeacons around 285–325 kHz, or via satellite WAAS/SBAS), sharpening accuracy down to **under 1 meter**!

Formally, **DGPS is a system to provide additional correction factors to improve position accuracy** {{< q "3-98P6" >}}.

{{< diagram src="diagrams/e3-kt98/gps-constellation-and-dgps.svg" caption="GPS MEO constellation (24 satellites, 6 planes @ 55°, 12,554 mi, L1/L2 frequencies), 4-satellite trilateration, and DGPS corrections (3-98P1–3-98P6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Four Satellites, Not Three (`3-98P5`):** Complete 3D position AND time requires **4** satellites (solving for $x, y, z, \text{and clock bias } t$).
- **All Six GPS Numbers at a Glance:** Altitude = **12,554 mi** (`3-98P1`); Freqs = **1227.6 & 1575.4 MHz** (`3-98P2`); Active Count = **24** (`3-98P3`); Orbits = **6 planes @ 55°** (`3-98P4`); Required for fix + time = **4** (`3-98P5`).
- **DGPS Meaning (`3-98P6`):** Stands for **Differential** GPS (NOT "Digital Ground Position System"!)—provides **additional correction factors to improve position accuracy**.

{{< pool-quiz >}}
