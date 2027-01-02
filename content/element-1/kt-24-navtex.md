---
title: "NAVTEX"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 24
weight: 24
status: "fact-checked"
summary: "International 518 kHz NAVTEX broadcasts, MSI delivery systems, single-letter message category filtering, 200–400 nm range, and nighttime sky-wave extension."
questions:
  - "1-24D1"
  - "1-24D2"
  - "1-24D3"
  - "1-24D4"
  - "1-24D5"
  - "1-24D6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement D, Key Topic 24 — 1-24D1 through 1-24D6)"
  - "47 CFR § 80.1077 — International NAVTEX frequency (518 kHz) (eCFR)"
  - "IMO International SafetyNET Manual (via USCG NAVCEN) — NAVTEX, SafetyNET, and MSI broadcasts"
---

Unlike two-way distress alerting via [DSC]({{< relref "/element-1/kt-01-equipment-requirements.md" >}}), Maritime Safety Information under [GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}}) relies on automated receive-only broadcasts delivered directly to the bridge.

## What NAVTEX and MSI Are

Under GMDSS, ships do not wait for a radio officer to copy Morse code weather bulletins. Automated **Maritime Safety Information (MSI)** delivers navigational warnings, storm forecasts, ice reports, and search-and-rescue notices directly to the bridge. Mariners can obtain MSI through **all three** major GMDSS channels {{< q "1-24D2" >}}:

- **NAVTEX** (coastal medium-frequency direct-printing broadcasts),
- **SafetyNET** (Inmarsat Enhanced Group Call satellite broadcasts for open oceans and areas without NAVTEX), and
- **HF NBDP** (high-frequency narrow-band direct-printing broadcasts for polar/remote waters).

## Frequency, Format, and Filtering Unwanted Messages

The primary frequency reserved exclusively for **international English-language NAVTEX** broadcasts is **`518 kHz`** (**47 CFR § 80.1077**) {{< q "1-24D3" >}}. Other frequencies serve distinct roles: `490 kHz` carries national-language MF NAVTEX under **§ 80.1135(d)**, `4209.5 kHz` provides HF NAVTEX in tropical or non-518 areas, and `2187.5 kHz` is reserved for MF DSC distress alerting.

Every NAVTEX message begins with a four-character header identifying the transmitting station, the message category, and a unique serial number. Broadcasts are organized in categories indicated by a **single letter or identifier** {{< q "1-24D1" >}}:

| Letter | Message Category | Receiver Filtering |
| --- | --- | --- |
| **`A`** | Navigational warnings | Mandatory (cannot be rejected) |
| **`B`** | Meteorological warnings | Mandatory (cannot be rejected) |
| **`C`** | Ice reports | Optional (can be filtered out) |
| **`D`** | Search and rescue information | Mandatory (cannot be rejected) |
| **`L`** | Additional navigational warnings | Mandatory (cannot be rejected) |
| **`E`** | Meteorological forecasts | Optional (can be filtered out) |
| **`F`** | Pilot service messages | Optional (can be filtered out) |

Because a ship does not need routine pilotage bulletins from stations 300 miles off its route, operators prevent clutter by **programming the receiver to reject** unwanted broadcasts by transmitter ID letter or optional category {{< q "1-24D4" >}}. Mandatory life-safety categories (`A`, `B`, `D`, and `L`) cannot be blocked so critical warnings always print.

## Coverage Range and Why Night Travels Farther

NAVTEX runs on medium frequency (`518 kHz`) using low-angle ground-wave propagation over seawater, giving most coastal stations a typical transmitting range of **`200–400 nautical miles`** (360–720 km) {{< q "1-24D6" >}}.

During daylight, the ionosphere's **D-layer** absorbs MF sky waves, confining `518 kHz` neatly to its daytime ground-wave footprint. Once the sun sets, the D-layer dissipates, allowing MF sky waves to bounce off higher ionospheric layers far past the normal horizon. That is why NAVTEX broadcasts typically achieve maximum transmitting range in the **middle of the night** {{< q "1-24D5" >}}. To prevent distant stations from jamming one another after dark, coastal transmitters broadcast in tightly scheduled time-division slots.

{{< diagram src="diagrams/e1-kt24/navtex-propagation-and-header.svg" caption="Figure 1. Daytime 518 kHz ground-wave footprint (200–400 NM) versus nighttime sky-wave skip after D-layer dissipation, paired with the four-character ZCZC B1B2B3B4 NAVTEX header structure." >}}

> **Go deeper:** For emission modes, decoding, and receiver specifics alongside marine weather facsimile, see [Element 3: Weather Fax & NAVTEX]({{< relref "/element-3/kt-88-fax-navtex.md" >}}).

## Onward to Element 3

That completes all 24 Key Topics of **Element 1 (MROP)**—from FCC Part 13 and Part 80 rules and distress priority procedures through front-panel radio operation, antennas, reserve power, and GMDSS survival gear. When you are ready to build the technician-level theory behind those radios and earn the **General Radiotelephone Operator License (GROL)**, continue on to [Element 3]({{< relref "/element-3/_index.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| How NAVTEX broadcasts are structured | Categories marked by a **single letter / identifier** | {{< q "1-24D1" >}} |
| Ways to obtain MSI | **NAVTEX, SafetyNET, and HF NBDP** | {{< q "1-24D2" >}} |
| Primary international NAVTEX frequency | **`518 kHz`** | {{< q "1-24D3" >}} |
| How unwanted NAVTEX broadcasts are skipped | **Program receiver to reject** unwanted stations/categories | {{< q "1-24D4" >}} |
| Time of maximum NAVTEX range | **Middle of the night** (D-layer absorption vanishes) | {{< q "1-24D5" >}} |
| Typical NAVTEX station range | **`200–400 nautical miles`** (360–720 km) | {{< q "1-24D6" >}} |

{{< pool-quiz >}}
