---
title: "INMARSAT Communications Systems-2"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 97
weight: 97
status: "draft"
summary: "INMARSAT maritime terminal family compared: INMARSAT-C, Mini-M, INMARSAT-M, and high-speed B/M4/Fleet data rates."
questions:
  - "3-97P1"
  - "3-97P2"
  - "3-97P3"
  - "3-97P4"
  - "3-97P5"
  - "3-97P6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "USCG NAVCEN GMDSS Systems Documentation (public domain)"
  - "Original engineering synthesis (public-domain INMARSAT-B, -C, -M, Mini-M, and Fleet terminal specs)"
---

Within the geostationary ocean footprints covered in [INMARSAT Communications Systems-1]({{< relref "/element-3/kt-96-inmarsat-communications-systems-1.md" >}}), maritime users choose among several INMARSAT terminal classes based on vessel size, antenna stabilization requirements, and throughput needs. Those shipboard terminals range from compact omnidirectional [GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}}) distress-messaging units (**INMARSAT-C**) and small-craft spot-beam terminals (**Mini-M** and **INMARSAT-M**) up to stabilized commercial broadband systems (**INMARSAT-B**, **M4**, and **Fleet**).

## INMARSAT Maritime Terminal Family Comparison

| Terminal Class | Antenna Size and Type | Core Services and Exam Data Rates | Primary Maritime Role |
| :--- | :--- | :--- | :--- |
| **INMARSAT-C** | Small and omnidirectional | Store-and-forward routine and distress data/telex messaging (no voice) | Mandatory GMDSS Sea Area A3 alerting, SafetyNET MSI, email/telex |
| **INMARSAT-B** | Larger and directional stabilized parabolic dish | Voice at 16 kbps, fax at 14.4 kbps, high-speed data at 64/54 kbps | Commercial merchant vessels needing voice, GMDSS, and high-speed data |
| **INMARSAT-M** | Compact stabilized dish | Voice at 6.2 kbps, data at 2.4 kbps, fax at 2.4 kbps, and e-mail | Smaller commercial vessels and yachts needing lower-cost digital voice/fax |
| **INMARSAT Mini-M** | Ultra-compact / portable | Small-craft communications via concentrated spot beams | Pleasure craft, fishing vessels, and portable maritime users |
| **INMARSAT M4 and Fleet** | Stabilized directional dishes | High-speed data at 64/54 kbps (grouped with INMARSAT-B) | Commercial maritime ISDN/MPDS broadband data |

## Key Terminal Specifications and Contrasts

- **INMARSAT-C Store-and-Forward Architecture:** Unlike a real-time telephone or live telex link, an INMARSAT-C terminal packages typed messages into digital packets, uploads them to a Land Earth Station (LES), and forwards them to the recipient while supporting one-button GMDSS distress alerting. It is a **store-and-forward system that provides routine and distress communications** {{< q "3-97P1" >}}, with no real-time voice service.
- **INMARSAT-C vs. INMARSAT-B Antennas:** Higher data rates require higher antenna gain and narrower beamwidths. When the two terminals are compared, **INMARSAT-C antennas are small and omnidirectional, whereas INMARSAT-B antennas are larger and directional** {{< q "3-97P5" >}} (using motor-stabilized parabolic dishes to stay aimed at the satellite as the vessel pitches and rolls).
- **INMARSAT-B Rates and High-Speed Data Systems:** **INMARSAT-B** provides **voice at 16 kbps, fax at 14.4 kbps, and high-speed data at 64/54 kbps** {{< q "3-97P3" >}}. Across the terminal lineup, the systems offering **high-speed data at 64/54 kbps are B, M4, and Fleet** {{< q "3-97P4" >}}.
- **INMARSAT-M vs. INMARSAT Mini-M:** **INMARSAT-M** reduces bandwidth relative to INMARSAT-B for smaller installations, delivering **voice at 6.2 kbps, data at 2.4 kbps, fax at 2.4 kbps, and e-mail** {{< q "3-97P6" >}}. **INMARSAT Mini-M** shrinks terminal size even further by operating over concentrated **spot beams**—whose higher effective isotropic radiated power permits smaller dishes—to provide **small-craft communications** {{< q "3-97P2" >}}.

{{< diagram src="diagrams/e3-kt97/inmarsat-terminal-comparison.svg" caption="INMARSAT maritime terminal comparison: INMARSAT-C, Mini-M, INMARSAT-M, and high-speed INMARSAT-B / M4 / Fleet (3-97P1–3-97P6)." >}}

## Quick Exam Checkpoints

- **INMARSAT-C Role and Antenna:** Store-and-forward **routine and distress communications** (no live voice or real-time telex) {{< q "3-97P1" >}} using a **small, omnidirectional** antenna rather than INMARSAT-B's larger directional dish {{< q "3-97P5" >}}.
- **INMARSAT-B vs. INMARSAT-M Rates:** INMARSAT-B delivers **16 kbps** voice, **14.4 kbps** fax, and **64/54 kbps** high-speed data {{< q "3-97P3" >}}; INMARSAT-M delivers **6.2 kbps** voice, **2.4 kbps** data, **2.4 kbps** fax, and e-mail {{< q "3-97P6" >}}.
- **High-Speed Data and Spot Beams:** **B, M4, and Fleet** provide **64/54 kbps** high-speed data {{< q "3-97P4" >}}, while **Mini-M** uses **spot beams** for small-craft communications {{< q "3-97P2" >}}.

{{< pool-quiz >}}
