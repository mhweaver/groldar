---
title: "Low Earth Orbit Systems"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 95
weight: 95
status: "ai-reviewed"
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
  - "U.S. Government GPS.gov — Space Segment and Augmentation Overview"

---

Geostationary satellites parked 22,236 miles (35,786 km) over the equator cannot reach vessels or aircraft operating near the North and South Poles, and their extreme path length requires higher antenna gain and introduces roughly a quarter-second of propagation delay. **Low Earth Orbit (LEO)** satellite constellations overcome both limitations by flying just a few hundred miles overhead in steep near-polar paths—providing pole-to-pole coverage for handheld **Iridium** telephones and powering the **COSPAS-SARSAT** search-and-rescue network that monitors 406 MHz emergency beacons.

## The Iridium LEO Satellite Communications System

Unlike geostationary maritime satellites covered in [INMARSAT Communications Systems-1]({{< relref "/element-3/kt-96-inmarsat-communications-systems-1.md" >}}), **Iridium** operates a constellation of 66 active cross-linked satellites across six near-polar orbital planes ($\approx 86^\circ$ inclination), each completing an orbit roughly every **100 minutes** as it sweeps continuously from pole to pole. Orbiting at an altitude of **485 miles** {{< q "3-95P1" >}} (about 780 km—far lower than [GPS]({{< relref "/element-3/kt-98-gps.md" >}}) in Medium Earth Orbit at 12,554 miles or INMARSAT in geostationary orbit at 22,236 miles, listed as 22,177 miles in the pool), the spacecraft pass close enough for compact handheld transceivers to close the link reliably anywhere on Earth, including the Arctic and Antarctic.

For subscriber voice and messaging links, Iridium operates in the L-band segment from **1616 to 1626 MHz** {{< q "3-95P2" >}} *(1616–1626.5 MHz in current ITU/FCC allocations)*, carrying baseline **digital voice and data** at **2.4 kbps** {{< q "3-95P3" >}}. To reuse that narrow band efficiently while maintaining strong link margins for small handheld whips, each satellite projects a honeycomb of **48 spot beams**, listed in legacy FCC pool text as covering a **30-mile** diameter footprint {{< q "3-95P4" >}} *(physically, 48 beams span a ~4,500 km / ~2,800 mi service footprint from 780 km altitude, so each beam is roughly **300–400 miles / 600–700 km** wide—a 30-mile footprint is off by an order of magnitude)*.

## The COSPAS-SARSAT Polar Search and Rescue System

**COSPAS-SARSAT** is an international humanitarian search-and-rescue satellite network originally founded by the United States, Canada, France, and the former Soviet Union to relay distress alerts from maritime [EPIRBs]({{< relref "/element-1/kt-21-epirbs.md" >}}), aviation Emergency Locator Transmitters (ELTs), and Personal Locator Beacons (PLBs). Although legacy satellites once processed analog 121.5 MHz signals, satellite monitoring of 121.5 MHz ended in 2009; the system's core mission is monitoring **406 MHz** for EPIRB distress calls {{< q "3-95P5" >}}.

Even when a 406 MHz EPIRB carries no internal GPS receiver, a single polar-orbiting LEO satellite passing overhead can pinpoint the beacon within a couple of nautical miles. Much like a passing train whistle dropping in pitch, the spacecraft's high orbital speed imposes a measurable **Doppler shift** on the beacon's carrier. Sampling that Doppler shift at several points along the satellite's orbit and forwarding the measurements to a ground Local User Terminal (LUT) determines the distressed vessel's **beacon position** {{< q "3-95P6" >}}.

{{< diagram src="diagrams/e3-kt95/leo-iridium-and-cospas-sarsat.svg" caption="Iridium LEO constellation (485 mi, 1616–1626 MHz, 48 spot beams, 2.4 kbps) and COSPAS-SARSAT 406 MHz Doppler shift locating (3-95P1–3-95P6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Iridium orbital altitude | **485 miles** (LEO; cf. GPS 12,554 mi, INMARSAT 22,177 mi) | {{< q "3-95P1" >}} |
| Iridium frequency band | **1616–1626 MHz** (L-band) | {{< q "3-95P2" >}} |
| Iridium baseline service | **Digital voice & data** at **2.4 kbps** | {{< q "3-95P3" >}} |
| Iridium spot beams | **48 beams/satellite**, **30-mile** pool figure *(actually ~300–400 mi)* | {{< q "3-95P4" >}} |
| COSPAS-SARSAT channel | Monitors **406 MHz** for EPIRB alerts | {{< q "3-95P5" >}} |
| COSPAS-SARSAT locating | **Doppler shift** measured along one satellite's orbit | {{< q "3-95P6" >}} |

{{< pool-quiz >}}

