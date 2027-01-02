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

## Site Selection & Feedline Routing

### Unshadowed Mast Location
Short feedline runs, maintenance access, and mast height all matter during layout, yet mounting a spinning scanner behind a steel exhaust funnel, mast, or cargo crane creates a permanent blind shadow sector and false echoes. The top priority when siting a marine radar antenna is an **unshadowed location** clear of surrounding structures {{< q "8-49F6" >}}.

### Straight, Moisture-Free Waveguide Runs
Building on the mechanical limits of [Waveguides-2]({{< relref "/element-8/kt-43-waveguides-2.md" >}}), every unnecessary bend, twist, or kink in rectangular waveguide introduces impedance reflections, phase distortion, and higher VSWR—so install shipboard waveguides **as straight as possible** to minimize distortion {{< q "8-49F5" >}}. Equally important, avoid long horizontal stretches: warm, humid air inside a hollow pipe condenses when cooled along exterior runs, allowing liquid water to pool along flat bottom walls and produce the center-ring artifacts examined in [Maintenance]({{< relref "/element-8/kt-48-maintenance.md" >}}). Avoiding long horizontal runs keeps **condensation and moisture** from accumulating inside the waveguide {{< q "8-49F3" >}} {{< q "8-49F4" >}}.

### S-Band Coaxial Cable vs. Waveguide
Waveguide dimensions scale directly with wavelength. At 9.4 GHz X-band ($\lambda \approx 3\text{ cm}$), standard `WR-90` waveguide is compact (roughly $1\text{ in} \times 0.5\text{ in}$) with far lower loss than coax. At 3.0 GHz S-band ($\lambda \approx 10\text{ cm}$), however, `WR-284` waveguide swells into a bulky, costly $3\text{ in} \times 1.5\text{ in}$ metal duct, while low-loss air- or foam-dielectric coax performs far better at 3 GHz than at 9.4 GHz. Consequently, S-band installations often use coaxial cable because **losses stay reasonable** and installation cost is lower {{< q "8-49F1" >}}.

## Electromagnetic Compatibility

Even a clean masthead feedline fails commissioning if pulsed transmitter energy leaks into neighboring bridge radios. High-power radar pulses couple easily into adjacent MF, HF, and VHF communications receivers, producing the steady PRF tone described in [Interference Issues]({{< relref "/element-8/kt-27-interference-issues.md" >}}). Preventing that interference requires thorough **grounding, bonding, and shielding** of every unit in the installation {{< q "8-49F2" >}}.

{{< diagram src="diagrams/e8-kt49/shipboard-radar-installation-rules.svg" caption="Shipboard RADAR installation standards: unshadowed mast location (8-49F6), straight non-horizontal waveguide runs (8-49F3–F5), S-band coax cost/loss balance (8-49F1), and grounding/bonding/shielding for EMI (8-49F2)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| S-band coaxial feed | Losses stay reasonable at 3 GHz and installation cost is lower | {{< q "8-49F1" >}} |
| Comm-RX EMI prevention | Properly ground, bond, and shield all radar units | {{< q "8-49F2" >}} |
| Horizontal run (condensation) | Avoid long horizontal runs to prevent condensation buildup | {{< q "8-49F3" >}} |
| Horizontal run (moisture) | Avoid long horizontal runs so moisture cannot pool inside | {{< q "8-49F4" >}} |
| Straight waveguide runs | Install as straight as possible to reduce signal distortion | {{< q "8-49F5" >}} |
| Top antenna siting priority | Choose a location unshadowed by other shipboard structures | {{< q "8-49F6" >}} |

{{< pool-quiz >}}
