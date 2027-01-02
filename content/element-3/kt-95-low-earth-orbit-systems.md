---
title: "Low Earth Orbit Systems"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 95
weight: 95
status: "fact-checked"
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

Geostationary satellites parked 22,200 miles over the equator cannot reach vessels or aircraft operating near the North and South Poles, and their extreme path length requires higher antenna gain and introduces roughly a quarter-second of propagation delay. **Low Earth Orbit (LEO)** satellite constellations overcome both limitations by flying just a few hundred miles overhead in steep near-polar paths—providing pole-to-pole coverage for handheld **Iridium** telephones and powering the **COSPAS-SARSAT** search-and-rescue network that monitors 406 MHz emergency beacons.

## The Iridium LEO Satellite Communications System

Unlike geostationary maritime satellites covered in [INMARSAT Communications Systems-1]({{< relref "/element-3/kt-96-inmarsat-communications-systems-1.md" >}}), **Iridium** operates a constellation of 66 active cross-linked satellites across six near-polar orbital planes ($\approx 86^\circ$ inclination), each completing an orbit roughly every **100 minutes** as it sweeps continuously from pole to pole. Because the spacecraft pass close to Earth, compact handheld transceivers can close the link reliably anywhere on the globe, including the Arctic and Antarctic.

Four baseline Iridium specifications define the system in the Element 3 pool:

1. **Orbital Altitude:** Iridium satellites orbit at an altitude of **485 miles** {{< q "3-95P1" >}} (approximately 780 km—much closer to Earth than [GPS]({{< relref "/element-3/kt-98-gps.md" >}}) in Medium Earth Orbit at 12,554 miles or INMARSAT in geostationary orbit at 22,177 miles).
2. **Telephone and Messaging Frequency Band:** For subscriber voice and messaging links, the Iridium system operates in the L-band segment from **1616 to 1626 MHz** {{< q "3-95P2" >}} *(1616–1626.5 MHz in current ITU/FCC allocations)*.
3. **Baseline Services and Data Rate:** Within the classic architecture tested on Element 3, Iridium provides **digital voice and data at 2.4 kbps** {{< q "3-95P3" >}}.
4. **Spot-Beam Footprint Architecture:** To reuse spectrum efficiently and maintain strong link margins for small handheld antennas, each Iridium spacecraft projects a honeycomb pattern of **48 spot beams per satellite, each with a footprint 30 miles in diameter** {{< q "3-95P4" >}}.

## The COSPAS-SARSAT Polar Search and Rescue System

**COSPAS-SARSAT** is an international humanitarian search-and-rescue satellite network originally founded by the United States, Canada, France, and the former Soviet Union to relay distress alerts from maritime [EPIRBs]({{< relref "/element-1/kt-21-epirbs.md" >}}), aviation Emergency Locator Transmitters (ELTs), and Personal Locator Beacons (PLBs).

- **Primary Monitoring Channel:** Although legacy satellites once processed analog 121.5 MHz signals, satellite processing of 121.5 MHz ceased in 2009. The main function of the COSPAS-SARSAT satellite system is to **monitor 406 MHz for distress calls from EPIRBs** {{< q "3-95P5" >}}.
- **Doppler Position Determination:** Even when a 406 MHz EPIRB has no internal GPS receiver, a single polar-orbiting LEO satellite passing overhead can still pinpoint the beacon within a couple of nautical miles. Just as a passing train whistle shifts from higher to lower pitch, the high orbital velocity of the spacecraft produces a measurable **Doppler shift** on the beacon's carrier. By measuring the Doppler shift of the 406 MHz bursts at several different points along its orbit and forwarding those measurements to a ground Local User Terminal (LUT), the system computes the distressed vessel's position {{< q "3-95P6" >}}.

{{< diagram src="diagrams/e3-kt95/leo-iridium-and-cospas-sarsat.svg" caption="Iridium LEO constellation (485 mi, 1616–1626 MHz, 48 spot beams, 2.4 kbps) and COSPAS-SARSAT 406 MHz Doppler shift locating (3-95P1–3-95P6)." >}}

## Quick Exam Checkpoints

- **Orbital Regime Altitudes:** Iridium (LEO) orbits at **485 miles** {{< q "3-95P1" >}}, compared with GPS (MEO) at 12,554 miles and INMARSAT (GEO) at 22,177 miles.
- **Iridium Link Parameters:** Uses **1616–1626 MHz** {{< q "3-95P2" >}}, delivers **digital voice and data at 2.4 kbps** {{< q "3-95P3" >}}, and projects **48 spot beams** per satellite with **30-mile** footprints {{< q "3-95P4" >}}.
- **COSPAS-SARSAT Alerting:** Monitors **406 MHz** for EPIRB distress alerts {{< q "3-95P5" >}}.
- **COSPAS-SARSAT Locating Method:** Determines beacon position from the **Doppler shift** of the 406 MHz signal measured at several points along a single satellite's orbit—not by requiring two satellites simultaneously or assuming every EPIRB transmits GPS coordinates {{< q "3-95P6" >}}.

{{< pool-quiz >}}
