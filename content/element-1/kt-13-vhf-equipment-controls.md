---
title: "VHF Equipment Controls"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 13
weight: 13
status: "fact-checked"
summary: "INT vs. USA channel maps, 1-watt low-power capability, Dual Watch and Scan functions, proper squelch setting, and simplex distress/VTS operation."
questions:
  - "1-13C1"
  - "1-13C2"
  - "1-13C3"
  - "1-13C4"
  - "1-13C5"
  - "1-13C6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement C, Key Topic 13 — 1-13C1 through 1-13C6)"
  - "47 CFR § 80.215, § 80.373 — Marine VHF power reduction and channel usage (eCFR)"
  - "USCG NAVCEN — U.S. VHF Channel Frequencies"
---

Marine VHF transceivers share a standardized front-panel control layout designed to keep harbor, calling, and distress traffic orderly. Pairing these switch settings with the [VHF channel assignments]({{< relref "/element-1/kt-14-vhf-channel-selection.md" >}}) prevents accidental interference on shared maritime frequencies.

## The INT–USA Channel-Plan Switch

Not every maritime VHF channel number works the same way inside U.S. waters as it does overseas. Internationally, many numbered VHF channels are **duplex** (transmitting on one frequency and receiving on a different paired frequency for public coast telephone stations). Because the United States needs extra single-frequency channels for Vessel Traffic Services, harbor operations, and ship-to-ship coordination, the **INT–USA control** switches **certain International duplex channel assignments to simplex in the U.S.** for VTS and other purposes {{< q "1-13C1" >}}. Leaving the switch on `INT` while entering a U.S. harbor can cause you to transmit on the wrong frequency and miss replies on a "duplex" channel that the VTS center actually works in simplex (`A` suffix, e.g., Ch 05A or Ch 22A). *(For the underlying 25 kHz channel spacing and FM deviation standards, see [Element 3 VHF]({{< relref "/element-3/kt-85-vhf.md" >}}).)*

## Low-Power Reduction (1 Watt)

As noted in [Equipment Requirements]({{< relref "/element-1/kt-01-equipment-requirements.md" >}}), marine VHF transmitters top out at 25 watts carrier power, yet close-range harbor calls need far less signal. Under FCC Part 80 rules, VHF ship station transmitters **must be capable of reducing carrier power to 1 watt** {{< q "1-13C2" >}}. Using 1 watt for nearby vessels, marinas, and bridge-to-bridge calls reduces interference across the entire port and preserves battery power on emergency runs.

## Setting the Squelch Control

An FM receiver without squelch hisses loudly between transmissions. Turning the **squelch** knob *too far* clockwise silences the hiss—but also mutes weak, distant distress calls from vessels near the horizon. The correct manual setting is the **minimum level necessary to barely suppress background noise** {{< q "1-13C4" >}}. At that threshold, the speaker stays quiet during idle periods while opening cleanly for even faint signals.

## Dual Watch (`DW`) and Scan

Many marine VHF sets include two convenience monitoring modes:

- **Dual Watch (`DW`):** Lets you **listen on any selected working channel while periodically sampling Channel 16** so you do not miss distress or calling traffic {{< q "1-13C3" >}}. *(Remember: it does not monitor Ch 70 DSC simultaneously inside the voice audio path—a separate dedicated DSC receiver handles Ch 70 continuously.)*
- **Scan:** **Sequentially scans all or selected VHF channels**, stopping whenever squelch breaks on an active transmission {{< q "1-13C5" >}}.

## Why Distress, Urgency, Safety, and VTS Use Simplex

In **duplex** mode, two stations transmit and receive on *different* frequencies: nearby ships listening on the shore station's frequency can hear only one half of the conversation. By contrast, in **simplex** mode, every station transmits and receives on the *exact same frequency*. That is why all VHF **Distress, Urgency, Safety, and VTS traffic calls** must operate in **simplex** mode: **so vessels not directly participating can hear both sides of the radio exchange** {{< q "1-13C6" >}}. Full situational awareness prevents another ship from accidentally keying over a vessel in distress—and tells nearby mariners immediately if help is already on the way.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Purpose of `INT–USA` switch | Converts certain **International Duplex → U.S. Simplex** (for VTS, etc.) | {{< q "1-13C1" >}} |
| Required VHF low-power reduction | Must reduce carrier power to **1 watt** | {{< q "1-13C2" >}} |
| `Dual Watch` (`DW`) function | Listen on **selected channel** while periodically checking **Ch 16** | {{< q "1-13C3" >}} |
| Proper manual squelch setting | **Minimum level** to barely suppress background noise | {{< q "1-13C4" >}} |
| `Scan` function | **Sequentially scan** all or selected channels | {{< q "1-13C5" >}} |
| Why Distress/Urgency/Safety/VTS use simplex | So non-participating vessels can **hear both sides** of the exchange | {{< q "1-13C6" >}} |

{{< pool-quiz >}}
