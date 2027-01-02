---
title: "Survival Craft VHF"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 23
weight: 23
status: "fact-checked"
summary: "GMDSS survival craft portable two-way VHF requirements: Channel 16 simplex, watertight fixed-antenna design, permitted on-scene links, and minimum power."
questions:
  - "1-23D1"
  - "1-23D2"
  - "1-23D3"
  - "1-23D4"
  - "1-23D5"
  - "1-23D6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement D, Key Topic 23 — 1-23D1 through 1-23D6)"
  - "47 CFR § 80.1095 — GMDSS survival craft equipment (eCFR)"
  - "47 CFR § 80.271 — Technical requirements for portable survival craft radiotelephone transceivers (eCFR)"
---

Once survivors board a lifeboat or liferaft, portable two-way VHF radiotelephones provide direct voice coordination with rescuers and nearby vessels as part of [GMDSS]({{< relref "/element-1/kt-12-gmdss.md" >}}) on-scene communications.

## Rugged Design for Open-Boat Emergencies

A handheld VHF radio built for a yacht cockpit will not survive a plunging lifeboat launch or hours of freezing spray. Under GMDSS survival-craft requirements (**47 CFR § 80.1095** and IMO performance standards), portable two-way VHF survival-craft transceivers (SCTs) must combine three core traits {{< q "1-23D5" >}}:

- **Operation on Channel 16** (`156.800 MHz`) **simplex voice**, plus at least one additional simplex voice channel.
- **Watertight** construction (specifically able to withstand immersion to a depth of **1 meter for 5 minutes**).
- A **fixed, non-removable (permanently affixed) antenna** so the vital radiator cannot snap off or get lost during abandonment.

## Channel Requirements and Exclusions

All GMDSS survival-craft radiotelephony equipment **must operate on VHF Channel 16** {{< q "1-23D4" >}}. *(By contrast, `457.525 MHz` belongs to older non-GMDSS onboard rules under § 80.271, and `121.5 MHz` is the aeronautical AM distress frequency.)*

Two channel-exclusion rules distinguish survival-craft transceivers from standard bridge VHF units:

- **Channel 70 is excluded:** Survival-craft VHF radios operate *simplex voice* on **Channel 16** and at least one other channel—*not* on **Channel 70**, which is reserved exclusively for digital DSC alerts {{< q "1-23D1" >}}.
- **Channel 13 is not required:** Bridge-to-bridge navigational **Channel 13** is *not* a required survival-craft channel {{< q "1-23D2" >}}.

*(Both specifications confirm the true baseline traits: watertight to 1 m for 5 min, fixed non-removable antenna, simplex voice only, Channel 16, and **0.25 W minimum ERP**.)*

## Who May Communicate With Survival-Craft Radios

In an abandon-ship scenario, every rescuer and raft needs direct voice coordination on scene. Portable survival-craft transceivers are authorized to communicate with **all three** partners {{< q "1-23D3" >}}:

- **Between survival craft** (lifeboat to liferaft),
- **Between survival craft and ship** (the distressed mother ship or another vessel), and
- **Between survival craft and a rescue unit** (Coast Guard cutters, small boats, or helicopters).

## Minimum Power: `1 Watt` vs. `0.25 Watt ERP`

Look carefully at the distinction between nominal transmitter output and effective radiated power across these requirements:

- When referring generally to the **minimum power of the survival-craft transceiver (SCT)**, the standard specification is **one watt (`1 W`)** {{< q "1-23D6" >}} (nominal transmitter output power, matching the 1 W low-power setting on marine handhelds).
- By contrast, the detailed GMDSS equipment rules specify **`0.25 watts` minimum *effective radiated power (ERP)*** to account for the compact, stubby survival-craft antenna.

*(Historical note: **47 CFR § 80.271** separately covers legacy portable survival-craft transceivers with at least `0.1 W` ERP.)* Keeping **ERP = 0.25 W** distinct from **nominal minimum SCT output power = 1 W** avoids confusion between the two specifications. For additional technical requirements covering survival-craft VHF, SARTs, and EPIRBs together, see [Element 3: Survival Craft Equipment]({{< relref "/element-3/kt-87-survival-craft-equipment-vhf-sarts-epirbs.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Channel 70 exclusion | Does *not* operate on **Ch 70** (DSC-only) | {{< q "1-23D1" >}} |
| Channel 13 exclusion | Does *not* require **Ch 13** (bridge-to-bridge) | {{< q "1-23D2" >}} |
| Stations SCTs may communicate with | Craft-to-craft, craft-to-ship, and craft-to-rescue | {{< q "1-23D3" >}} |
| Required GMDSS survival-craft voice channel | **Channel 16** | {{< q "1-23D4" >}} |
| Required physical & operating characteristics | **Ch 16**, watertight, and permanent antenna | {{< q "1-23D5" >}} |
| Minimum power of the SCT | **One watt (`1 W`)** nominal *(vs. `0.25 W` ERP specification)* | {{< q "1-23D6" >}} |

{{< pool-quiz >}}
