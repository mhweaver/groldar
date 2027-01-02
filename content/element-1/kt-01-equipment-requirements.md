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

A commercial maritime transmitter cannot be built in a garage, adapted from an amateur rig, or imported without formal federal approval. Under **47 CFR § 80.203**, maritime transmitting apparatus used aboard U.S. vessels must be **certified by the FCC specifically for Part 80 operations** {{< q "1-1A1" >}}. Certification proves the radio holds its assigned frequency, suppresses spurious harmonics, limits bandwidth, and meets modulation standards so adjacent safety channels stay clean.

Unless an explicit rule exception applies, a station in the maritime services may transmit **only** with equipment carrying that FCC Part 80 certification {{< q "1-1A2" >}}. Distinguish each agency's role carefully: the **U.S. Coast Guard** inspects vessels and enforces maritime safety rules, and the **IMO** and **ITU** set international standards, but neither body grants U.S. FCC transmitter certification—nor does a manufacturer's own marketing label.

## Offshore Range and Small Passenger Vessels

Near shore, VHF radiotelephony handles line-of-sight communications reliably out to roughly 20 nautical miles (depending primarily on antenna height). Once a small passenger vessel ventures beyond that coastal horizon—tested on the exam as sailing **20 to 150 nautical miles from the nearest land**—line-of-sight VHF alone is no longer enough to reach rescue authorities or coast stations. Under the exam's Subpart S carriage rule, those vessels must also carry an **MF-HF SSB transceiver** capable of operating on medium-frequency distress and working channels {{< q "1-1A3" >}}.

*(Modern regulatory note: Under current **47 CFR § 80.905(a)(2)**, Subpart S updated the intermediate MF distance band for small passenger vessels to 20–100 nautical miles, with additional long-range equipment required beyond 100 and 200 nautical miles. For the 2009 FCC Element 1 exam, remember **20–150 nautical miles → MF-HF SSB transceiver**.)*

## Digital Selective Calling (DSC)

Modern maritime radios pair voice channels with **Digital Selective Calling (DSC)**, an automated signaling protocol central to **[GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}})** that transmits a vessel's Maritime Mobile Service Identity (MMSI), nature of distress, and position in a brief, error-protected burst. When you need to fire off a standardized distress alert or place a direct digital call to a specific ship or coast station, the **DSC controller** is the unit programmed to initiate those transmissions {{< q "1-1A4" >}}.

Keep the roles of companion bridge devices straight:

- **[NAVTEX]({{< relref "/element-1/kt-24-navtex.md" >}})** is a *receive-only* broadcast system for maritime safety information.
- **GPS** supplies position and time *into* the radio, rather than transmitting alerts on its own.
- A **scanning watch receiver** listens across channels without originating selective calls.

## Transmitter Power Limits: MF vs. VHF

Maritime radio rules balance two opposite risks: transmitting too weakly to be heard in an emergency on medium frequencies, and transmitting so strongly on shared VHF channels that one vessel blanks out an entire harbor.

- **Compulsorily fitted MF transmitters (minimum power):** Because MF ground waves and sky waves must bridge long stretches of open water through atmospheric static, the FCC sets a *floor*. A compulsorily fitted vessel's medium-frequency transmitter must deliver **at least 60 watts peak envelope power (PEP)** on single-sideband radiotelephony (such as J3E on 2182 kHz) {{< q "1-1A5" >}}.
- **Shipboard VHF FM transmitters (maximum power):** On marine VHF **F3E (FM voice)** channels, propagation is line-of-sight and channels are tightly shared across busy ports. Here the FCC sets a *ceiling*: shipboard transmitters using F3E emission may **not exceed 25 watts carrier power** {{< q "1-1A6" >}}. Operators routinely drop power down to **1 watt** for close-quarters harbor and bridge-to-bridge traffic (see [VHF Equipment Controls]({{< relref "/element-1/kt-13-vhf-equipment-controls.md" >}})), stepping up to 25 watts only when distance or weak signals demand it.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| U.S. marine transmitter requirement | Certified by the **FCC** for **Part 80** operations (not USCG/IMO) | {{< q "1-1A1" >}} |
| Authorized maritime transmitters | Only FCC Part 80-certified transmitters unless specifically excepted | {{< q "1-1A2" >}} |
| Small passenger vessel (20–150 nm offshore) | Must add an **MF-HF SSB transceiver** (current eCFR § 80.905 tier starts at 20–100 nm) | {{< q "1-1A3" >}} |
| Unit that initiates distress alerts & selective calls | **DSC controller** (NAVTEX/watch rx are receive-only; GPS only supplies position) | {{< q "1-1A4" >}} |
| Minimum MF power (compulsory vessel) | At least **60 W PEP** (a *floor* to ensure offshore reach) | {{< q "1-1A5" >}} |
| Maximum shipboard VHF F3E FM voice power | **25 W** carrier power (a *ceiling* to prevent harbor congestion) | {{< q "1-1A6" >}} |

{{< pool-quiz >}}
