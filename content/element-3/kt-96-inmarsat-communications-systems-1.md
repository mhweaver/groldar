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
To complete one circular orbit in one sidereal day (23 hours, 56 minutes, 4 seconds) and remain stationary above an equatorial point, a satellite must fly at roughly 35,786 km (about 22,236 statute miles). In the Element 3 pool, the orbital altitude of INMARSAT satellites is given as **22,177 miles** {{< q "3-96P1" >}}.

### The Four Classic INMARSAT Ocean Regions
INMARSAT historically organized global maritime coverage into four overlapping equatorial ocean regions, dividing the high-traffic Atlantic into East and West footprints alongside the Pacific and Indian Oceans:

- **AOR-E (Atlantic Ocean Region – East):** $15.5^\circ\text{ W}$
- **AOR-W (Atlantic Ocean Region – West):** $54^\circ\text{ W}$
- **POR (Pacific Ocean Region):** $178^\circ\text{ E}$
- **IOR (Indian Ocean Region):** $64.5^\circ\text{ E}$

Together, those four orbital slots define the classic INMARSAT constellation: **AOR-E at 15.5° W, AOR-W at 54° W, POR at 178° E, and IOR at 64.5° E** {{< q "3-96P2" >}}.

### Coverage Limits in Navigable Waters
Because geostationary satellites sit above the equator, usable elevation angles drop below roughly $5^\circ\text{–}10^\circ$ beyond about $70^\circ\text{–}76^\circ$ North and South latitude (the geometric horizon lies at $81.3^\circ$). As a result, equatorial GEO spacecraft do *not* cover the extreme polar regions (GMDSS Sea Area A4, where [Low Earth Orbit Systems]({{< relref "/element-3/kt-95-low-earth-orbit-systems.md" >}}) take over) and therefore do not provide true pole-to-pole global coverage. Instead, INMARSAT geostationary satellites **provide coverage to vessels in nearly all of the world's navigable waters** {{< q "3-96P5" >}}, defining GMDSS Sea Area A3.

## Ship Earth Station Hardware and Link Obstructions

Different maritime services place different demands on Ship Earth Station antennas and signal processing, as compared in detail in [INMARSAT Communications Systems-2]({{< relref "/element-3/kt-97-inmarsat-communications-systems-2.md" >}}).

- **INMARSAT-C Omnidirectional Antenna:** Because **INMARSAT-C** carries low-rate store-and-forward text, data, and distress alerts rather than real-time voice, it does not require a stabilized directional dish. Its SES antenna is **omnidirectional** {{< q "3-96P3" >}}, typically a compact fixed masthead dome that maintains contact regardless of ship heading, roll, or pitch.
- **INMARSAT-B Digital Voice:** Replacing the older analog FM INMARSAT-A standard, **INMARSAT-B** uses digital transmission to conserve satellite power and transponder bandwidth. During voice communications on an INMARSAT-B terminal, **CODECs are used to digitize the voice signal** {{< q "3-96P4" >}}.
- **Conditions That Interrupt INMARSAT-B Links:** At L-band microwave frequencies (roughly 1.5–1.6 GHz), satellite signals travel strictly line-of-sight. Communications on an INMARSAT-B terminal become impossible under any of three conditions {{< q "3-96P6" >}}:
  - An **obstruction**, such as a mast, funnel, or crane, shadowing the line-of-sight path between the satellite and the SES antenna on certain vessel headings.
  - A **low-elevation satellite** whose signal drops below the local horizon.
  - **Sailing beyond the effective coverage radius** of the satellite footprint, such as into high polar latitudes.

{{< diagram src="diagrams/e3-kt96/inmarsat-geo-ocean-regions.svg" caption="INMARSAT geostationary ring at 22,177 miles: AOR-W (54°W), AOR-E (15.5°W), IOR (64.5°E), POR (178°E), 70°N–70°S coverage, and link blockage (3-96P1–3-96P6)." >}}

## Quick Exam Checkpoints

- **Geostationary Altitude:** INMARSAT satellites orbit at **22,177 miles** {{< q "3-96P1" >}}.
- **Four Ocean Regions:** **AOR-E 15.5° W**, **AOR-W 54° W**, **POR 178° E**, and **IOR 64.5° E** {{< q "3-96P2" >}}.
- **Coverage Scope:** Equatorial GEO satellites do not cover the poles; they serve **nearly all of the world's navigable waters** rather than providing true global coverage {{< q "3-96P5" >}}.
- **SES Hardware and Blockage:** INMARSAT-C uses an **omnidirectional** antenna {{< q "3-96P3" >}}, INMARSAT-B uses **CODECs** to digitize voice {{< q "3-96P4" >}}, and mast obstructions, low/below-horizon elevation angles, or sailing beyond the coverage radius can each render INMARSAT-B links impossible {{< q "3-96P6" >}}.

{{< pool-quiz >}}
