---
title: "Installation"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 49
weight: 49
status: "fact-checked"
summary: "Shipboard RADAR installation standards: unshadowed mast location, straight non-horizontal waveguide runs, S-band coax balance, and EMI grounding/bonding/shielding."
questions:
  - "8-49F1"
  - "8-49F2"
  - "8-49F3"
  - "8-49F4"
  - "8-49F5"
  - "8-49F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

Physical installation choices determine a shipboard radar's coverage, feedline reliability, and electromagnetic compatibility throughout its service life. Careful antenna siting avoids blind shadow sectors, straight vertical waveguide runs prevent moisture accumulation, S-band coaxial lines balance attenuation against installation cost, and thorough bonding keeps pulsed transmitter noise out of communications receivers.

## Antenna Siting, Waveguide Routing, S-Band Coax, and EMI Control

### 1. Priority in Locating the RADAR Antenna
While short feedline runs, maintenance access, and mast height are important design factors, mounting a spinning scanner behind a steel exhaust funnel, mast, or cargo crane creates a permanent blind shadow sector and generates false reflections. Accordingly, the most important consideration when locating a radar antenna is placing it in a **location that is not shadowed by other structures** {{< q "8-49F6" >}}.

### 2. Waveguide Routing: Straight Runs and Moisture Prevention
Building on the mechanical limits of [Waveguides-2]({{< relref "/element-8/kt-43-waveguides-2.md" >}}):
- **Install straight:** Every unnecessary bend, twist, or kink in a rectangular waveguide introduces impedance reflections, phase distortion, and higher VSWR, so shipboard waveguides should be installed **as straight as possible to reduce distortion** {{< q "8-49F5" >}}.
- **Avoid long horizontal sections:** Humid air inside a hollow waveguide condenses when cooled along exterior runs, and flat horizontal stretches let liquid water pool along the bottom wall—producing the center-ring display artifacts examined in [Maintenance]({{< relref "/element-8/kt-48-maintenance.md" >}}). Two complementary installation rules reinforce this practice:
  - Long horizontal waveguide runs should be avoided **to prevent accumulation of condensation** {{< q "8-49F3" >}}.
  - Long horizontal waveguide runs should be avoided **because moisture can accumulate in the waveguide** {{< q "8-49F4" >}}.

### 3. Why S-Band Installations Often Use Coaxial Cable Instead of Waveguide
Waveguide cross-sectional dimensions scale directly with wavelength:
- At **9.4 GHz X-band** ($\lambda \approx 3\text{ cm}$), standard rectangular waveguide (`WR-90`) is compact—roughly $1\text{ in} \times 0.5\text{ in}$—and has far lower attenuation than coaxial cable.
- At **3.0 GHz S-band** ($\lambda \approx 10\text{ cm}$), however, rectangular waveguide (`WR-284`) expands to a bulky, expensive **$3\text{ in} \times 1.5\text{ in}$** metal duct, while low-loss air- or foam-dielectric coaxial cable exhibits much lower attenuation at 3 GHz than at 9.4 GHz.

Therefore, coaxial cable is often used for S-band installations instead of waveguide because **losses can be kept reasonable at S-band frequencies and the installation cost is lower** {{< q "8-49F1" >}}.

### 4. Eliminating RADAR Interference in Communications Receivers
High-power radar pulses can couple into adjacent MF, HF, and VHF bridge radios, producing the steady PRF tone described in [Interference Issues]({{< relref "/element-8/kt-27-interference-issues.md" >}}). Eliminating radar interference in a communications receiver requires **properly grounding, bonding, and shielding all units** {{< q "8-49F2" >}}.

{{< diagram src="diagrams/e8-kt49/shipboard-radar-installation-rules.svg" caption="Shipboard RADAR installation standards: unshadowed mast location (8-49F6), straight non-horizontal waveguide runs (8-49F3–F5), S-band coax cost/loss balance (8-49F1), and grounding/bonding/shielding for EMI (8-49F2)." >}}

## Quick Exam Checkpoints

- **Top antenna siting priority:** Even ahead of elevation or short feedlines, the primary siting requirement is a **location that is not shadowed by other structures** {{< q "8-49F6" >}}.
- **Waveguide routing:** Install waveguides **as straight as possible to reduce distortion** {{< q "8-49F5" >}}, and avoid **long horizontal runs** so **condensation / moisture does not accumulate** {{< q "8-49F3" >}} {{< q "8-49F4" >}}.
- **S-band coax and EMI control:** S-band installations often use coaxial cable because **losses are reasonable at S-band frequencies and installation cost is lower** {{< q "8-49F1" >}}; eliminating radar interference in communications receivers requires **grounding, bonding, and shielding all units** {{< q "8-49F2" >}}.

{{< pool-quiz >}}
