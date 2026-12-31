---
title: "Low Earth Orbit Systems"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 95
weight: 95
status: "draft"
summary: "Low Earth Orbit satellite systems: Iridium voice/data specifications and COSPAS-SARSAT 406 MHz Doppler positioning."
questions:
  - "3-95P1"
  - "3-95P2"
  - "3-95P3"
  - "3-95P4"
  - "3-95P5"
  - "3-95P6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "USCG NAVCEN / COSPAS-SARSAT public documentation (public domain)"
  - "Original engineering synthesis (public-domain LEO satellite orbital & Doppler positioning physics)"
---

## Overview & Commercial Radio Context

Geostationary satellites parked 22,200 miles over the equator cannot see ships or aircraft sailing near the North and South Poles, and their extreme distance requires larger antennas and introduces noticeable quarter-second voice delays. **Low Earth Orbit (LEO)** satellite constellations solve both problems by orbiting just a few hundred miles overhead in steep polar paths—providing true pole-to-pole coverage for handheld satellite phones (**Iridium**) and powering the international search-and-rescue satellite network (**COSPAS-SARSAT**) that tracks 406 MHz EPIRBs and ELTs!

---

## 1. The Iridium LEO Satellite Communications System

Unlike geostationary maritime satellites (INMARSAT), **Iridium** operates a constellation of 66 active cross-linked satellites in 6 near-polar orbital planes sweeping continuously from pole to pole—allowing compact handheld satellite telephones to communicate anywhere on Earth, including the Arctic and Antarctic!

Master the four benchmark Iridium specifications tested in the Element 3 pool:

1. **Orbiting Altitude (`3-95P1`):** **The orbiting altitude of the Iridium satellite communications system is 485 miles** {{< q "3-95P1" >}} (~780 km—contrast with GPS at ~12,554 miles in MEO and INMARSAT at ~22,177 miles in GEO!).
2. **Telephone & Messaging Frequency Band (`3-95P2`):** **The frequency band used by the Iridium system for telephone and messaging is 1616 – 1626 MHz** {{< q "3-95P2" >}} (L-band, right next to GPS L1 and INMARSAT L-band!).
3. **Classic Voice & Data Services (`3-95P3`):** **The services provided by the Iridium system (original baseline architecture tested on Element 3) are digital voice and data at 2.4 kbps** {{< q "3-95P3" >}}.
4. **Spot-Beam Footprint Architecture (`3-95P4`):** Each Iridium satellite projects an array of honeycomb-like directional **spot beams** down onto the Earth's surface to reuse frequencies efficiently and provide strong handheld signal margins. Specifically, among the four statements in `3-95P4` (eliminating false orbital-plane/inclination/period distractors), **the true statement about the Iridium system is that there are 48 spot beams per satellite with a footprint of 30 miles in diameter** {{< q "3-95P4" >}}. *(Note: Each Iridium satellite does indeed project 48 spot beams—and Choice A is the exact official FCC Element 3 answer key!)*

---

## 2. The COSPAS-SARSAT Polar Search & Rescue System

**COSPAS-SARSAT** (a joint international humanitarian search-and-rescue satellite network originally founded by the U.S., Canada, France, and the USSR/Russia) continuously sweeps the entire globe listening for maritime EPIRBs, aviation ELTs, and Personal Locator Beacons (PLBs).

* **Primary Function (`3-95P5`):** While early COSPAS-SARSAT satellites also listened on legacy analog 121.5 MHz, satellite processing of 121.5 MHz was discontinued in 2009—leaving digital 406 MHz as the sole satellite alerting channel! Formally, **the main function of the COSPAS-SARSAT satellite system is to monitor 406 MHz for distress calls from EPIRBs** {{< q "3-95P5" >}}.
* **How a Single LEO Satellite Pinpoints a Non-GPS EPIRB (`3-95P6`):** Even if an older 406 MHz EPIRB has *no* built-in GPS receiver at all, a single polar-orbiting LEO COSPAS-SARSAT satellite flying overhead at ~16,000 mph can still locate the ship within a couple of nautical miles! How? Think of a train whistle sounding higher-pitched as it races toward you and lower-pitched as it pulls away (**Doppler shift**)! As the fast-moving satellite arcs across the sky over the floating EPIRB, it records the tiny frequency shift of successive 406 MHz bursts at multiple points along its orbit and relays them to a ground **Local User Terminal (LUT)**, which calculates the beacon's exact latitude and longitude from the Doppler curve!
  - Formally, **the COSPAS-SARSAT satellite system determines the position of a ship in distress by measuring the Doppler shift of the 406 MHz signal taken at several different points in its orbit** {{< q "3-95P6" >}}.

{{< diagram src="diagrams/e3-kt95/leo-iridium-and-cospas-sarsat.svg" caption="Iridium LEO constellation (485 mi, 1616–1626 MHz, 48 spot beams, 2.4 kbps) and COSPAS-SARSAT 406 MHz Doppler shift locating (3-95P1–3-95P6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Compare All Three Satellite Altitudes Across Subelement P:**
  - **Iridium (LEO):** **485 miles** (`3-95P1`).
  - **GPS (MEO):** **12,554 miles** (`3-98P1`).
  - **INMARSAT (GEO):** **22,177 miles** (`3-96P1`).
- **Iridium Frequency & Data Rate (`3-95P2`, `3-95P3`):** **1616–1626 MHz**, **Digital voice and Data at 2.4 kbps** (not analog, not 9.6 kbps!).
- **COSPAS-SARSAT Position Method (`3-95P6`):** Uses **Doppler shift of the 406 MHz signal** measured by a single moving LEO satellite (NOT two satellites simultaneously, and EPIRBs don't always carry GPS!).

{{< pool-quiz >}}
