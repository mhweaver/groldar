---
title: "Watchkeeping"
element: 1
subelement: "A"
subelement_title: "Rules & Regulations"
key_topic: 3
weight: 3
status: "fact-checked"
summary: "Compulsory VHF Ch 16 and 2182 kHz watches, twice-hourly silent periods, VTS Area A1 exceptions, and mandatory GMDSS DSC watchkeeping bands."
questions:
  - "1-3A1"
  - "1-3A2"
  - "1-3A3"
  - "1-3A4"
  - "1-3A5"
  - "1-3A6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement A, Key Topic 3 — 1-3A1 through 1-3A6)"
  - "47 CFR § 80.147, § 80.148, § 80.301, § 80.304, § 80.305, § 80.309, § 80.310 — Safety watch requirements (eCFR)"
  - "USCG NAVCEN — GMDSS Watchkeeping and DSC Distress Channels"
---

## Why Continuous Watches Exist

A distress call only saves lives if someone hears it. Before automated Digital Selective Calling (DSC) became universal, every compulsorily equipped ship relied on human ears monitoring shared international calling-and-distress channels. That is why compulsory radiotelephone stations keep a **continuous watch on VHF Channel 16 (156.8 MHz)** at sea {{< q "1-3A1" >}}.

For **non-GMDSS compulsory cargo ships** navigating outside a harbor or port (and not inside a Vessel Traffic Service area), one short-range channel is not enough: while underway in open water, they must maintain a continuous voice watch on **both 2182 kHz (medium-frequency SSB) and VHF Channel 16** {{< q "1-3A2" >}}. *(Under current **47 CFR § 80.305**, the 2182 kHz watch applies to vessels not carrying MF-DSC while beyond VHF communication range of the nearest VHF coast station.)* In the open sea, **Channel 16** remains the universal voice [distress]({{< relref "/element-1/kt-10-distress-communications.md" >}}) and calling channel that compulsory non-GMDSS vessels monitor at all times {{< q "1-3A3" >}}. (Channel 6 is intership safety, Channel 8 is commercial intership, and Channel 70 is *exclusively* for automated DSC digital calls—never voice watchkeeping.)

## Twice-Hourly Silent Periods on 2182 kHz

A distant lifeboat or sinking vessel running on a weak battery transmits a faint voice signal that is easily buried beneath routine chatter. To give those weak distress calls an unobstructed listening window, stations keeping watch on **2182 kHz** observe a **3-minute silent period twice every hour**, starting at **:00 and :30 minutes past the hour** (i.e., `:00–:03` and `:30–:33` UTC) {{< q "1-3A4" >}}. During those windows, routine traffic and transmitter tests on 2182 kHz are strictly prohibited; only distress, urgency, and safety transmissions may break the silence.

{{< diagram src="diagrams/e1-kt03/silent-periods-watch.svg" caption="Figure 1. Left: Twice-hourly 3-minute silent periods on 2182 kHz (:00–:03 and :30–:33) protect weak distress calls. Right: Continuous non-GMDSS voice watch frequencies versus mandatory GMDSS DSC automated watch bands." >}}

## Channel 16 and the VTS Area A1 Exception

In congested ports served by a **Vessel Traffic Service (VTS)**, pilots and bridge teams must focus intently on navigational advisories and collision-avoidance calls. Recognizing that practical workload, FCC rules state three key facts about VHF Channel 16 watches {{< q "1-3A5" >}}:

1. A Channel 16 watch is compulsory at sea until further notice **unless** the vessel is operating inside a VTS system.
2. When a vessel is in **Sea Area A1**, subject to the **Bridge-to-Bridge Act**, and operating inside a **VTS system**, it is relieved from keeping a separate Ch 16 watch *provided* it continuously monitors **both Channel 13** ([bridge-to-bridge]({{< relref "/element-1/kt-07-bridge-to-bridge-operations.md" >}}) navigational safety) **and the designated VTS channel**.
3. Outside Sea Area A1—in **Sea Areas A2, A3, and A4**—keeping a Ch 16 watch remains **always compulsory**. *(In current **47 CFR § 80.148(b)**, the VTS watch exception is worded for vessels subject to the Bridge-to-Bridge Act and participating in a VTS system while maintaining watch on both the bridge-to-bridge frequency and a separately assigned VTS frequency, without referencing sea-area labels.)*

## Mandatory GMDSS DSC Watchkeeping Bands

Under GMDSS, dedicated DSC receivers silently scan digital distress channels 24/7 so a single button press reaches ships and rescue coordination centers immediately. The mandatory DSC watchkeeping set pairs short-range VHF, medium-range MF, and long-range HF propagation:

- **VHF Channel 70** (`156.525 MHz`) for local line-of-sight alerts.
- **2 MHz MF DSC** (`2187.5 kHz`) for regional coastal/offshore alerts.
- **8 MHz HF DSC** (`8414.5 kHz`) as the always-monitored HF backbone frequency.
- **Plus at least one other HF DSC band** (selected from 4, 6, 12, or 16 MHz based on time of day, solar cycle, and vessel location) {{< q "1-3A6" >}}.

Keep those channel roles distinct: **Channel 16** is a *voice* distress channel rather than a DSC channel, and **8 MHz**—not 6 MHz—is the mandatory named HF DSC band alongside one additional HF band.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Compulsory radiotelephone station watch | Continuous **VHF Channel 16** watch (156.8 MHz) | {{< q "1-3A1" >}} |
| Non-GMDSS compulsory cargo ship outside harbor | Continuous watch on **both 2182 kHz and Ch 16** | {{< q "1-3A2" >}} |
| Open-sea compulsory non-GMDSS VHF channel | **Channel 16** (Ch 70 is DSC-only; Ch 6/8 are working/intership) | {{< q "1-3A3" >}} |
| 2182 kHz 3-minute silent periods | **:00 and :30** past each hour | {{< q "1-3A4" >}} |
| Ch 16 watch + VTS Area A1 exception | Compulsory in A2/A3/A4; VTS + Bridge-to-Bridge in A1 monitors **Ch 13 + VTS** | {{< q "1-3A5" >}} |
| Mandatory DSC watchkeeping bands | **VHF Ch 70, 2 MHz MF, 8 MHz HF, + 1 other HF** | {{< q "1-3A6" >}} |

{{< pool-quiz >}}
