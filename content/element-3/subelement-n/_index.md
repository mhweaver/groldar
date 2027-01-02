---
title: "Subelement N: Marine"
element: 3
subelement: "N"
subelement_title: "Marine"
weight: 14
status: "fact-checked"
summary: "Technician-level integration of shipboard marine electronics—linking VHF/DSC, MF-HF SSB and SITOR, GMDSS survival beacons, weather FAX and NAVTEX, and bridge NMEA data buses."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement N: Key Topics 85–89)"
  - "47 CFR Part 80 — Stations in the Maritime Services (Subpart W and general provisions, eCFR)"
  - "USCG NAVCEN — Global Maritime Distress and Safety System (GMDSS), EPIRB, SART, and NAVTEX Documentation"
---

In [Element 1]({{< relref "/element-1/_index.md" >}}), you learned how a vessel's watch officer operates marine radios legally on the air. Here in Element 3 Subelement N (**Key Topics 85 through 89**), you step behind the bridge console as the **GROL technician** responsible for wiring, configuring, and troubleshooting those same maritime systems under **47 CFR Part 80** so they perform reliably in salt spray, vibration, and real distress.

## Anatomy of a Shipboard Communications Suite

A modern vessel's communications suite is a layered defense system that scales outward with distance from shore and ties together internally through shared navigation data:

### 1. Coastal and High-Seas Primary Transceivers (KT 85, KT 86)
Within line-of-sight of the coast and harbor approaches, [marine VHF]({{< relref "/element-3/kt-85-vhf.md" >}}) anchors voice and safety traffic using 25 kHz channels, ±5 kHz FM deviation, simplex and duplex channel plans (USA versus International), Channel 16 distress voice, and Channel 70 **DSC** alerting—which only delivers automatic position distress calls when the technician verifies a live GPS data feed. Once a vessel sails beyond the VHF horizon, [MF-HF, SSB, and SITOR]({{< relref "/element-3/kt-86-mf-hf-ssb-sitor.md" >}}) take over for long-range ionospheric communications. Servicing shipboard HF brings distinct hardware demands—dual power-line fusing and high-voltage **GTO-15** insulated leads feeding whip or backstay antennas—and requires distinguishing two-way error-corrected **ARQ** telex links from one-way **FEC** and **SFEC** broadcast modes.

### 2. Abandon-Ship Locating and Automated Safety Broadcasts (KT 87, KT 88)
If a casualty forces the crew off the vessel, [survival-craft equipment]({{< relref "/element-3/kt-87-survival-craft-equipment-vhf-sarts-epirbs.md" >}}) forms a two-stage rescue link: a **406 MHz satellite EPIRB** alerts global search-and-rescue authorities with the vessel's registered identity and position, while a **9 GHz X-band SART** responds to nearby search radar pulses with a distinctive 12-dot radial trail guiding rescuers through the final miles. During normal passages, automated shore broadcasts complement watchstanding without voice calls: in [FAX and NAVTEX]({{< relref "/element-3/kt-88-fax-navtex.md" >}}), **HF Weather Facsimile (WEFAX)** (120 lines per minute through a 1 kHz filter) and international **518 kHz NAVTEX** (using SITOR-B/FEC with selectable message-category filtering) deliver synoptic charts, gale warnings, and navigational notices automatically to the bridge.

### 3. Bridge Data Networking — NMEA Data (KT 89)
None of these systems operates in isolation on a modern vessel: VHF-DSC radios need GPS latitude and longitude, radar/ARPA needs gyro heading and speed, and autopilots exchange routes with chartplotters. [NMEA Data]({{< relref "/element-3/kt-89-nmea-data.md" >}}) ties the bridge together by contrasting legacy point-to-point **NMEA 0183** serial wiring (where grounding the shield at the talker end prevents ground loops) with modern bi-directional, multi-node **NMEA 2000** backbone architecture and its bus power limits.

## Wheelhouse Wiring to Horizon Links

Key Topics 85–89 trace the physical wiring inside a ship's wheelhouse—power buses, high-voltage HF antenna leads, coaxial VHF runs, and NMEA data cables linking GPS to DSC and radar. Together they tie Element 1's operating rules, Subelement M's DSC and SITOR coding, and Subelement L's installation craft into the bridge hardware that feeds shipboard radar ([Subelement O]({{< relref "/element-3/subelement-o/_index.md" >}})) and maritime satellite systems ([Subelement P]({{< relref "/element-3/subelement-p/_index.md" >}})).

