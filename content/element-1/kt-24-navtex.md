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

The primary frequency reserved **exclusively for international English-language NAVTEX broadcasts** is **`518 kHz`** (**47 CFR § 80.1077**) {{< q "1-24D3" >}}. *(Note: `490 kHz` is authorized for national-language MF NAVTEX under § 80.1135(d), `4209.5 kHz` is for HF NAVTEX in tropical/non-518 areas, and `2187.5 kHz` is MF DSC distress alerting—never NAVTEX.)*

Every NAVTEX message begins with a four-character header that identifies the **transmitting station**, the **message category**, and a **unique serial number**. Broadcasts are organized **in categories of messages indicated by a single letter or identifier** {{< q "1-24D1" >}}—for example:

- **`A`** — Navigational warnings *(mandatory; cannot be rejected)*
- **`B`** — Meteorological warnings *(mandatory; cannot be rejected)*
- **`D`** — Search and rescue information *(mandatory; cannot be rejected)*
- **`L`** — Additional navigational warnings *(mandatory; cannot be rejected)*
- **`E`** — Meteorological forecasts, **`F`** — Pilot service messages *(optional)*

Because a single ship does not need routine pilotage bulletins from stations 300 miles off its route, operators prevent clutter by **programming the NAVTEX receiver to reject unwanted broadcasts** (by transmitter ID letter and/or optional message category) {{< q "1-24D4" >}}. Mandatory life-safety categories (`A`, `B`, `D`, and `L`) cannot be blocked so critical warnings always print.

## Coverage Range and Why Night Travels Farther

NAVTEX runs on medium frequency (`518 kHz`) using low-angle ground-wave propagation over seawater, giving most coastal stations a **typical transmitting range of `200–400 nautical miles` (360–720 km)** {{< q "1-24D6" >}}.

During daylight, the ionosphere's **D-layer** absorbs MF sky waves, confining `518 kHz` neatly to its daytime ground-wave footprint. Once the sun sets, the D-layer dissipates, allowing MF sky waves to bounce off higher ionospheric layers far past the normal horizon. That is why NAVTEX broadcasts typically achieve **maximum transmitting range in the middle of the night** {{< q "1-24D5" >}}. *(Nighttime sky-wave boost is also why coastal stations schedule broadcasts in tight time-division slots—so distant stations do not jam one another after dark. For emission modes, decoding, and receiver specifics alongside marine weather facsimile, see [Element 3: Weather Fax & NAVTEX]({{< relref "/element-3/kt-88-fax-navtex.md" >}}).)*

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| How NAVTEX broadcasts are structured | Categories marked by a **single letter / identifier** | {{< q "1-24D1" >}} |
| Ways to obtain MSI | **NAVTEX, SafetyNET, and HF NBDP** | {{< q "1-24D2" >}} |
| Primary international NAVTEX frequency | **`518 kHz`** (`4209.5 kHz` = HF tropical; `2187.5 kHz` = MF DSC) | {{< q "1-24D3" >}} |
| How unwanted NAVTEX broadcasts are skipped | **Program receiver to reject** unwanted stations/categories | {{< q "1-24D4" >}} |
| Time of maximum NAVTEX range | **Middle of the night** (D-layer absorption vanishes) | {{< q "1-24D5" >}} |
| Typical NAVTEX station range | **`200–400 nautical miles` (360–720 km)** | {{< q "1-24D6" >}} |

{{< pool-quiz >}}
