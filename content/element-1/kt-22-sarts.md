---
title: "SARTs"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 22
weight: 22
status: "fact-checked"
summary: "9 GHz X-band SART operation, the 12-dot radar PPI signature, standby-until-interrogated behavior, audible alert tone, and maximizing range by elevation."
questions:
  - "1-22D1"
  - "1-22D2"
  - "1-22D3"
  - "1-22D4"
  - "1-22D5"
  - "1-22D6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement D, Key Topic 22 — 1-22D1 through 1-22D6)"
  - "47 CFR § 80.1077 & § 80.1095 — 9 GHz radar transponders (9200–9500 MHz) (eCFR)"
---

While an EPIRB calls satellites to summon rescue from hundreds of miles away, a **Search and Rescue Radar Transponder (SART)** helps nearby rescue vessels and aircraft pinpoint a small lifeboat in fog, darkness, or heavy seas.

## How a SART Works With Ship Radar

A SART operates in the **`9 GHz` frequency band** (`9200–9500 MHz`), specifically designed to be received by a searching vessel's **`X-band` navigational radar** {{< q "1-22D1" >}} {{< q "1-22D4" >}}. S-band marine radar runs near `3 GHz` and does not trigger a classic radar SART. For the band and wavelength relationships behind X-band and S-band systems, see [Element 8: Frequency and Wavelength]({{< relref "/element-8/kt-03-frequency-and-wavelength.md" >}}).

To conserve battery life for days inside a liferaft, a SART does not transmit continuously. Even after you switch it **"on"**, it sits quietly in standby and begins transmitting only when **interrogated by a `9 GHz` radar signal** {{< q "1-22D5" >}}. Whenever a radar sweep hits it, the SART fires back a swept-frequency reply—and sounds an **audible tone alarm** to inform survivors that **assistance may be nearby** {{< q "1-22D3" >}}.

## What a SART Looks Like on the Radar Display

On the searching vessel's X-band PPI radar screen, the SART reply appears as a radial series of **`12` equally spaced dots** extending outward along the bearing of the survival craft {{< q "1-22D2" >}}. The innermost dot marks the SART's actual range and bearing. Inside roughly one nautical mile, those dots widen into concentric arcs and then full circles so the bridge knows it is close aboard the liferaft.

{{< diagram src="diagrams/e1-kt22/sart-radar-display.svg" caption="Figure 1. Left: A SART waits in standby until hit by a 9 GHz X-band radar sweep, then sends its swept reply and sounds its audible tone. Right: On the searching ship's PPI display, the SART paints 12 equally spaced radial dots." >}}

## Maximizing SART Range

At `9 GHz`, microwave signals travel practically line-of-sight. Dropping a SART into seawater kills the signal completely, and laying it horizontally mismatches polarization. To maximize effective range, hold or mount the SART vertically and **as high as possible** above the water—for example, strapped to a liferaft canopy pole or raised on an oar {{< q "1-22D6" >}}. *(Modern SOLAS vessels may also carry **AIS-SARTs**, which transmit GPS-based AIS locating bursts on VHF rather than replying to 9 GHz radar.)* Additional technical and carriage details alongside EPIRBs and survival-craft VHF appear in [Element 3: Survival Craft Equipment]({{< relref "/element-3/kt-87-survival-craft-equipment-vhf-sarts-epirbs.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| SART operating frequency band | **`9 GHz`** (9.2–9.5 GHz) | {{< q "1-22D1" >}} |
| Appearance on a searching radar PPI | **12 equally spaced dots** | {{< q "1-22D2" >}} |
| Purpose of the audible tone alarm | Tells survivors **assistance may be nearby** | {{< q "1-22D3" >}} |
| Radar type compatible with a SART | **`9 GHz` transponder → `X-band` radar** (not S-band) | {{< q "1-22D4" >}} |
| When a SART starts transmitting | Switched `"on"` → transmits when **interrogated by 9 GHz radar** | {{< q "1-22D5" >}} |
| How to maximize SART effective range | Hold or mount **as high as possible** | {{< q "1-22D6" >}} |

{{< pool-quiz >}}
