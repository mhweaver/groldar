---
title: "Antenna to Display Interface"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 41
weight: 41
status: "ai-reviewed"
summary: "Antenna-to-display bearing interfaces comparing 3-phase synchros, modern 2-phase 90-degree resolvers, and optical encoders."
questions:
  - "8-41E1"
  - "8-41E2"
  - "8-41E3"
  - "8-41E4"
  - "8-41E5"
  - "8-41E6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

Accurate range timing means little on the bridge if the display sweep does not track the rotating masthead scanner degree-for-degree. Working alongside the gyrocompass stabilization introduced in [EBL, Azimuth and True Bearing]({{< relref "/element-8/kt-34-ebl-azimuth-and-true-bearing.md" >}}), commercial marine radars and ARPAs transmit scanner orientation from the antenna pedestal down to the wheelhouse display using three types of angular transducers: **3-phase synchros**, **2-phase resolvers**, and **optical encoders**.

## Classic Synchro Systems and Bearing Interfaces

Across ARPA and marine radar installations, antenna direction is transmitted down from the mast to the display via **3-phase synchros**, **2-phase resolvers**, or **optical encoders**, depending on the age and design of the console {{< q "8-41E6" >}}.

The classic **synchro** operates as a brushless rotary transformer whose rotor shaft is geared directly to the rotating radar scanner. On older analog PPI displays, **synchro systems** keep the rotating sweep locked in synchronization with antenna position {{< q "8-41E1" >}}. A constant AC reference excites the rotating rotor winding (`R1–R2`), inducing three angle-dependent AC voltages across the stationary stator coils (`S1, S2, S3`, spaced $120^\circ$ apart). Those three **stator lines** carry the angular information down the mast to the display's synchro receiver {{< q "8-41E2" >}}. *(Note: Standard single-phase torque synchro transmitters use a single rotor coil with two leads, `R1` and `R2`, and three Y-connected stator windings; legacy marine radar references often describe an antenna synchro transmitter as having **two rotor and three stator windings** {{< q "8-41E5" >}}.)*

## Modern Standard: 2-Phase Resolvers

Because fixed-yoke PPIs and digital raster or LCD displays require orthogonal **X ($\cos\theta$)** and **Y ($\sin\theta$)** coordinate signals rather than three-phase $120^\circ$ voltages, modern marine radars standardized on **resolvers** and optical shaft encoders. Among these devices, **resolvers** are the most common antenna position indicators in modern radars {{< q "8-41E3" >}}. Resolving an angle $\theta$ into orthogonal $X = R \cos\theta$ and $Y = R \sin\theta$ components requires two stationary outputs in quadrature, so a basic resolver contains one rotor winding and two stator windings **90 degrees apart** {{< q "8-41E4" >}}.

### Digital Bearing Pickup: Optical Shaft Encoders
Most current solid-state and LCD radar pedestals generate digital bearing directly with an **optical encoder**: a slotted code wheel mounted on the scanner shaft rotates between an LED light source and a photodetector, producing a stream of fine **azimuth change pulses (ACP)** (typically 1,024–4,096 per revolution) plus a single **azimuth reset pulse (ARP)** each time the scanner crosses dead ahead (`000°`). Counting ACPs from each ARP gives the display processor exact digital bearing with zero analog phase drift.

{{< diagram src="diagrams/e8-kt41/synchro-resolver-and-optical-encoder.svg" caption="Antenna-to-display bearing interfaces: 3-phase synchro (8-41E1, E2, E5), modern 2-phase 90° resolver (8-41E3, E4), and optical encoder (8-41E6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Analog sweep synchronization | Synchro systems keep rotating PPI sweeps locked to the antenna | {{< q "8-41E1" >}} |
| Synchro signal path | Angular position data travels on the stator lines | {{< q "8-41E2" >}} |
| Modern position device | Resolvers are the most common modern antenna position sensor | {{< q "8-41E3" >}} |
| Resolver geometry | One rotor winding and two stator windings $90^\circ$ apart | {{< q "8-41E4" >}} |
| Synchro transmitter windings | Two rotor and three stator windings (legacy marine convention) | {{< q "8-41E5" >}} |
| Bearing interface options | 3-phase synchros, 2-phase resolvers, or optical encoders | {{< q "8-41E6" >}} |

{{< pool-quiz >}}
