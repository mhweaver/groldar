---
title: "NMEA Data"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 89
weight: 89
status: "draft"
summary: "NMEA 0183 Talker shield grounding compared with NMEA 2000 bi-directional multi-TX/RX backbone design and power limits."
questions:
  - "3-89N1"
  - "3-89N2"
  - "3-89N3"
  - "3-89N4"
  - "3-89N5"
  - "3-89N6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain NMEA 0183 & NMEA 2000 marine CAN-bus installation standards)"
---

## Overview & Commercial Radio Context

Modern ship bridges link GPS receivers, AIS transponders, VHF DSC radios, depth sounders, radar plotters, autopilots, and engine gauges into unified digital data networks defined by the **National Marine Electronics Association (NMEA)**. Technicians installing or servicing shipboard electronics work daily with two generations of NMEA networking: legacy point-to-point serial **NMEA 0183** and modern plug-and-play CAN-bus **NMEA 2000**. Subelement N closes with the exact wiring, grounding, topology, and DC power-budget rules for both standards.

---

## Legacy NMEA 0183: One-Way Serial & Talker-Only Shield Grounding

**NMEA 0183** is a point-to-point, *unidirectional* serial ASCII protocol (typically 4,800 bps—or 38,400 bps for AIS) in which **one Talker** (like a GPS receiver) broadcasts readable text sentences (like `$GPGGA,...`) to up to a handful of optoisolated **Listeners** (like a VHF DSC radio or autopilot).

What happens if you ground the braided foil shield of an NMEA 0183 cable at *both* the talker end and the listener end? Slight DC voltage differences between the two equipment locations drive destructive **ground-loop currents** straight along the shield, injecting noise and defeating the listener's optoisolator!

To prevent ground loops while still draining induced RF noise cleanly, **shielding on an NMEA 0183 data line should be terminated to ground at the talker and unterminated (left floating/insulated) at the listener** {{< q "3-89N2" >}}.

---

## Modern NMEA 2000: Bi-Directional Multi-Device CAN-Bus Backbone

Replacing rats' nests of individual NMEA 0183 wire pairs, **NMEA 2000** (built on a rugged 250 kbps Controller Area Network / DeviceNet physical bus) runs a single terminated trunk cable (**backbone**) down the boat with short drop cables teeing off to every instrument—and simultaneously distributes 12 V DC bus power to lightweight sensors right inside the same 5-wire cable!

Master all five Element 3 NMEA 2000 installation specs:

1. **Bi-Directional Multi-Talker Network (`3-89N1`):** Unlike single-talker NMEA 0183, **NMEA 2000 is the data language that is a bi-directional, multi-transmitter, multi-receiver network** {{< q "3-89N1" >}}—every connected chartplotter, radar, GPS, AIS, and VHF radio can simultaneously transmit *and* receive shared data over the same backbone!
2. **Fault Tolerance on the Backbone (`3-89N3`):** Because each marine instrument connects to the backbone via a parallel **T-connector drop cable** (rather than daisy-chaining signal *through* one device's electronics into the next!), if a single depth gauge or GPS receiver fails or gets unplugged, the backbone stays electrically continuous and properly terminated at both ends! Therefore, **in NMEA 2000 network topology, if one device in line should fail, there will be no interruption to all other devices** {{< q "3-89N3" >}}.
3. **Load Equivalence Number — `LEN = 1` equals `50 mA` (`3-89N4`):** Every NMEA 2000 device prints a **Load Equivalence Number (LEN)** on its label so installers can rapidly budget backbone DC current without exceeding cable ampacity (typically 3 A for Micro/Light cable or 8 A for Mid/Heavy cable). By strict NMEA 2000 specification, **a Load Equivalence Number (LEN) of 1 is equivalent to 50 mA of current consumption** {{< q "3-89N4" >}} (always rounded up—so a sensor drawing 75 mA has a `LEN = 2`, budgeting 100 mA!).
4. **Powering a Single-Location Network (`3-89N5`):** On a large yacht with devices spread from bow to stern, installers inject 12 V power near the electrical middle of the backbone ("mid-powered") to cut voltage drop in half. However, **an NMEA 2000 system with all devices clustered in a single location (such as a compact bridge helm console) may be powered using an end-powered network** {{< q "3-89N5" >}}—inserting the 12 V power tee cleanly at one end of the short backbone!
5. **Maximum Allowable Backbone Voltage Drop (`3-89N6`):** NMEA 2000 devices operate nominally from 9 V to 16 V DC, and installation design standards cap the maximum permissible DC voltage drop from the power insertion point out to the farthest end of the network so every sensor stays reliably above minimum operating voltage even when the vessel's battery sags to 10.5 V during engine cranking! Specifically, **a voltage drop of 1.5 volts at the end of the last segment will satisfy NMEA 2000 network cabling plans** {{< q "3-89N6" >}}.

{{< diagram src="diagrams/e3-kt89/nmea0183-vs-nmea2000.svg" caption="NMEA 0183 single-end Talker shield grounding vs. NMEA 2000 terminated CAN backbone (1 LEN = 50 mA, end-powered, 1.5 V max drop) (3-89N1–3-89N6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **NMEA 0183 Shield Grounding (`3-89N2`):** Ground at the **Talker** ONLY, leave unterminated at the **Listener** (do NOT ground at both ends or at the listener!).
- **Three Exact NMEA 2000 Numbers (`3-89N4`, `3-89N5`, `3-89N6`):**
  - `LEN = 1` $\rightarrow$ **`50 mA`** (`3-89N4`).
  - Devices in a single location $\rightarrow$ **`End-powered network`** (`3-89N5`).
  - Max end-of-segment voltage drop $\rightarrow$ **`1.5 volts`** (`3-89N6`).

{{< pool-quiz >}}
