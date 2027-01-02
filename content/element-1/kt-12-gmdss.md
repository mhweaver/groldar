---
title: "GMDSS"
element: 1
subelement: "B"
subelement_title: "Communications Procedures"
key_topic: 12
weight: 12
status: "fact-checked"
summary: "Fundamental concept and purpose of GMDSS, linking shore SAR authorities with nearby ships, vessel safety responsibilities, and SOLAS 300-GT applicability."
questions:
  - "1-12B1"
  - "1-12B2"
  - "1-12B3"
  - "1-12B4"
  - "1-12B5"
  - "1-12B6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement B, Key Topic 12 — 1-12B1 through 1-12B6)"
  - "47 CFR Part 80, Subpart W (§ 80.1065–§ 80.1085) — Global Maritime Distress and Safety System (eCFR)"
  - "USCG NAVCEN — GMDSS Overview & Sea Areas A1–A4"
---

The Global Maritime Distress and Safety System (GMDSS) unifies satellite alerting, terrestrial digital selective calling, and survival-craft locating beacons into an automated worldwide safety network.

## Why GMDSS Replaced Manual Morse Code

Under the old radiotelegraph system, a sinking ship sent manual SOS dots and dashes hoping another vessel within a few hundred miles happened to have a radio officer listening on 500 kHz. The **Global Maritime Distress and Safety System (GMDSS)** replaced that ship-to-ship gamble with an automated, satellite-and-digital safety net.

The **fundamental concept** of GMDSS is straightforward: **automate and improve emergency communications** across the maritime industry {{< q "1-12B1" >}}. Its **primary purpose** is to give the world's shipping fleet a reliable, standardized way to summon rescue from anywhere on the globe {{< q "1-12B2" >}}. Rather than lowering commercial message costs or serving as collision-avoidance radar, every component in the network exists strictly for safety of life at sea.

## Linking Shore SAR Authorities and Nearby Shipping

GMDSS shifts the center of distress coordination ashore. The system is primarily based on **linking shore search and rescue (SAR) authorities** with shipping in the immediate vicinity of a vessel needing assistance {{< q "1-12B4" >}}. In practice, that single architecture achieves three simultaneous goals {{< q "1-12B3" >}}:

1. **Shoreside SAR authorities** are alerted rapidly to a distress situation (via 406 MHz EPIRB, satellite, or HF/MF/VHF [DSC]({{< relref "/element-1/kt-01-equipment-requirements.md" >}})).
2. **Nearby ships** in the immediate vicinity receive rapid alerts so they can divert immediately.
3. **Both shore and vessels** cooperate in a **coordinated SAR operation** with minimum delay.

{{< diagram src="diagrams/e1-kt12/gmdss-sea-areas.svg" caption="Figure 1. GMDSS defines four Sea Areas (A1–A4) by available shore and satellite coverage so vessels carry equipment matched to their actual voyages." >}}

## Vessel Responsibilities and Who Must Carry GMDSS

GMDSS succeeds only when every equipped vessel pulls its weight in the network. Every ship carries the responsibility to perform the communications functions essential for the **safety of its own ship and other ships** {{< q "1-12B5" >}}—including distress alerting, SAR coordination, on-scene communications, locating signals (SARTs), and receiving Maritime Safety Information (NAVTEX/SafetyNET), as detailed in [Subelement D]({{< relref "/element-1/subelement-d/_index.md" >}}).

Internationally, GMDSS carriage is required for **SOLAS Convention ships of 300 gross tons or more** (along with passenger vessels carrying more than 12 passengers on international voyages) {{< q "1-12B6" >}}, with dedicated operator staffing covered in [License Requirements]({{< relref "/element-1/kt-02-license-requirements.md" >}}). Smaller domestic or voluntary vessels may still adopt individual GMDSS pieces—like VHF-DSC and a 406 MHz EPIRB—for their own safety, even though they fall outside the mandatory SOLAS threshold.

> **Go deeper:** For the technician-level wiring, NMEA interfaces, and maintenance of shipboard GMDSS systems, see [Element 3 Subelement N]({{< relref "/element-3/subelement-n/_index.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Fundamental concept of GMDSS | **Automate & improve emergency comms** in maritime industry | {{< q "1-12B1" >}} |
| Primary purpose of GMDSS | **Automate & improve emergency comms** for world shipping | {{< q "1-12B2" >}} |
| Basic concept (3 simultaneous outcomes) | Alert shore + alert nearby ships + **coordinated SAR** | {{< q "1-12B3" >}} |
| System basis of GMDSS | Link **shore SAR authorities** with **nearby shipping** | {{< q "1-12B4" >}} |
| Responsibility of vessels under GMDSS | Comms essential for **own ship and other ships' safety** | {{< q "1-12B5" >}} |
| Who is required to carry GMDSS | **SOLAS Convention ships ≥ 300 gross tons** | {{< q "1-12B6" >}} |

{{< pool-quiz >}}
