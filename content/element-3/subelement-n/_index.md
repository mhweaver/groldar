---
title: "Subelement N: Marine"
element: 3
subelement: "N"
subelement_title: "Marine"
weight: 14
status: "draft"
summary: "Technician-level integration of shipboard marine electronics—linking VHF/DSC, MF-HF SSB and SITOR, GMDSS survival beacons, weather FAX and NAVTEX, and bridge NMEA data buses."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement N: Key Topics 85–89)"
  - "47 CFR Part 80 — Stations in the Maritime Services (Subpart W and general provisions, eCFR)"
  - "USCG NAVCEN — Global Maritime Distress and Safety System (GMDSS), EPIRB, SART, and NAVTEX Documentation"
---

In **Element 1**, you learned how a vessel's watch officer *operates* marine radios legally on the air. Here in Element 3 Subelement N (**Key Topics 85 through 89**), you step behind the bridge console as the **GROL technician** responsible for wiring, configuring, and troubleshooting those same maritime systems under **47 CFR Part 80** so they perform flawlessly in salt spray, vibration, and real distress.

## How the Pieces Connect

A modern shipboard communications suite is a layered defense system that scales outward with distance from shore—and ties together internally through shared navigation data:

### 1. Coastal and High-Seas Primary Transceivers (KT 85, KT 86)
Within line-of-sight of the coast and harbor approaches, **marine VHF** (KT 85) anchors voice and safety traffic using 25 kHz channels, ±5 kHz FM deviation, simplex/duplex channel plans (USA versus International), Channel 16 distress voice, and Channel 70 **DSC** alerting—which only delivers automatic position distress calls if the technician verifies a live GPS data feed. Once a vessel sails beyond VHF horizon, **MF/HF SSB and SITOR** (KT 86) take over for long-range ionospheric communications. Servicing HF aboard a ship brings distinct hardware demands—dual power-line fusing, high-voltage **GTO-15** insulated leads feeding whip or backstay antennas—and requires distinguishing two-way error-corrected **ARQ** telex links from one-way **FEC/SFEC** broadcast modes.

### 2. Automated Weather, Safety Broadcasts, and Abandon-Ship Locating (KT 87, KT 88)
Not every vital message requires a voice call. **HF Weather Facsimile (WEFAX)** (120 lines per minute through a narrow 1 kHz filter) and international **518 kHz NAVTEX** (using SITOR-B/FEC with selectable message-category filtering) deliver synoptic charts, gale warnings, and navigational notices automatically to the bridge (KT 88). If a casualty forces the crew off the ship, **survival-craft equipment** (KT 87) forms a two-stage rescue bridge: a **406 MHz satellite EPIRB** alerts global search-and-rescue authorities with the vessel's registered identity and position, while a **9 GHz X-band SART** responds to nearby search radar pulses with a distinctive 12-dot radial trail guiding rescuers through the final miles.

### 3. The Digital Nervous System of the Bridge — NMEA Data (KT 89)
None of these systems operates in isolation on a modern vessel: VHF-DSC radios need GPS latitude and longitude, radar/ARPA needs gyro heading and speed, and autopilots talk to chartplotters. Key Topic 89 ties the entire bridge together by contrasting legacy point-to-point **NMEA 0183** serial wiring (where grounding the shield at the Talker end prevents noisy ground loops) with modern bi-directional, multi-node **NMEA 2000** backbone architecture and its bus power limits.

## What to Keep in Mind While Studying

As you move through Key Topics 85–89, picture the physical wiring inside a ship's wheelhouse: power buses, high-voltage HF antenna leads, coaxial VHF runs, and NMEA data cables linking GPS to DSC and radar. Notice how this subelement connects Element 1's regulatory rules, Subelement M's DSC/SITOR coding, and Subelement L's installation craft—and leads naturally into shipboard radar (**Subelement O**) and maritime satellite systems (**Subelement P**).
