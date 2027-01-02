---
title: "Element 3: General Radiotelephone (GROL)"
element: 3
weight: 3
status: "fact-checked"
exam_meta: "Written exam · 100 questions · 75 correct (75%) to pass"
summary: "Electronic fundamentals, RF circuits, digital logic, receivers, transmitters, antennas, avionics, maritime systems, test equipment, and safety for the FCC General Radiotelephone Operator License."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "47 CFR Part 13 — Commercial Radio Operators (§§ 13.7, 13.8, 13.201, 13.203)"
  - "47 CFR Part 80 (§ 80.151, § 80.169) and Part 87 (§ 87.73) — Maritime and Aviation Service Operator Requirements"
  - "U.S. Navy Electricity and Electronics Training Series (NEETS, NAVEDTRA 14173–14196)"
  - "FCC OET Bulletin 65 — Evaluating Compliance with FCC Guidelines for Human Exposure to Radiofrequency Electromagnetic Fields"
---

The **General Radiotelephone Operator License (GROL, code `PG`)** is the FCC's core technical credential for anyone who adjusts, maintains, or internally repairs commercial radiotelephone equipment. Earning it requires passing **Element 1** (maritime operating law and procedure) together with **Element 3**—a 100-question written examination drawn from the 600-question official FCC pool (one question per Key Topic), with **75 correct (75%)** required to pass.

[Element 1]({{< relref "/element-1/_index.md" >}}) asked whether you can legally operate a radio from the outside; **Element 3 asks whether you understand what happens once you take the cover off**. Under **47 CFR Part 13** (§§ 13.7, 13.201), **Part 80** (§ 80.151), and **Part 87** (§ 87.73), a GROL holder is trusted to keep licensed aviation, maritime, and international fixed public transmitters on frequency, within authorized bandwidth, free of spurious emissions, and safe for crews and bystanders. Every one of the 17 subelements in Element 3 exists to support that single responsibility.

## Why These 17 Subelements Belong Together

At first glance, 100 Key Topics spanning Ohm's Law, digital flip-flops, avionics landing beacons, marine NMEA buses, and RF radiation limits can look like a grab bag of unrelated subjects. In practice, they form a continuous chain from physical law to field service—each layer giving you the language needed for the next:

1. **Physics and Quantitative Tools ([Subelements A]({{< relref "/element-3/subelement-a/_index.md" >}})–[B]({{< relref "/element-3/subelement-b/_index.md" >}}), KT 1–18):** Every radio fault eventually reduces to voltage, current, stored energy, phase, and impedance. Subelement A builds the physical intuition—how conductors, dielectrics, magnetic fields, and semiconductors behave—while Subelement B turns that intuition into calculation. Without RMS conversions, power triangles, RC/RL time constants, and complex impedance, you cannot read a datasheet or predict why a stage misbehaves.
2. **Building Blocks of Real Hardware ([Subelements C]({{< relref "/element-3/subelement-c/_index.md" >}})–[E]({{< relref "/element-3/subelement-e/_index.md" >}}), KT 19–40):** Once you know how energy and reactance work, you can see *why* real components exist. Passive parts, transformers, regulators, diodes, thyristors, and transistors (Subelement C) combine into resonant tanks, op-amp stages, and frequency-synthesizing PLLs (Subelement D). Modern radios wrap those analog RF paths in digital control, timing, memory, and microcontroller logic (Subelement E), so a technician has to trace both schematics and logic states on the same board.
3. **Complete Radio Signal Chains and Power ([Subelements F]({{< relref "/element-3/subelement-f/_index.md" >}})–[I]({{< relref "/element-3/subelement-i/_index.md" >}}), KT 41–62):** Here the building blocks assemble into working communications systems. You follow weak signals through a superheterodyne receiver (Subelement F), shape and amplify high-power RF in a transmitter without generating illegal distortion (Subelement G), and encode voice or data onto a carrier via FM, SSB, or pulses (Subelement H)—all sustained by batteries, chargers, motors, and generators (Subelement I) that must hold up when shore power fails.
4. **Getting Signals Into Space and Keeping Them Healthy ([Subelements J]({{< relref "/element-3/subelement-j/_index.md" >}})–[L]({{< relref "/element-3/subelement-l/_index.md" >}}), KT 63–81):** A perfect radio attached to a mismatched feedline or a poorly installed mast still fails on the air. Subelement J connects transmitter output power to radiated signal strength across transmission lines, traps, isolators, and antennas. Subelement K applies those RF and navigation principles to the cockpit (DME, VOR, ILS, ADF, and transponders), where precision directly protects lives. Subelement L then hands you the bench tools—meters, oscilloscopes, spectrum analyzers, TDRs, and rework methods—needed to verify performance and isolate faults systematically.
5. **Specialized Commercial Systems and Human Safety ([Subelements M]({{< relref "/element-3/subelement-m/_index.md" >}})–[Q]({{< relref "/element-3/subelement-q/_index.md" >}}), KT 82–100):** The closing subelements place your core electronics knowledge into modern operational environments: digital modulation, coding, and SDR/DSP architectures (Subelement M); shipboard VHF, HF/SITOR, GMDSS survival beacons, NAVTEX, and NMEA networks (Subelement N); pulse radar fundamentals that bridge into [Element 8]({{< relref "/element-8/_index.md" >}}) (Subelement O); and LEO, INMARSAT, and GPS satellite links (Subelement P). Subelement Q closes the loop with the non-negotiable boundary around all field work—FCC **OET Bulletin 65** RF exposure limits, lightning grounding, shock protection, and shop safety.

## How to Approach the Material

Because later subelements constantly reuse earlier concepts, read Element 3 as a connected system rather than isolated exam items. When you study a receiver IF filter in Subelement F or a transmitter Pi-network in Subelement G, notice how it is just Subelement A's reactance and Subelement D's resonance applied to a specific job. When you trace an avionics glideslope receiver or a marine SSB installation, you are combining antennas, modulation, and troubleshooting into real service scenarios.

Keep a basic scientific calculator beside you through the math, circuit, transmitter, power, and antenna chapters so you build speed with phase angles, decibels, and impedance conversions. Pay close attention to the 17 official FCC schematic and block-diagram figures embedded throughout the pool—they test whether you can *read* a circuit rather than merely name its parts.

> **Note on pool vintage:** The official FCC Element 3 question pool was approved on June 25, 2009. Some questions reflect legacy hardware and test setups alongside enduring physics and circuit theory. Each Key Topic teaches the underlying engineering cleanly, gives the exact answers required on the exam, and flags modern practice where standards or equipment have evolved.
