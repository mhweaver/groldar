---
title: "Survival Craft Equipment: VHF, SARTs & EPIRBs"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 87
weight: 87
status: "draft"
summary: "9 GHz X-band SART radar-interrogated 12-dot return and 406 MHz satellite EPIRB global identification and locating."
questions:
  - "3-87N1"
  - "3-87N2"
  - "3-87N3"
  - "3-87N4"
  - "3-87N5"
  - "3-87N6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "USCG NAVCEN GMDSS / EPIRB & 47 CFR Part 80 Subpart W (public domain)"
  - "Original engineering synthesis (public-domain GMDSS survival craft SART & 406 MHz EPIRB engineering)"
---

## Overview & Commercial Radio Context

When a crew is forced to abandon a sinking ship into a tiny orange liferaft in 15-foot swells and pitch darkness, spotting that raft visually is nearly impossible. The **Global Maritime Distress and Safety System (GMDSS)** equips survival craft with two dedicated electronic locating beacons designed to guide Coast Guard aircraft and nearby rescue vessels straight to the liferaft from thousands of miles away down to the final hundred yards: the **406 MHz Satellite EPIRB** (long-range global alerting & locating) and the **9 GHz SART** (close-in X-band radar homing).

---

## 1. Search and Rescue Radar Transponder (SART) — Close-In 9 GHz Homing

A **SART (Search and Rescue Radar Transponder)** is a buoyant, waterproof battery-powered microwave transponder carried inside a vessel's liferaft (mounted as high as possible on a pole—at least 1 meter above the sea!).

* **Operating Frequency Band (`3-87N3`):** **A Search and Rescue Transponder (SART) operates in the 9 GHz band** {{< q "3-87N3" >}} (specifically $9.2\text{–}9.5\text{ GHz}$, i.e., **X-band** marine navigation radar—remember SARTs do *not* trigger on 3 GHz S-band radar!).
* **What Triggers SART Transmission (`3-87N1`):** To preserve its 96-hour standby battery life in the liferaft, turning a SART switch ON puts it into silent standby listen mode—it does *not* radiate continuously! Instead, **after being activated, the SART responds to RADAR interrogation** {{< q "3-87N1" >}} the instant a passing rescue ship's or helicopter's 9 GHz X-band radar beam sweeps across it!
* **Signature Radar Display Pattern (`3-87N2`):** When interrogated by an X-band radar pulse, the SART fires back a rapid chain of 12 swept-frequency microwave replies stretching radially outward away from the liferaft's true position. Therefore, **the signal from a Search and Rescue RADAR Transponder appears on a RADAR display as a series of 12 equally spaced dots** {{< q "3-87N2" >}} pointing straight outward from the liferaft's exact range and bearing (with the *closest* dot to the rescue ship marking the liferaft itself—and as the rescue ship closes within ~1 NM, those 12 dots widen into concentric arcs and finally full circles!).

---

## 2. 406 MHz Satellite EPIRB — Primary Global Locating Beacon

An **EPIRB (Emergency Position-Indicating Radiobeacon)** is a float-free (hydrostatically released) or manually activated distress beacon monitored continuously worldwide by the **COSPAS-SARSAT** polar-orbiting and geostationary satellite network.

* **Primary GMDSS Locating Equipment (`3-87N4`):** Among RDF, SART, survival craft VHF, and EPIRB, **an EPIRB transmitting on 406 MHz is the required piece of GMDSS equipment that is the primary source of transmitting locating signals** {{< q "3-87N4" >}}.
* **Vessel Identification and Position Determination (`3-87N5`):** **Once activated, satellite EPIRBs transmit a signal for use in identifying the vessel and for determining the position of the beacon** {{< q "3-87N5" >}} (via satellite Doppler-shift positioning and/or an internal GPS receiver encoded straight into the 406 MHz burst—notice it does *not* encode the specific nature of distress like "fire" or "flooding"!).
* **Unique Hexadecimal ID (`3-87N6`):** Every 406 MHz EPIRB is factory-coded and registered with NOAA/Coast Guard with a unique 15-character hexadecimal identifier tied directly to the vessel's owner, hull description, and emergency shoreside contacts! Thus, **a true statement regarding 406 MHz EPIRB transmissions is that it transmits a unique hexadecimal identification number** {{< q "3-87N6" >}}. *(Most 406 MHz EPIRBs also carry a low-power $121.5\text{ MHz}$ homing beacon for final close-in SAR aircraft direction finding, and are strictly one-way beacons—they do not allow voice communication with the Rescue Coordination Center!)*

{{< diagram src="diagrams/e3-kt87/sart-and-epirb-gmdss.svg" caption="GMDSS survival craft locating: 9 GHz X-band SART (12-dot radar display) and 406 MHz satellite EPIRB with unique hexadecimal ID (3-87N1–3-87N6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **SART Frequency vs. EPIRB Frequency (`3-87N3` vs. `3-87N4`):**
  - **SART** operates at **9 GHz** (X-band radar)—NEVER 3 GHz / S-band or 406 MHz!
  - **EPIRB** operates at **406 MHz** (and is the **primary GMDSS locating source**, `3-87N4`!).
- **12 Equally Spaced Dots (`3-87N2`):** Remember **12 dots** (NOT 20 dashes or spirals!).
- **EPIRB Does NOT Send Nature of Distress (`3-87N5`):** EPIRBs identify the vessel (via **unique hexadecimal ID**, `3-87N6`) and locate the beacon—only DSC distress alerts let you select a "nature of distress" menu!

{{< pool-quiz >}}
