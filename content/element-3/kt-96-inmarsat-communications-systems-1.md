---
title: "INMARSAT Communications Systems-1"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 96
weight: 96
status: "fact-checked"
summary: "INMARSAT geostationary ocean regions, coverage limits (~70°N–70°S), INMARSAT-C/B basics, and line-of-sight obstructions."
questions:
  - "3-96P1"
  - "3-96P2"
  - "3-96P3"
  - "3-96P4"
  - "3-96P5"
  - "3-96P6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "USCG NAVCEN GMDSS Systems Documentation (public domain)"
  - "Original engineering synthesis (public-domain geostationary maritime satellite orbital mechanics)"
---

**INMARSAT** provides the primary geostationary satellite communications backbone for [GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}}) Sea Area A3, linking vessels across the Atlantic, Pacific, and Indian Oceans to shore telephone networks, data services, and Rescue Coordination Centers. Because geostationary spacecraft orbit in the equatorial plane at the same angular rate as Earth's rotation, each satellite appears fixed over a single longitude, allowing a vessel's Ship Earth Station (SES) to maintain a continuous link across an ocean transit.

## Geostationary Orbit Altitude, Ocean Regions, and Coverage Limits

### Geostationary Altitude
To complete one circular orbit in one sidereal day (23 hours, 56 minutes, 4 seconds) and remain stationary above an equatorial point, a satellite orbits roughly 35,786 km (about 22,236 statute miles) up—commonly cited in maritime radio references as **22,177 miles** {{< q "3-96P1" >}}.

### The Four Classic INMARSAT Ocean Regions
INMARSAT historically organized global maritime coverage into four overlapping equatorial ocean regions, dividing the busy Atlantic into East and West footprints alongside the Pacific and Indian Oceans: **AOR-E** at $15.5^\circ\text{ W}$, **AOR-W** at $54^\circ\text{ W}$, **POR** at $178^\circ\text{ E}$, and **IOR** at $64.5^\circ\text{ E}$ {{< q "3-96P2" >}}.

### Coverage Limits in Navigable Waters
Because geostationary satellites sit above the equator, usable elevation angles drop below roughly $5^\circ\text{–}10^\circ$ beyond about $70^\circ\text{–}76^\circ$ North and South latitude (the geometric horizon lies at $81.3^\circ$). Equatorial GEO spacecraft do *not* cover the extreme polar regions (GMDSS Sea Area A4, where [Low Earth Orbit Systems]({{< relref "/element-3/kt-95-low-earth-orbit-systems.md" >}}) take over). Instead, INMARSAT serves vessels across nearly all **navigable waters** {{< q "3-96P5" >}}, defining GMDSS Sea Area A3.

## Ship Earth Station Hardware and Link Obstructions

Different maritime services place different demands on Ship Earth Station (SES) antennas and signal processing, compared side by side in [INMARSAT Communications Systems-2]({{< relref "/element-3/kt-97-inmarsat-communications-systems-2.md" >}}). Because **INMARSAT-C** carries low-rate store-and-forward text, data, and distress alerts rather than real-time voice, it skips a stabilized directional dish in favor of a compact **omnidirectional** masthead dome {{< q "3-96P3" >}} that maintains contact regardless of ship heading, roll, or pitch.

Stepping up from older analog FM INMARSAT-A terminals, **INMARSAT-B** conserves satellite power and transponder bandwidth by converting speech digitally using **CODECs** to digitize voice {{< q "3-96P4" >}}. Because L-band microwave satellite signals (roughly 1.5–1.6 GHz) travel strictly line-of-sight, an INMARSAT-B link drops out whenever a mast, funnel, or crane introduces an **obstruction**, when a **low-elevation satellite** dips below the local horizon, or when the vessel sails **beyond the coverage radius** into high polar latitudes {{< q "3-96P6" >}}.

{{< diagram src="diagrams/e3-kt96/inmarsat-geo-ocean-regions.svg" caption="INMARSAT geostationary ring at 22,177 miles: AOR-W (54°W), AOR-E (15.5°W), IOR (64.5°E), POR (178°E), 70°N–70°S coverage, and link blockage (3-96P1–3-96P6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Geostationary altitude | **22,177 miles** above equator | {{< q "3-96P1" >}} |
| Four ocean regions | AOR-E **15.5°W**, AOR-W **54°W**, POR **178°E**, IOR **64.5°E** | {{< q "3-96P2" >}} |
| INMARSAT-C antenna | Compact **omnidirectional** dome | {{< q "3-96P3" >}} |
| INMARSAT-B voice | **CODECs** digitize speech | {{< q "3-96P4" >}} |
| Coverage extent | Nearly all **navigable waters** (excludes poles) | {{< q "3-96P5" >}} |
| Link blockage causes | Mast **obstruction**, **low elevation**, or **outside footprint** | {{< q "3-96P6" >}} |

{{< pool-quiz >}}

