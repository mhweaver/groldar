---
title: "Antenna to Display Interface"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 41
weight: 41
status: "draft"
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

## Overview & Shipboard Context

Even if a radar's magnetron and receiver work flawlessly, the entire display is dangerously useless if the bridge indicator does not track the rotating masthead scanner's exact compass angle degree-for-degree! Commercial marine radars and ARPAs link the spinning antenna pedestal to the wheelhouse display using three proven electromechanical/optical angular transducers: classic **3-phase synchros**, modern **2-phase resolvers**, and digital **optical encoders**.

---

## Three Ways RADAR Antenna Direction Reaches the Display

Formally, **in ARPAs or RADAR systems, antenna direction may be sent to the display via 3-phase synchros, 2-phase resolvers, or optical encoders—so choose Any of the above** {{< q "8-41E6" >}}! Let's break down the classic **synchro** and the modern **resolver** cleanly so you never mix up their winding counts or signal wires.

---

## 1. Classic Synchro Systems (3-Phase Stator Angular Link)

A **synchro** looks like a tiny brushless rotary transformer whose rotor shaft gears directly to the spinning radar scanner:
- **Role in Sweep Synchronization (`8-41E1`):** **The PPI scope sweep and antenna positions are frequently kept in synchronization by the use of synchro systems** {{< q "8-41E1" >}}.
- **Where Angular Information Travels (`8-41E2`):** Steady AC reference voltage (such as 115 V / 60 Hz or 400 Hz) excites the spinning *rotor* winding (`R1–R2`), inducing three unique AC voltages across the stationary outer **stator** coils (`S1, S2, S3` spaced $120^\circ$ apart) that depend uniquely on the shaft's exact angle! Those three stator wires run down the mast to the bridge display's synchro receiver/converter. Therefore, **in a basic synchro system, angular data travels along the stator lines** {{< q "8-41E2" >}}.
- **Synchro Transmitter Windings — Exam Key Watch-Out (`8-41E5`):**
  Read Question `8-41E5` closely! In classic electrical textbooks, a simple torque synchro transmitter has 1 single-phase rotor winding (with *two* rotor leads, `R1` and `R2`!) and 3 Y-connected stator windings (`S1, S2, S3`)—whereas two-winding/two-lead rotor descriptions appear in older marine technician manuals. Check the exact official 2009 FCC Element 8 answer key for `8-41E5`: **FCC explicitly grades Choice B — "Two rotor and three stator windings"** {{< q "8-41E5" >}}! *(Flag this exact pool key—`8-41E5 → B. Two rotor and three stator windings`—so you don't lose an easy point to Choice D!)*

---

## 2. Modern Standard: 2-Phase Resolvers (`90°` Sine & Cosine Stators!)

Because modern fixed-yoke PPI and digital raster/LCD radars need orthogonal **X ($\cos\theta$)** and **Y ($\sin\theta$)** deflection/coordinate voltages directly rather than 3-phase $120^\circ$ voltages, commercial radar manufacturers largely standardized on **resolvers** (and digital optical shaft encoders)!

* **Most Common Modern Device (`8-41E3`):** **Resolvers are the most common type of antenna position indicating device used in modern RADARs** {{< q "8-41E3" >}}.
* **Exact Resolver Winding Geometry (`8-41E4`):** Think of resolving an angle $\theta$ straight into horizontal $X = R \cos\theta$ and vertical $Y = R \sin\theta$ components—which sit at exact **$90^\circ$ right angles** to each other! Therefore, **the basic resolver contains a rotor winding and two stator windings that are 90 degrees apart** {{< q "8-41E4" >}}!

{{< diagram src="diagrams/e8-kt41/synchro-resolver-and-optical-encoder.svg" caption="Antenna-to-display bearing interfaces: 3-phase synchro (8-41E1, E2, E5), modern 2-phase 90° resolver (8-41E3, E4), and optical encoder (8-41E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Synchro vs. Resolver Winding Count (`8-41E4` vs. `8-41E5`):**
  - **Basic Resolver (`8-41E4`):** **1 rotor winding** + **2 stator windings 90° apart** (Choice C!).
  - **Synchro Transmitter (`8-41E5`):** Official FCC 2009 Element 8 key is **B. Two rotor and three stator windings**!
- **Stator Lines Carry Angular Info (`8-41E2`):** Rotor lines carry constant AC excitation; the **stator lines** carry the variable angular position voltages!
- **Modern RADAR Position Device (`8-41E3`):** **Resolvers** (Choice A).

{{< pool-quiz >}}
