---
title: "EPIRBs"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 21
weight: 21
status: "fact-checked"
summary: "Float-free 406 MHz EPIRB operation, COSPAS-SARSAT satellite search-and-rescue network, battery replacement dates, and canceling false alerts immediately."
questions:
  - "1-21D1"
  - "1-21D2"
  - "1-21D3"
  - "1-21D4"
  - "1-21D5"
  - "1-21D6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement D, Key Topic 21 — 1-21D1 through 1-21D6)"
  - "47 CFR § 80.1061 & § 80.1077 — 406 MHz EPIRB standards and frequencies (eCFR)"
  - "47 CFR § 80.335 — Procedures for canceling false distress alerts (eCFR)"
  - "USCG NAVCEN — EPIRB Information & Canceling a False Alert"
---

As part of the automated alerting architecture of [GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}}), satellite emergency beacons provide distress notification even when crew members cannot reach the bridge radio.

## What an EPIRB Does

If a vessel goes down too fast for anyone to place a voice `MAYDAY`, the **Emergency Position-Indicating Radio Beacon (EPIRB)** acts as the ship's last automatic witness. An EPIRB is a **battery-operated emergency radio beacon designed to float free of a sinking ship** (Category I hydrostatic release), turn on automatically in the water, and transmit a distress signal {{< q "1-21D1" >}} {{< q "1-21D3" >}}.

## The COSPAS-SARSAT System and 406 MHz Advantages

**COSPAS-SARSAT** is the **international satellite-based search and rescue system** that listens continuously around the globe for emergency beacon transmissions {{< q "1-21D5" >}}.

Compared with older analog `121.5 MHz` satellite monitoring—which COSPAS-SARSAT terminated in **February 2009** because of high false-alarm rates and coarse location accuracy—a **406 MHz satellite EPIRB** adds three decisive advantages {{< q "1-21D6" >}}:

1. Full compatibility with **COSPAS-SARSAT satellites** and GMDSS regulations.
2. **Fast, accurate alerting** and locating (via Doppler shift, tightened to tens of meters on GPS-equipped models) so the Coast Guard and rescue authorities can dispatch help quickly.
3. A **digitally encoded message** containing the ship's unique identity (hex ID / MMSI) and nationality, letting rescuers look up registration details and emergency contacts immediately.

Modern 406 MHz EPIRBs also include a low-power `121.5 MHz` homing transmitter so aircraft and rescue vessels can close the final miles. For RF specifications and carriage rules alongside companion survival gear, see [Element 3: Survival Craft Equipment]({{< relref "/element-3/kt-87-survival-craft-equipment-vhf-sarts-epirbs.md" >}}).

{{< diagram src="diagrams/e1-kt21/cospas-sarsat-epirb.svg" caption="Figure 1. End-to-end 406 MHz EPIRB alerting chain via COSPAS-SARSAT satellites, ground stations (LUT/MCC), and Rescue Coordination Centers (RCC)." >}}

## Battery Replacement and False Alerts

EPIRB batteries lose capacity over time and must stay within their certified service window. Batteries must be replaced **after emergency use *or* within the month and year replacement date printed on the EPIRB** {{< q "1-21D2" >}}. Monthly self-test inspections are recorded in the station log as covered in [Log Entries]({{< relref "/element-1/kt-05-log-entries.md" >}}).

If you accidentally set off a beacon, **do not simply switch it off and assume nobody noticed**—satellites may already have logged the burst and launched a search. To cancel a false EPIRB distress alert, **notify the Coast Guard or Rescue Coordination Center (RCC) at once** by any available means (VHF, MF/HF, satellite, or telephone) {{< q "1-21D4" >}}.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| What an EPIRB is | **Battery-operated float-free beacon** from a sinking ship | {{< q "1-21D1" >}} |
| When EPIRB batteries are changed | **After emergency use *or* within printed month/year date** | {{< q "1-21D2" >}} |
| Auto float-free sinking-ship distress device | **EPIRB** | {{< q "1-21D3" >}} |
| How to cancel a false EPIRB alert | **Notify Coast Guard or RCC at once** | {{< q "1-21D4" >}} |
| What COSPAS-SARSAT is | **International satellite-based search and rescue system** | {{< q "1-21D5" >}} |
| Advantages of 406 MHz EPIRB | COSPAS-SARSAT/GMDSS + fast/accurate + digital ID/flag | {{< q "1-21D6" >}} |

{{< pool-quiz >}}
