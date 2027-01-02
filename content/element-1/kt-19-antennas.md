---
title: "Antennas"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 19
weight: 19
status: "fact-checked"
summary: "Vertical polarization requirements for VHF and passenger vessels, vertical whip circular radiation patterns vs. long wires, and antenna tuner electrical matching."
questions:
  - "1-19D1"
  - "1-19D2"
  - "1-19D3"
  - "1-19D4"
  - "1-19D5"
  - "1-19D6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement D, Key Topic 19 — 1-19D1 through 1-19D6)"
  - "47 CFR § 80.81 — Antenna requirements for ship stations (eCFR)"
  - "U.S. Navy NEETS Module 10 (NAVEDTRA 14182) — Wave Propagation, Antennas & Polarization"
---

A compliant transmitter can only radiate effectively when paired with an antenna matched to the marine environment. Building on the emergency tuner-bypass configuration in [Equipment Faults]({{< relref "/element-1/kt-18-equipment-faults.md" >}}), this chapter covers polarization, directional patterns, and impedance matching for shipboard antennas.

## Why Marine Antennas Are Vertically Polarized

Two radio stations communicate cleanly only when their antennas share the same polarization. If one station transmits vertically polarized waves and the other listens with a horizontal antenna, cross-polarization wipes out most of the signal (often 20 dB or more). In addition, vertically polarized radio waves travel dramatically farther as **ground waves over conductive seawater** than horizontally polarized waves do, which seawater quickly shorts out.

For both reasons, FCC Part 80 requires:

- **VHF telephony coast, maritime utility, and ship stations:** The shore or on-board antenna **must be vertically polarized** {{< q "1-19D1" >}}.
- **Passenger-vessel radiotelephone installations:** The antenna must be **vertically polarized and as non-directional and efficient as practicable** for transmitting and receiving ground waves over seawater {{< q "1-19D2" >}}.

In practice, the most common GMDSS VHF antenna is a **vertical whip** (or vertically polarized fiberglass collinear). Because neither a *"horizontally polarized circular antenna"* nor a *"long wire antenna"* describes that standard installation, **"None of the above"** is the accurate choice when those are the only named options {{< q "1-19D3" >}}.

## Vertical Whip vs. Long Wire

A ship turns continuously across every compass heading. If your antenna favored fore-and-aft directions like a horizontal long wire, changing course could drop a coast station right into a deep signal null. A **vertical whip** beats a long wire because it **radiates equally well in all horizontal directions** {{< q "1-19D5" >}}. Viewed from directly above, a vertical whip's horizontal radiation pattern is best described as **a circle** (omnidirectional, 360°) {{< q "1-19D6" >}}.

{{< diagram src="diagrams/e1-kt19/whip-vs-longwire.svg" caption="Figure 1. Left: A vertical whip produces a circular, omnidirectional horizontal radiation pattern (equal in all compass headings). Middle: A long wire creates directional lobes with uneven coverage. Right: An antenna tuner matches electrical impedance—never physical length." >}}

## What an Antenna Tuner Actually Does

A marine HF whip cannot physically telescope taller for 2 MHz and shorter for 22 MHz every time you change channels. Instead, an **antenna tuner** sits between the transceiver and antenna and **alters the *electrical* characteristics (reactance and impedance) of the antenna system to match the frequency in use** {{< q "1-19D4" >}}. It does *not* physically lengthen or shorten the metal whip, and it does *not* turn the whip into a half-wave antenna—it simply lets the transmitter deliver maximum power efficiently into whatever frequency you select. For the underlying transmission-line impedance, resonance, and standing-wave theory, see [Element 3 Subelement J]({{< relref "/element-3/subelement-j/_index.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| VHF coast, utility, and ship antenna rule | **Must be vertically polarized** | {{< q "1-19D1" >}} |
| Passenger-vessel radiotelephone antenna | **Vertically polarized, non-directional, efficient** for seawater ground wave | {{< q "1-19D2" >}} |
| Most common GMDSS VHF antenna | **None of the above** (vertical whip, not horizontal circular or long wire) | {{< q "1-19D3" >}} |
| Purpose of an antenna tuner | Alters **electrical characteristics** to match frequency in use | {{< q "1-19D4" >}} |
| Advantage of vertical whip over long wire | **Radiates equally well in all directions** | {{< q "1-19D5" >}} |
| Shape of vertical whip radiation pattern | **A circle** (omnidirectional) | {{< q "1-19D6" >}} |

{{< pool-quiz >}}
