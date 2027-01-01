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

Under the **Global Maritime Distress and Safety System (GMDSS)**, survival craft carry dedicated locating beacons so search-and-rescue aircraft and nearby vessels can pinpoint a liferaft from thousands of miles away down to the final hundred yards. A **406 MHz satellite EPIRB** handles long-range global alerting and identification, while a **9 GHz SART** provides close-in X-band radar homing—complementing the portable [survival craft VHF radios]({{< relref "/element-1/kt-23-survival-craft-vhf.md" >}}) used for on-scene voice coordination. Operating and inspection rules are covered in the Element 1 chapters on [EPIRBs]({{< relref "/element-1/kt-21-epirbs.md" >}}) and [SARTs]({{< relref "/element-1/kt-22-sarts.md" >}}); this chapter examines the RF signals and identification payloads of both beacons.

## Search and Rescue Radar Transponder (SART): Close-In 9 GHz Homing

A **SART (Search and Rescue Radar Transponder)** is a buoyant, waterproof battery-powered microwave transponder carried for liferaft deployment and mounted on a pole at least 1 meter above sea level.

* **Operating Frequency Band:** A **Search and Rescue Radar Transponder (SART)** operates in the **9 GHz band** {{< q "3-87N3" >}}—specifically $9.2\text{–}9.5\text{ GHz}$ within the [X-band]({{< relref "/element-8/kt-03-frequency-and-wavelength.md" >}}) marine navigation radar spectrum. It does *not* trigger on 3 GHz S-band radar.
* **Triggering Mechanism:** To preserve its 96-hour standby battery life, turning a SART on places it in a silent receive-standby state rather than transmitting continuously. Once activated, **the SART responds to RADAR interrogation** {{< q "3-87N1" >}} whenever a rescue vessel's or aircraft's 9 GHz X-band radar pulse sweeps across it.
* **Radar Display Pattern:** Each X-band radar interrogation triggers a swept-frequency reply train stretching radially outward from the liferaft's true position. On a rescue radar display, **the signal from a SART appears as a series of 12 equally spaced dots** {{< q "3-87N2" >}} pointing outward along the target bearing, with the dot closest to the rescue ship marking the liferaft itself (widening into concentric arcs and then full circles within roughly 1 NM).

## 406 MHz Satellite EPIRB: Primary Global Locating Beacon

An **EPIRB (Emergency Position-Indicating Radiobeacon)** is a float-free (hydrostatically released) or manually activated distress beacon monitored continuously worldwide by the **COSPAS-SARSAT** polar-orbiting and geostationary satellite network.

* **Primary GMDSS Locating Equipment:** Among shipboard and survival-craft locating devices, an **EPIRB transmitting on 406 MHz** is the required GMDSS equipment that serves as the **primary source of transmitting locating signals** {{< q "3-87N4" >}}.
* **Vessel Identification and Position Determination:** Once activated, a satellite EPIRB transmits a signal used for **identifying the vessel and determining the position of the beacon** {{< q "3-87N5" >}} via satellite Doppler-shift processing and, on GPS-equipped units, encoded coordinates. Unlike a DSC distress alert, an EPIRB does not transmit a user-selected nature of distress such as fire or flooding.
* **Unique Hexadecimal ID:** Every 406 MHz EPIRB is factory-coded and registered with NOAA and the Coast Guard with a 15-character identifier tied to the vessel's owner, hull description, and emergency contacts—meaning **a 406 MHz EPIRB transmits a unique hexadecimal identification number** {{< q "3-87N6" >}}. Most units also include a low-power $121.5\text{ MHz}$ homing transmitter for close-in aircraft direction finding, though they remain strictly one-way beacons with no voice link to the Rescue Coordination Center.

{{< diagram src="diagrams/e3-kt87/sart-and-epirb-gmdss.svg" caption="GMDSS survival craft locating: 9 GHz X-band SART (12-dot radar display) and 406 MHz satellite EPIRB with unique hexadecimal ID (3-87N1–3-87N6)." >}}

## Quick Exam Checkpoints

- **SART vs. EPIRB Frequency:** A **SART** operates in the **9 GHz** X-band {{< q "3-87N3" >}} (not 3 GHz S-band) and transmits only in response to **RADAR interrogation** {{< q "3-87N1" >}}; an **EPIRB** operates on **406 MHz** and is the **primary GMDSS locating source** {{< q "3-87N4" >}}.
- **SART Radar Return:** A SART appears on a radar screen as **12 equally spaced dots** extending radially outward {{< q "3-87N2" >}}.
- **EPIRB Payload:** A 406 MHz EPIRB transmits a **unique hexadecimal identification number** {{< q "3-87N6" >}} to **identify the vessel and determine beacon position** {{< q "3-87N5" >}}, without encoding the nature of distress.

{{< pool-quiz >}}
