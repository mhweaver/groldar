---
title: "Equipment Requirements"
element: 1
subelement: "A"
subelement_title: "Rules & Regulations"
key_topic: 1
weight: 1
status: "fact-checked"
summary: "FCC Part 80 transmitter certification, offshore small-passenger MF/HF requirements, DSC distress alerting, and MF/VHF power limits."
questions:
  - "1-1A1"
  - "1-1A2"
  - "1-1A3"
  - "1-1A4"
  - "1-1A5"
  - "1-1A6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement A, Key Topic 1 — 1-1A1 through 1-1A6)"
  - "47 CFR § 80.203 — Authorization of transmitters for licensing (eCFR)"
  - "47 CFR § 80.215 — Transmitter power (eCFR)"
  - "47 CFR § 80.905 & § 80.909 — Small passenger vessel radio equipment and transmitter power (eCFR)"
---

Every commercial vessel radio installation begins with transmitting equipment authorized for maritime service and matched to the vessel's operating range.

## FCC Part 80 Equipment Certification

A commercial maritime transmitter cannot be built in a garage, adapted from an amateur rig, or imported without formal federal approval. Under **47 CFR § 80.203**, maritime transmitting apparatus used aboard U.S. vessels must be **certified by the FCC** for Part 80 operations {{< q "1-1A1" >}}. Certification proves the radio holds its assigned frequency, suppresses spurious harmonics, limits bandwidth, and meets modulation standards so adjacent safety channels stay clean.

Unless an explicit rule exception applies, a maritime station may transmit only with equipment carrying that **FCC Part 80 certification** {{< q "1-1A2" >}}. While the U.S. Coast Guard inspects vessels and enforces maritime safety rules, and the IMO and ITU establish international standards, only the FCC certifies transmitters for U.S. commercial maritime service.

## Offshore Range and Transmitter Power Limits

Near shore, VHF radiotelephony handles line-of-sight communications reliably out to roughly 20 nautical miles, depending primarily on antenna height. Once a small passenger vessel ventures beyond that coastal horizon—**20 to 150 nautical miles** from the nearest land under the 2009 pool's Subpart S tier—line-of-sight VHF alone can no longer reliably reach rescue authorities or coast stations. Those vessels must also carry an **MF-HF SSB transceiver** capable of operating on medium-frequency distress and working channels {{< q "1-1A3" >}}.

> **Note:** Under current **47 CFR § 80.905(a)(2)**, the intermediate MF distance band for small passenger vessels is 20–100 nautical miles, with additional long-range equipment required beyond 100 and 200 nautical miles.

Because MF and VHF serve different ranges, FCC power rules balance two opposite risks—transmitting too weakly to be heard in an emergency on open water, and transmitting so strongly in port that one vessel blanks out an entire harbor:

- **MF transmitter floor:** Because MF ground waves and sky waves must bridge long stretches of open water through atmospheric static, a compulsorily fitted vessel's MF single-sideband transmitter must deliver at least **60 watts PEP** (peak envelope power) on radiotelephony, such as J3E on 2182 kHz {{< q "1-1A5" >}}.
- **VHF FM transmitter ceiling:** On marine VHF **F3E (FM voice)** channels, propagation is line-of-sight and channels are tightly shared across busy ports. Shipboard VHF transmitters using F3E emission may not exceed **25 watts** carrier power {{< q "1-1A6" >}}. Operators routinely drop power to 1 watt for close-quarters harbor and bridge-to-bridge traffic (see [VHF Equipment Controls]({{< relref "/element-1/kt-13-vhf-equipment-controls.md" >}})), stepping up to 25 watts only when distance or weak signals demand it.

{{< diagram src="diagrams/e1-kt01/offshore-equipment-tiers.svg" caption="Figure 1. Small passenger vessel offshore radio distance tiers comparing current 47 CFR § 80.905 (20–100 NM) with the legacy 2009 FCC pool tier (20–150 NM), alongside VHF 25 W ceiling and MF 60 W PEP floor." >}}

## Digital Selective Calling (DSC)

Modern maritime radios pair those voice transmitters with **Digital Selective Calling (DSC)**, an automated signaling protocol central to **[GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}})** that sends a vessel's Maritime Mobile Service Identity (MMSI), nature of distress, and position in a brief, error-protected burst. The **DSC controller** is the unit programmed to initiate both standardized distress alerts and direct digital calls to specific ships or coast stations {{< q "1-1A4" >}}. It works alongside companion bridge gear—GPS supplies position and time, a scanning watch receiver monitors channels passively, and **[NAVTEX]({{< relref "/element-1/kt-24-navtex.md" >}})** receives broadcast safety information.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| U.S. marine transmitter requirement | Certified by the **FCC** for **Part 80** operations | {{< q "1-1A1" >}} |
| Authorized maritime transmitters | Only FCC Part 80-certified units (unless excepted) | {{< q "1-1A2" >}} |
| Small passenger vessel (20–150 nm offshore) | Must add an **MF-HF SSB transceiver** (current eCFR: 20–100 nm) | {{< q "1-1A3" >}} |
| Unit that initiates distress alerts & selective calls | **DSC controller** | {{< q "1-1A4" >}} |
| Minimum MF power (compulsory vessel) | At least **60 W PEP** floor | {{< q "1-1A5" >}} |
| Maximum shipboard VHF F3E FM voice power | **25 W** carrier power ceiling | {{< q "1-1A6" >}} |

{{< pool-quiz >}}
