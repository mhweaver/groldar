---
title: "Survival Craft Equipment: VHF, SARTs & EPIRBs"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 87
weight: 87
status: "fact-checked"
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

Under the **Global Maritime Distress and Safety System (GMDSS)**, survival craft carry dedicated locating beacons so search-and-rescue aircraft and nearby vessels can pinpoint a liferaft from thousands of miles away down to the final hundred yards. A **406 MHz satellite EPIRB** handles long-range global alerting and identification, while a **9 GHz SART** provides close-in X-band radar homing—complementing the watertight, battery-powered [survival craft VHF radios]({{< relref "/element-1/kt-23-survival-craft-vhf.md" >}}) required to operate on **Channel 16** (156.8 MHz simplex, at least 0.25 W ERP / 1 W nominal output, permanently attached antenna, excluding DSC Ch 70) for on-scene voice coordination. Operating and inspection rules are covered in the Element 1 chapters on [EPIRBs]({{< relref "/element-1/kt-21-epirbs.md" >}}) and [SARTs]({{< relref "/element-1/kt-22-sarts.md" >}}); this chapter examines the RF signals and identification payloads of both beacons.

## Search and Rescue Radar Transponder (SART): Close-In 9 GHz Homing

A **SART (Search and Rescue Radar Transponder)** is a buoyant, waterproof battery-powered microwave transponder carried for liferaft deployment and mounted on a pole at least 1 meter above sea level.

* **Operating Frequency Band:** A SART operates in the **9 GHz** band {{< q "3-87N3" >}}—specifically $9.2\text{–}9.5\text{ GHz}$ within the [X-band]({{< relref "/element-8/kt-03-frequency-and-wavelength.md" >}}) marine navigation radar spectrum. It does *not* trigger on 3 GHz S-band radar.
* **Triggering Mechanism:** To preserve its 96-hour standby battery life, turning a SART on places it in silent receive-standby rather than transmitting continuously. It replies only to **RADAR interrogation** {{< q "3-87N1" >}} whenever a rescue vessel's or aircraft's 9 GHz X-band pulse sweeps across it.
* **Radar Display Pattern:** Each X-band interrogation triggers a swept-frequency reply train stretching radially outward from the liferaft's true position. On a rescue radar display, the return forms **12 equally spaced dots** {{< q "3-87N2" >}} along the target bearing, with the closest dot marking the liferaft itself (widening into concentric arcs and then full circles within roughly 1 NM).

## 406 MHz Satellite EPIRB: Primary Global Locating Beacon

An **EPIRB (Emergency Position-Indicating Radiobeacon)** is a float-free (hydrostatically released) or manually activated distress beacon monitored continuously worldwide by the **COSPAS-SARSAT** polar-orbiting and geostationary satellite network.

* **Primary GMDSS Locating Equipment:** Among shipboard and survival-craft locating devices, an **EPIRB on 406 MHz** serves as the **primary locating transmitter** {{< q "3-87N4" >}} required under GMDSS.
* **Vessel Identification and Position Determination:** Once activated, a satellite EPIRB signal both **identifies the vessel** and **determines beacon position** {{< q "3-87N5" >}} via satellite Doppler-shift processing and, on GPS-equipped units, encoded coordinates.
* **Unique Hexadecimal ID:** Every 406 MHz EPIRB is factory-coded and registered with NOAA with a 15-character identifier tied to the vessel's owner, hull description, and emergency contacts—transmitting a **unique hexadecimal ID** {{< q "3-87N6" >}}. Most units also include a low-power $121.5\text{ MHz}$ homing transmitter for close-in aircraft direction finding, though they remain strictly one-way beacons with no voice link to the Rescue Coordination Center.

{{< diagram src="diagrams/e3-kt87/sart-and-epirb-gmdss.svg" caption="GMDSS survival craft locating: 9 GHz X-band SART (12-dot radar display) and 406 MHz satellite EPIRB with unique hexadecimal ID (3-87N1–3-87N6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| SART triggering | Silent standby until **RADAR interrogation** | {{< q "3-87N1" >}} |
| SART display pattern | **12 equally spaced dots** pointing outward | {{< q "3-87N2" >}} |
| SART frequency | **9 GHz** X-band (9.2–9.5 GHz, not 3 GHz) | {{< q "3-87N3" >}} |
| Primary locating beacon | **406 MHz EPIRB** | {{< q "3-87N4" >}} |
| EPIRB purpose | **Identifies vessel** and **determines position** | {{< q "3-87N5" >}} |
| EPIRB ID payload | **Unique hexadecimal ID** registered with NOAA | {{< q "3-87N6" >}} |

{{< pool-quiz >}}

