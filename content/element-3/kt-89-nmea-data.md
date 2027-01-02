---
title: "NMEA Data"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 89
weight: 89
status: "fact-checked"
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

Bridge electronics—including [GPS]({{< relref "/element-3/kt-98-gps.md" >}}) receivers, AIS transponders, VHF DSC radios, depth sounders, radar plotters, and autopilots—exchange navigation and sensor data over standardized marine networks defined by the **National Marine Electronics Association (NMEA)**. Technicians service two distinct NMEA architectures aboard commercial vessels: legacy point-to-point serial **NMEA 0183** and modern CAN-bus **NMEA 2000**. Each standard carries specific wiring, grounding, topology, and DC power-budget rules.

## Legacy NMEA 0183: One-Way Serial and Talker-Only Shield Grounding

**NMEA 0183** is a point-to-point, *unidirectional* serial ASCII protocol (typically 4,800 bps, or 38,400 bps for AIS) in which **one Talker**—such as a GPS receiver—broadcasts text sentences (like `$GPGGA,...`) to a small number of **Listeners** such as a VHF DSC radio or autopilot. Each Listener input uses an [optoisolator]({{< relref "/element-3/kt-19-photoconductive-devices.md" >}}) to block direct DC conduction between separate shipboard equipment grounds.

If the braided or foil shield of an NMEA 0183 cable is grounded at *both* the talker and listener ends, slight DC potential differences between hull or panel grounds drive **ground-loop currents** along the shield, injecting noise and defeating the listener's optical isolation. To drain induced RF noise while preventing ground loops, **shielding on an NMEA 0183 data line should be terminated to ground at the talker and left unterminated (floating and insulated) at the listener** {{< q "3-89N2" >}}.

## Modern NMEA 2000: Bi-Directional Multi-Device CAN-Bus Backbone

Replacing individual point-to-point NMEA 0183 wire pairs, **NMEA 2000** (built on a 250 kbps Controller Area Network / DeviceNet physical bus) uses a single terminated trunk cable (**backbone**) with short drop cables teeing off to each instrument, while distributing 12 V DC bus power to low-current sensors over the same five-conductor cable. Five core electrical and topological specifications govern NMEA 2000 installations:

1. **Bi-Directional Multi-Talker Network:** Unlike single-talker NMEA 0183, **NMEA 2000** is a **bi-directional, multi-transmitter, multi-receiver network** {{< q "3-89N1" >}}, allowing chartplotters, radars, GPS receivers, AIS units, and VHF radios to transmit and receive shared data simultaneously over the same backbone.
2. **Backbone Fault Tolerance:** Because each instrument connects via a parallel **T-connector drop cable** rather than daisy-chaining the bus through internal electronics, a failed or unplugged depth gauge or GPS receiver leaves the main backbone electrically continuous and properly terminated at both ends. In NMEA 2000 network topology, **if one device in line fails, there is no interruption to all other devices** {{< q "3-89N3" >}}.
3. **Load Equivalence Number (`LEN`):** Every NMEA 2000 device specifies a **Load Equivalence Number (LEN)** on its label so installers can budget backbone DC current within cable ampacity limits (typically 3 A for Micro/Light, 4 A for Mid, or 8 A for Mini/Heavy cable). By specification, a **LEN of 1 equals 50 mA** of current consumption {{< q "3-89N4" >}}, rounded up (so a 75 mA sensor carries `LEN = 2`, budgeting 100 mA).
4. **Powering a Single-Location Network:** On large vessels with instruments spanning bow to stern, installers inject 12 V power near the electrical midpoint of the backbone to halve voltage drop. When **all devices are located in a single area**—such as a compact bridge helm console—an **end-powered network** may be used {{< q "3-89N5" >}}, inserting the 12 V power tee at one end of the short backbone.
5. **Maximum Backbone Voltage Drop:** NMEA 2000 devices operate nominally from 9 V to 16 V DC, so cabling plans cap total DC voltage drop from the power insertion point to the farthest segment to preserve operating margin when battery voltage sags during engine cranking. Specifically, a maximum voltage drop of **1.5 volts at the end of the last segment** satisfies NMEA 2000 network cabling plans {{< q "3-89N6" >}}.

{{< diagram src="diagrams/e3-kt89/nmea0183-vs-nmea2000.svg" caption="NMEA 0183 single-end Talker shield grounding vs. NMEA 2000 terminated CAN backbone (1 LEN = 50 mA, end-powered, 1.5 V max drop) (3-89N1–3-89N6)." >}}

## Quick Exam Checkpoints

- **NMEA 0183 Shield Grounding:** Ground the cable shield at the **talker** end only and leave it **unterminated at the listener** {{< q "3-89N2" >}}.
- **NMEA 2000 Topology and Fault Tolerance:** NMEA 2000 is **bi-directional, multi-transmitter, and multi-receiver** {{< q "3-89N1" >}}, and a single failed device causes **no interruption to other devices** on the backbone {{< q "3-89N3" >}}.
- **NMEA 2000 Power Specifications:** **`LEN = 1` equals `50 mA`** {{< q "3-89N4" >}}; single-location networks may be **end-powered** {{< q "3-89N5" >}}; and maximum end-of-segment voltage drop is **1.5 volts** {{< q "3-89N6" >}}.

{{< pool-quiz >}}
