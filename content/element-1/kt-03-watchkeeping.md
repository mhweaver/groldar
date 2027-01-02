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

A distress call only saves lives if someone hears it. Maritime watchkeeping rules ensure that compulsory ship stations continuously guard shared voice and digital alerting frequencies—and quiet routine chatter at predictable intervals so faint calls for help can break through.

## Compulsory Voice Watches

Before automated Digital Selective Calling (DSC) became universal, ships relied on human ears guarding international calling-and-distress channels. Compulsory radiotelephone stations therefore keep a continuous watch on **VHF Channel 16** (`156.8 MHz`) while at sea {{< q "1-3A1" >}}, where it remains the primary voice [distress]({{< relref "/element-1/kt-10-distress-communications.md" >}}) and calling frequency for compulsory non-GMDSS vessels—distinct from intership channels like 6 and 8, and from DSC-only Channel 70 {{< q "1-3A3" >}}.

Beyond a harbor, port, or Vessel Traffic Service area, short-range VHF alone cannot cover open water. Non-GMDSS compulsory cargo ships underway outside those areas must therefore guard **both 2182 kHz and VHF Channel 16** continuously {{< q "1-3A2" >}}.

> **Note:** Under current **47 CFR § 80.305**, the 2182 kHz voice watch applies to vessels not fitted with MF-DSC while beyond VHF range of the nearest VHF coast station.

## Twice-Hourly Silent Periods on 2182 kHz

A distant lifeboat or sinking vessel running on a weak battery transmits a faint voice signal that is easily buried beneath routine chatter. To give those weak calls an unobstructed listening window, stations keeping watch on **2182 kHz** observe a **3-minute silent period** twice every hour, starting at **:00 and :30 minutes** past the hour (`:00–:03` and `:30–:33` UTC) {{< q "1-3A4" >}}. During those windows, routine traffic and transmitter tests on 2182 kHz are prohibited; only distress, urgency, and safety transmissions may break the silence.

> **Currency Note:** Mandatory international `2182 kHz` silence periods were eliminated from SOLAS/ITU regulations during the GMDSS transition, and the U.S. Coast Guard terminated its `2182 kHz` voice watch in 2013. The rule remains tested in the legacy FCC Element 1 pool.

{{< diagram src="diagrams/e1-kt03/silent-periods-watch.svg" caption="Figure 1. Left: Twice-hourly 3-minute silent periods on 2182 kHz (:00–:03 and :30–:33) protect weak distress calls. Right: Continuous non-GMDSS voice watch frequencies versus mandatory GMDSS DSC automated watch bands." >}}

## Channel 16 and the VTS Area A1 Exception

In congested ports served by a **Vessel Traffic Service (VTS)**, pilots and bridge teams must concentrate on navigational advisories and collision-avoidance calls. Accordingly, FCC watch rules keep a Channel 16 watch compulsory at sea unless the vessel operates inside a VTS system. Specifically, when a ship is in Sea Area A1, subject to the Bridge-to-Bridge Act, and participating in a VTS system, it is relieved of maintaining a separate Channel 16 watch as long as it continuously monitors both **Channel 13** ([bridge-to-bridge]({{< relref "/element-1/kt-07-bridge-to-bridge-operations.md" >}}) navigational safety) and the **designated VTS channel**. Outside Sea Area A1—across Sea Areas A2, A3, and A4—the Channel 16 watch remains compulsory {{< q "1-3A5" >}}.

> **Note:** Current **47 CFR § 80.148(b)** states the VTS exception in terms of vessels subject to the Bridge-to-Bridge Act participating in a VTS system while guarding both the bridge-to-bridge frequency and a separately assigned VTS frequency, without referencing sea-area labels.

## Mandatory GMDSS DSC Watchkeeping Bands

Under GMDSS, dedicated DSC receivers silently scan digital distress frequencies around the clock so a single button press reaches both nearby ships and shore rescue centers. The mandatory watchkeeping set spans short, medium, and long range:

- **VHF Channel 70** (`156.525 MHz`) for local line-of-sight alerts.
- **2 MHz MF DSC** (`2187.5 kHz`) for regional coastal and offshore alerts.
- **8 MHz HF DSC** (`8414.5 kHz`) as the always-monitored HF backbone frequency.
- **At least one other HF DSC band** (chosen from 4, 6, 12, or 16 MHz according to time of day, solar conditions, and vessel position) {{< q "1-3A6" >}}.

Together, continuous voice watches on Channel 16 and 2182 kHz, protected silent periods, and automated multi-band DSC scanning ensure that whether a call is spoken or digital—and whether it comes from a harbor or the open ocean—a listening station is standing by.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Compulsory radiotelephone station watch | Continuous **VHF Channel 16** watch (156.8 MHz) | {{< q "1-3A1" >}} |
| Non-GMDSS compulsory cargo ship outside harbor | Continuous watch on **both 2182 kHz and Ch 16** | {{< q "1-3A2" >}} |
| Open-sea compulsory non-GMDSS VHF channel | **Channel 16** (voice distress/calling) | {{< q "1-3A3" >}} |
| 2182 kHz 3-minute silent periods | **:00 and :30** past each hour | {{< q "1-3A4" >}} |
| Ch 16 watch + VTS Area A1 exception | Compulsory in A2–A4; A1 VTS guards **Ch 13 + VTS** | {{< q "1-3A5" >}} |
| Mandatory DSC watchkeeping bands | **VHF Ch 70, 2 MHz MF, 8 MHz HF, + 1 other HF** | {{< q "1-3A6" >}} |

{{< pool-quiz >}}
