---
title: "Subelement P: Satellite"
element: 3
subelement: "P"
subelement_title: "Satellite"
weight: 16
status: "ai-reviewed"
summary: "How orbital altitude—LEO, MEO, and GEO—shapes coverage, Doppler locating, antenna tracking, and service capabilities across Iridium, COSPAS-SARSAT, INMARSAT, and GPS."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement P: Key Topics 95–98)"
  - "USCG NAVCEN — GMDSS Satellite Systems (INMARSAT and COSPAS-SARSAT) and GPS Documentation"
  - "U.S. Government GPS.gov — Space Segment and Augmentation Overview"
---

VHF radio stops at the horizon, and HF skywaves rise and fall with ionospheric storms and day-night cycles. **Satellite systems** overcome both limits by placing repeaters and precision atomic clocks in space—delivering dependable worldwide communications, automated distress locating, and meter-level navigation. Subelement P (**Key Topics 95 through 98**) ties commercial satellite communications and navigation together around one organizing principle: **how orbital altitude dictates what a system can and cannot do**.

## Orbital Regimes at a Glance

Compare the three orbital altitudes across these four Key Topics to see why no single satellite architecture handles every maritime and aviation job:

### 1. Low Earth Orbit (LEO) — Low Latency, Polar Reach, and Doppler Locating
In [Low Earth Orbit Systems]({{< relref "/element-3/kt-95-low-earth-orbit-systems.md" >}}), satellites orbiting only a few hundred miles up require much less transmitter power and introduce minimal signal delay—making compact **Iridium** voice and data handsets practical anywhere on Earth, including the polar regions. Because LEO spacecraft sweep rapidly across the sky, their radio carriers exhibit strong **Doppler shift** relative to a transmitter on the ground. **COSPAS-SARSAT** turns that orbital physics into a lifesaving tool, computing the geographic position of a 406 MHz EPIRB from Doppler curves even if the beacon carries no GPS receiver.

### 2. Geostationary Orbit (GEO) — Fixed Sky Coverage and the INMARSAT Family
At roughly 22,236 miles above the equator, a satellite orbits once per sidereal day (23 h 56 m 4 s) and appears stationary over a fixed ocean region. **INMARSAT** uses this geostationary geometry so ships can maintain continuous communications without chasing fast overhead passes. As detailed in [INMARSAT Communications Systems-1]({{< relref "/element-3/kt-96-inmarsat-communications-systems-1.md" >}}), that convenience comes with clear physical boundaries: usable elevation angles fall low around **70°N and 70°S** (leaving polar seas uncovered), and shipboard masts, funnels, or cranes that block direct **line of sight** will shadow the satellite link. Within that shared GEO footprint, [INMARSAT Communications Systems-2]({{< relref "/element-3/kt-97-inmarsat-communications-systems-2.md" >}}) connects the maritime terminal lineup—from omnidirectional, store-and-forward **INMARSAT-C** safety terminals up through **Mini-M**, **INMARSAT-M**, and stabilized higher-speed **B, M4, and Fleet** data systems—showing how antenna gain and bandwidth scale with service demands.

### 3. Medium Earth Orbit (MEO) — Precision Timing and Positioning
Sitting between LEO and GEO at roughly **12,554 miles** across six orbital planes inclined at 55°, the 24-satellite [GPS]({{< relref "/element-3/kt-98-gps.md" >}}) constellation provides continuous multi-satellite geometry everywhere on Earth. By measuring exact signal arrival times on the L1 and L2 frequencies from at least **four satellites**, a receiver solves simultaneously for latitude, longitude, altitude, and its own clock offset—and ground-referenced **Differential GPS (DGPS)** broadcasts tighten that fix even further for harbor navigation.

## Links Back to the Bridge

Every orbital layer feeds equipment already sitting in the ship's wheelhouse: LEO Doppler links straight back to [COSPAS-SARSAT EPIRBs]({{< relref "/element-1/kt-21-epirbs.md" >}}) in Element 1 and Subelement N, GEO line-of-sight shadowing mirrors the mast-siting concerns of radar and VHF antennas, and GPS timing supplies the [NMEA]({{< relref "/element-3/kt-89-nmea-data.md" >}}) position streams required by marine DSC radios and ARPA displays.

