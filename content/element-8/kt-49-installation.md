---
title: "Installation"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 49
weight: 49
status: "draft"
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

## Overview & Shipboard Context

Installing a brand-new commercial radar aboard a vessel determines how well that system performs for the next 15 years at sea. Putting the scanner in the wrong spot behind a smokestack or crane creates a deadly permanent **blind shadow sector**; running long flat horizontal waveguides traps puddles of sea condensation; neglecting proper hull bonding sprays pulsing radar noise across every bridge VHF and HF radio! Key Topic 49 nails down the six golden rules of shipboard radar installation.

---

## Antenna Siting, Waveguide Routing, S-Band Coax, and Shipboard EMI Control

### 1. #1 Priority in Locating the RADAR Antenna (`8-49F6`)
While short feedline runs, easy maintenance access, and good mast height are all welcome bonuses, nothing is more dangerous than bolting a spinning radar scanner right behind a steel exhaust funnel, cargo mast, or kingpost—which casts a permanent blind radar shadow across approaching vessels (and bounces false ghost reflections right back into the receiver!).

Therefore, **the most important factor to consider in locating the RADAR antenna is that the antenna is in a location that is not shadowed by other structures** {{< q "8-49F6" >}}.

### 2. Waveguide Installation Rules: Straight & Avoid Long Horizontal Runs (`8-49F3`, `F4`, `F5`)
- **Install Straight (`8-49F5`):** Every unnecessary bend, twist, or kink in a rectangular waveguide invites impedance reflections, phase distortion, and higher VSWR! Therefore, **install shipboard RADAR waveguides as straight as possible to reduce distortion** {{< q "8-49F5" >}}.
- **Avoid Long Horizontal Sections (`8-49F3` & `8-49F4`):** Warm humid engine-room or bridge air rising inside a hollow metal waveguide condenses into liquid water whenever it hits cold sea-air sections—and flat horizontal stretches let condensed water pool right on the bottom wall! Both exam questions reinforce this exact marine rule:
  - **Long horizontal runs of waveguide should be avoided to prevent accumulation of condensation** {{< q "8-49F3" >}}.
  - **avoid long horizontal waveguide runs because moisture can accumulate in the waveguide** {{< q "8-49F4" >}}.

### 3. Why S-Band Installations Often Use Coaxial Cable Instead of Waveguide (`8-49F1`)
Compare the physical dimensions of rectangular waveguide across the two marine radar bands!
- At **9.4 GHz X-band** ($\lambda \approx 3\text{ cm}$), rectangular waveguide (`WR-90`) is sleek and compact—roughly $1\text{ in} \times 0.5\text{ in}$—easy to run up a mast, while coax loss at 9.4 GHz is brutally high.
- At **3.0 GHz S-band** ($\lambda \approx 10\text{ cm}$), however, rectangular waveguide (`WR-284`) balloons to a huge, heavy, expensive **$3\text{ in} \times 1.5\text{ in}$** rectangular metal duct—while modern low-loss air/foam-dielectric coaxial hardline suffers far *lower* attenuation at 3 GHz than at 9.4 GHz!

Therefore, **coaxial cable is often used for S-band installations instead of a waveguide because losses can be kept reasonable at S-band frequencies and the installation cost is lower** {{< q "8-49F1" >}}.

### 4. Eliminating RADAR Interference to Shipboard Communications Receivers (`8-49F2`)
A 25-kilowatt marine radar pulsing at 1,000 Hz right next to sensitive MF/HF/VHF bridge radios will inject an annoying steady PRF buzz into every radio speaker unless every chassis, cable braid, and modulator housing is tightly tied to a low-impedance shipboard RF ground! Therefore, **eliminating RADAR interference in a communications receiver requires properly grounding, bonding, and shielding all units** {{< q "8-49F2" >}}.

{{< diagram src="diagrams/e8-kt49/shipboard-radar-installation-rules.svg" caption="Shipboard RADAR installation standards: unshadowed mast location (8-49F6), straight non-horizontal waveguide runs (8-49F3–F5), S-band coax cost/loss balance (8-49F1), and grounding/bonding/shielding for EMI (8-49F2)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Top Antenna Siting Priority (`8-49F6`):** Even ahead of height or short cable runs, **the most important factor** is **a location that is not shadowed by other structures**!
- **S-Band Coax Rationale (`8-49F1`):** **Losses are reasonable at S-band** (3 GHz vs. 9.4 GHz) AND **installation cost is lower** than massive 3-inch S-band waveguide!
- **Three Magic EMI Words (`8-49F2`):** **Grounding, bonding, and shielding** all units!

{{< pool-quiz >}}
