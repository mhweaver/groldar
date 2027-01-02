---
title: "INMARSAT Communications Systems-2"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 97
weight: 97
status: "fact-checked"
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

| Terminal Class | Antenna Size and Type | Core Services & Data Rates | Primary Maritime Role |
| :--- | :--- | :--- | :--- |
| **INMARSAT-C** | Small and omnidirectional | Store-and-forward routine and distress data/telex (no voice) | Mandatory GMDSS Sea Area A3 alerting, SafetyNET MSI, email/telex |
| **INMARSAT-B** | Larger directional stabilized dish | Voice 16 kbps, fax 14.4 kbps, high-speed data 64/54 kbps | Commercial merchant vessels needing voice, GMDSS, and high-speed data |
| **INMARSAT-M** | Compact stabilized dish | Voice 6.2 kbps, data 2.4 kbps, fax 2.4 kbps, and e-mail | Smaller commercial vessels and yachts needing lower-cost digital voice/fax |
| **INMARSAT Mini-M** | Ultra-compact / portable | Small-craft communications via concentrated **spot beams** | Pleasure craft, fishing vessels, and portable maritime users |
| **INMARSAT M4 and Fleet** | Stabilized directional dishes | High-speed data 64/54 kbps (grouped with INMARSAT-B) | Commercial maritime ISDN/MPDS broadband data |

## How Antenna Size, Spot Beams, and Throughput Trade Off

Two physics trade-offs separate those five terminal families. First, **store-and-forward** packet messaging (**INMARSAT-C**) needs no real-time voice channel, allowing a **small omnidirectional** dome to handle routine and distress traffic {{< q "3-97P1" >}} {{< q "3-97P5" >}} while **INMARSAT-B** steps up to a larger, motor-stabilized **directional dish** to stay locked on the satellite through pitch and roll. Second, shrinking dish size further for live voice and data requires higher satellite power density: **Mini-M** relies on concentrated **spot beams** to keep **small-craft communications** practical on compact portable units {{< q "3-97P2" >}}.

Across data rates, **INMARSAT-M** trims bandwidth for smaller hulls—delivering **6.2 kbps** voice, **2.4 kbps** data/fax, and e-mail {{< q "3-97P6" >}}—whereas **INMARSAT-B** carries **16 kbps** voice, **14.4 kbps** fax, and **64/54 kbps** data {{< q "3-97P3" >}}. Alongside INMARSAT-B, **M4 and Fleet** round out the **64/54 kbps** high-speed data lineup {{< q "3-97P4" >}}.

{{< diagram src="diagrams/e3-kt97/inmarsat-terminal-comparison.svg" caption="INMARSAT maritime terminal comparison: INMARSAT-C, Mini-M, INMARSAT-M, and high-speed INMARSAT-B / M4 / Fleet (3-97P1–3-97P6)." >}}

*(Note — Fleet Migration History: While **Inmarsat-C** remains active for GMDSS safety services on I-4 satellites, legacy voice/data services retired between 2016 and 2020 in favor of **FleetBroadband** and Fleet One: Inmarsat-B and maritime Mini-M closed Dec. 30, 2016; Inmarsat-M/M4 and Fleet 33/55/77 followed over the next several years, ending with Fleet 77 on Dec. 1, 2020. Historically, Inmarsat-M used a 4.8 kbps voice codec [6.4 kbps with FEC], and Inmarsat-B carried 9.6 kbps fax with 56/64 kbps data.)*

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| INMARSAT-C role | **Store-and-forward** routine & distress (no live voice) | {{< q "3-97P1" >}} |
| INMARSAT Mini-M | Uses **spot beams** for small-craft comms | {{< q "3-97P2" >}} |
| INMARSAT-B rates | **16 kbps** voice, **14.4 kbps** fax, **64/54 kbps** data | {{< q "3-97P3" >}} |
| 64/54 kbps high-speed trio | **B, M4, and Fleet** | {{< q "3-97P4" >}} |
| C vs. B antennas | **C** = small/omni; **B** = larger/directional | {{< q "3-97P5" >}} |
| INMARSAT-M rates | **6.2 kbps** voice, **2.4 kbps** data/fax, e-mail | {{< q "3-97P6" >}} |

{{< pool-quiz >}}

