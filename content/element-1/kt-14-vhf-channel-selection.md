---
title: "VHF Channel Selection"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 14
weight: 14
status: "fact-checked"
summary: "Key marine VHF channel roles (Ch 16, 70, 13, 08, 28, 06, 22A), simplex vs. duplex operation, and the 121.5 MHz A3E aircraft distress frequency."
questions:
  - "1-14C1"
  - "1-14C2"
  - "1-14C3"
  - "1-14C4"
  - "1-14C5"
  - "1-14C6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement C, Key Topic 14 — 1-14C1 through 1-14C6)"
  - "47 CFR § 80.373 — Private communications frequencies (VHF maritime mobile band) (eCFR)"
  - "47 CFR § 80.313 & § 87.187 — Distress frequencies (156.8 MHz, 156.525 MHz, 121.5 MHz) (eCFR)"
---

Once you know how the [VHF equipment controls]({{< relref "/element-1/kt-13-vhf-equipment-controls.md" >}}) behave, selecting the dedicated channel for each task ensures routine shipboard traffic does not interfere with distress or maneuvering exchanges.

## Choosing the Right Marine VHF Channel

Each channel in the 156–162 MHz maritime VHF band has a dedicated job so emergency traffic, ship maneuvering, digital alerts, and routine chatter stay separated.

- **Channel 16 (`156.800 MHz`, simplex):** The international voice distress, safety, and calling channel. VHF-FM-equipped vessels must monitor **Channel 16** at all times while at sea {{< q "1-14C1" >}}, unless operating under the Area A1 VTS exception covered in [Watchkeeping]({{< relref "/element-1/kt-03-watchkeeping.md" >}}).
- **Channel 70 (`156.525 MHz`, simplex):** Reserved exclusively for **Digital Selective Calling (DSC)** alerts and digital calls {{< q "1-14C3" >}}. Never transmit voice on Channel 70.
- **Channel 13 (`156.650 MHz`, simplex):** Used for the required **[bridge-to-bridge]({{< relref "/element-1/kt-07-bridge-to-bridge-operations.md" >}})** navigational safety watch in most areas of the continental United States {{< q "1-14C4" >}}. Channel 67 is designated on segments of the lower Mississippi River.
- **Channel 08 (`156.400 MHz`, simplex):** A primary **commercial intership** working channel for routine ship-to-ship voice traffic {{< q "1-14C5" >}}. By contrast, Channel 22A is USCG liaison, Channel 16 is calling/distress, and Channel 70 is DSC-only.
- **Channel 28 (`157.400 MHz TX / 162.000 MHz RX`, duplex):** A **public correspondence** (paired-frequency) channel used to place a **shore telephone** call through a marine operator or public coast station {{< q "1-14C6" >}}. Channel 06 is reserved for intership safety and search-and-rescue.

{{< diagram src="diagrams/e1-kt14/vhf-channel-roles.svg" caption="Figure 1. Top: Simplex channels let nearby vessels hear both sides of safety exchanges, whereas duplex channels pair separate ship-TX and shore-TX frequencies for public coast telephone links. Bottom: Key FCC Element 1 marine VHF channel assignments." >}}

## Aircraft vs. Marine Distress Modes

Search-and-rescue operations frequently pair surface vessels with spotter planes and helicopters, so mariners should know how aviation emergency frequencies differ from the marine VHF band. Marine radios use **FM voice (`F3E`, frequency modulation, or `G3E`, phase modulation/indirect FM)**, whereas civil aircraft distress communications operate on **`121.500 MHz`** using **double-sideband AM voice (`A3E`)**, not FM {{< q "1-14C2" >}}. Military aircraft use `243.000 MHz` (also `A3E`), while marine Channel 70 (`156.525 MHz`) carries digital DSC using **`G2B`** (phase-modulated digital subcarrier) under **47 CFR § 80.207(d)** rather than aviation voice.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| VHF channel monitored continuously at sea | **Channel 16** (156.800 MHz) | {{< q "1-14C1" >}} |
| Aircraft distress frequency & emission | **`121.500 MHz — A3E`** (AM voice, not FM) | {{< q "1-14C2" >}} |
| VHF channel used *only* for DSC | **Channel 70** (156.525 MHz) | {{< q "1-14C3" >}} |
| Bridge-to-bridge watch channel (most U.S.) | **Channel 13** (156.650 MHz) | {{< q "1-14C4" >}} |
| Routine ship-to-ship voice working channel | **Channel 08** (Ch 22A is USCG liaison) | {{< q "1-14C5" >}} |
| Shore telephone (public coast) channel | **Channel 28** (duplex public correspondence) | {{< q "1-14C6" >}} |

{{< pool-quiz >}}
