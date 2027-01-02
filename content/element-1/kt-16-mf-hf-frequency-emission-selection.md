---
title: "MF-HF Frequency & Emission Selection"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 16
weight: 16
status: "fact-checked"
summary: "Calling other ships on 2182 kHz or Ch 16, J3E SSB emission on 2182 kHz, simplex vs. paired (duplex) frequencies, and decoding ITU HF channel numbers."
questions:
  - "1-16C1"
  - "1-16C2"
  - "1-16C3"
  - "1-16C4"
  - "1-16C5"
  - "1-16C6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement C, Key Topic 16 — 1-16C1 through 1-16C6)"
  - "47 CFR § 80.369, § 80.371 — MF/HF distress, calling, and working frequencies (eCFR)"
---

Selecting the right MF or HF channel depends on whether you are placing a distress call, contacting a public coast station, or working another ship. Pair these channel rules with the emission and tuning controls in [MF-HF Equipment Controls]({{< relref "/element-1/kt-15-mf-hf-equipment-controls.md" >}}).

## The MF Voice Distress and Calling Frequency: `2182 kHz`

On the medium-frequency (MF) marine band, **`2182 kHz`** serves the same universal role that Channel 16 plays on VHF: it is the international **MF radiotelephony calling and distress frequency** {{< q "1-16C2" >}}. Keep it distinct from `2670 kHz`, historically the U.S. Coast Guard working frequency for marine safety and weather broadcasts.

> **Note:** Although certain small passenger vessels must still carry `2670 kHz` capability under **47 CFR § 80.905(a)(2)**, the Coast Guard discontinued its `2670 kHz` weather broadcasts and MF watch on August 1, 2013.

When operating radiotelephony on `2182 kHz`, the mandatory U.S. emission is **`J3E`**—single-sideband, suppressed-carrier telephony (upper sideband) {{< q "1-16C4" >}}. Single sideband packs more intelligible talk power into narrow bandwidth with far less wasted carrier energy than old double-sideband AM (`A3E`). Under **47 CFR § 80.369(a)(1)–(2)**, `H3E` (SSB full carrier) may be used with foreign stations, and `A3E` by portable survival craft or pre-1972 transmitters.

To hail another ship by voice, normally call on **`2182 kHz` or [VHF Channel 16]({{< relref "/element-1/kt-14-vhf-channel-selection.md" >}})**, unless you know the other vessel maintains a simultaneous watch on a specific intership working frequency {{< q "1-16C1" >}}.

## Simplex vs. Paired (Duplex) Frequencies

MF and HF marine channels split cleanly by who you are calling:

- **Paired (duplex) frequencies** assign one frequency for ship-to-shore transmit and a separate frequency for shore-to-ship receive. For general communications, paired frequencies are normally used with **public coast stations**, allowing telephone-patch connections without transmit/receive collisions {{< q "1-16C3" >}}.
- **Simplex frequencies** use the exact same frequency in both directions. For general communications, simplex frequencies are normally used **between ship stations**, and between **ship stations and private coast stations** {{< q "1-16C6" >}}.

## Decoding ITU HF Channel Numbers

Once you move up into the high-frequency bands to work those paired or simplex channels, radio displays show 3- or 4-digit ITU channel numbers instead of raw kilohertz. The **leading digits identify the MHz band** and the **last two digits identify the channel number** inside that band. For example:

- **`ITU Channel 1212`** = `12` (the **12 MHz** band) + `12` (the **12th channel** in that band) {{< q "1-16C5" >}}.

Other bands follow the same pattern (`401` = 4 MHz Ch 1, `824` = 8 MHz Ch 24, `1610` = 16 MHz Ch 10), letting you identify the operating band directly from the channel number.

{{< diagram src="diagrams/e1-kt16/itu-hf-channel-decoder.svg" caption="Figure 1. Decoding ITU Channel 1212 (12 MHz band, channel 12), alongside paired (duplex) public coast-station channels versus simplex ship-to-ship and private coast-station channels." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Normal frequency to call another ship (voice) | **`2182 kHz` or Ch 16** (unless known watch on another intership freq) | {{< q "1-16C1" >}} |
| MF radiotelephony calling & distress frequency | **`2182 kHz`** (2670 kHz is USCG working/weather) | {{< q "1-16C2" >}} |
| Paired (duplex) frequencies are normally used with | **Public coast stations** | {{< q "1-16C3" >}} |
| Emission on MF distress/calling voice frequency | **`J3E`** (SSB suppressed-carrier telephony) | {{< q "1-16C4" >}} |
| Meaning of HF `ITU Channel 1212` | **12th channel in the 12 MHz band** | {{< q "1-16C5" >}} |
| Simplex frequencies are normally used between | **Ships**, and **ships ↔ private coast stations** | {{< q "1-16C6" >}} |

{{< pool-quiz >}}
