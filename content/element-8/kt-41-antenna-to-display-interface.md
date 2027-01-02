---
title: "Antenna to Display Interface"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 41
weight: 41
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

Accurate range timing means little on the bridge if the display sweep does not track the rotating masthead scanner degree-for-degree. Working alongside the gyrocompass stabilization introduced in [EBL, Azimuth and True Bearing]({{< relref "/element-8/kt-34-ebl-azimuth-and-true-bearing.md" >}}), commercial marine radars and ARPAs transmit scanner orientation from the antenna pedestal down to the wheelhouse display using three types of angular transducers: **3-phase synchros**, **2-phase resolvers**, and **optical encoders**.

## Sending Antenna Direction to the Display

Across ARPA and marine radar installations, antenna direction is transmitted to the display via **3-phase synchros**, **2-phase resolvers**, or **optical encoders**—any of these methods may be used depending on the age and design of the console {{< q "8-41E6" >}}.

## 1. Classic Synchro Systems

A **synchro** operates as a brushless rotary transformer whose rotor shaft is geared directly to the rotating radar scanner:

- **Sweep synchronization:** On older analog PPI displays, the rotating sweep and antenna positions are kept in synchronization through **synchro systems** {{< q "8-41E1" >}}.
- **Where angular information travels:** A constant AC reference voltage excites the rotating rotor winding (`R1–R2`), inducing three angle-dependent AC voltages across the stationary stator coils (`S1, S2, S3`, spaced $120^\circ$ apart). Those three stator wires carry the bearing signal down the mast to the display's synchro receiver; in a basic synchro system, **angular information is carried on the stator lines** {{< q "8-41E2" >}}.
- **Synchro transmitter windings:** While standard single-phase torque synchro transmitters use a single rotor coil (with two rotor leads, `R1` and `R2`) and three Y-connected stator windings, older marine electronics references and the 2009 FCC Element 8 question pool specify an antenna synchro transmitter as composed of **two rotor and three stator windings** {{< q "8-41E5" >}}.

## 2. Modern Standard: 2-Phase Resolvers

Because fixed-yoke PPIs and digital raster or LCD displays require orthogonal **X ($\cos\theta$)** and **Y ($\sin\theta$)** coordinate signals rather than three-phase $120^\circ$ voltages, modern marine radars standardized on **resolvers** and optical shaft encoders:

- **Most common modern device:** **Resolvers** are the most common antenna position indicating device used in modern radars {{< q "8-41E3" >}}.
- **Resolver winding geometry:** Resolving an angle $\theta$ into orthogonal $X = R \cos\theta$ and $Y = R \sin\theta$ components requires two stationary outputs in quadrature. A basic resolver therefore contains **a rotor winding and two stator windings oriented 90 degrees apart** {{< q "8-41E4" >}}.

{{< diagram src="diagrams/e8-kt41/synchro-resolver-and-optical-encoder.svg" caption="Antenna-to-display bearing interfaces: 3-phase synchro (8-41E1, E2, E5), modern 2-phase 90° resolver (8-41E3, E4), and optical encoder (8-41E6)." >}}

## Quick Exam Checkpoints

- **Three bearing interfaces:** Radar and ARPA systems can send antenna direction to the display using **3-phase synchros**, **2-phase resolvers**, or **optical encoders** {{< q "8-41E6" >}}, with **synchros** historically keeping the PPI sweep synchronized with antenna rotation {{< q "8-41E1" >}}.
- **Synchro signal path and windings:** Angular data travels on the **stator lines** {{< q "8-41E2" >}}, and the Element 8 pool keys an antenna synchro transmitter as having **two rotor and three stator windings** {{< q "8-41E5" >}}.
- **Resolver prevalence and geometry:** **Resolvers** are the most common position device in modern radars {{< q "8-41E3" >}}, built with **one rotor winding and two stator windings 90 degrees apart** {{< q "8-41E4" >}}.

{{< pool-quiz >}}
