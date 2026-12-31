---
title: "INMARSAT Communications Systems-1"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 96
weight: 96
status: "draft"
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

## Overview & Commercial Radio Context

For decades, **INMARSAT** (*International Maritime Satellite Organization*) has served as the primary geostationary satellite communications backbone for GMDSS Sea Area A3—linking commercial vessels across the Atlantic, Pacific, and Indian Oceans directly to global telephone, telex, email, and Coast Guard Rescue Coordination Centers. Because geostationary satellites hover motionless above fixed longitudes along the Earth's equator, a ship's stabilized dish or omnidirectional dome stays locked onto one satellite for days across an entire ocean voyage!

---

## Geostationary Orbit Altitude, Ocean Regions, and Global Coverage

### 1. Geostationary Altitude (`3-96P1`)
To circle the Earth once every 23 hours, 56 minutes, and 4 seconds—matching Earth's exact rotation speed so the satellite appears parked stationary above one equatorial longitude—a satellite must orbit at roughly 35,786 km (~22,236 statute miles). In the official Element 3 pool figures, **the orbital altitude of INMARSAT satellites is 22,177 miles** {{< q "3-96P1" >}}.

### 2. The Four Classic INMARSAT Ocean Regions (`3-96P2`)
Historically, INMARSAT divided the world's navigable oceans across **four** overlapping equatorial satellite footprints—splitting the busy Atlantic into East and West regions while covering the Pacific and Indian Oceans:
- **AOR-E (Atlantic Ocean Region – East):** **$15.5^\circ\text{ W}$**
- **AOR-W (Atlantic Ocean Region – West):** **$54^\circ\text{ W}$**
- **POR (Pacific Ocean Region):** **$178^\circ\text{ E}$**
- **IOR (Indian Ocean Region):** **$64.5^\circ\text{ E}$**

Accordingly, **the correct description of the INMARSAT satellite system is AOR-E at 15.5° W, AOR-W at 54° W, POR at 178° E, and IOR at 64.5° E** {{< q "3-96P2" >}}. *(Easy memory filter: Only Choice B and Choice C list the correct 4 region names `AOR-E, AOR-W, POR, IOR`—and Choice C places POR right near the International Date Line at `178° E` and AOR-E at `15.5° W` off West Africa!)*

### 3. Navigable Waters Coverage — Not Polar! (`3-96P5`)
Because geostationary satellites sit over the equator, their signal elevation angle drops toward the horizon above roughly **$70^\circ\text{–}76^\circ$ North and South latitude**—meaning they do *not* cover the extreme North and South Poles ("Sea Area A4"), so they do *not* provide "true global coverage" (eliminating Choices A and B!). Instead, **INMARSAT geostationary satellites provide coverage to vessels in nearly all of the world's navigable waters** {{< q "3-96P5" >}} (covering GMDSS Sea Area A3 between ~70°N and ~70°S!).

---

## Ship Earth Station (SES) Hardware: INMARSAT-C Antenna, INMARSAT-B CODECs, and Link Blockage

1. **INMARSAT-C Omnidirectional Antenna (`3-96P3`):**
   Because **INMARSAT-C** carries low-speed store-and-forward text/data/distress messaging rather than wide-bandwidth live voice, it does *not* need a heavy, expensive gyro-stabilized parabolic dish! Instead, **the directional characteristic of the INMARSAT-C SES (Ship Earth Station) antenna is omnidirectional** {{< q "3-96P3" >}}—a tiny, lightweight, non-steered masthead dome that sees the satellite cleanly regardless of ship heading, roll, or pitch!
2. **INMARSAT-B Digital Voice (`3-96P4`):**
   Replacing the old analog FM INMARSAT-A system, **INMARSAT-B** went fully digital to conserve precious satellite transponder bandwidth and power. Therefore, **when engaging in voice communications via an INMARSAT-B terminal, CODECs are used to digitize the voice signal** {{< q "3-96P4" >}}.
3. **Conditions That Break INMARSAT-B Satellite Links (`3-96P6`):**
   At L-band microwave frequencies (~1.5–1.6 GHz), satellite signals travel strictly line-of-sight and cannot punch through solid steel or curve over the Earth's horizon! Therefore, **ALL THREE of these conditions can render INMARSAT-B communications impossible**:
   - **An obstruction, such as a ship's mast, funnel, or crane**, blocking the line-of-sight path between the stabilized dish and the satellite on certain vessel headings ("woodpecker" or shadow sectors);
   - **A satellite sitting at a very low elevation angle or below the horizon**;
   - **Sailing beyond the effective coverage radius of the satellite** (e.g., far into polar latitudes above 76°N/S!).
   - Choose **All of these** {{< q "3-96P6" >}}.

{{< diagram src="diagrams/e3-kt96/inmarsat-geo-ocean-regions.svg" caption="INMARSAT geostationary ring at 22,177 miles: AOR-W (54°W), AOR-E (15.5°W), IOR (64.5°E), POR (178°E), 70°N–70°S coverage, and link blockage (3-96P1–3-96P6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Never Pick "True Global Coverage" for Geostationary Satellites (`3-96P5`):** Geostationary equatorial satellites cannot reach the North and South Poles—choose **"nearly all of the world's navigable waters"**!
- **Exact Four Longitudes (`3-96P2`):** `AOR-E 15.5° W`, `AOR-W 54° W`, `POR 178° E`, `IOR 64.5° E` (Choice C).
- **INMARSAT-C Antenna (`3-96P3`):** Always **Omnidirectional** (parabolic stabilized dishes belong to INMARSAT-B!).

{{< pool-quiz >}}
