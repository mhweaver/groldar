---
title: "Survival Craft VHF"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 23
weight: 23
status: "draft"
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

## Rugged Design for Open-Boat Emergencies

A handheld VHF radio built for a yacht cockpit will not survive a plunging lifeboat launch or hours of freezing spray. Under GMDSS survival-craft requirements (**47 CFR § 80.1095** and IMO performance standards), portable two-way VHF survival-craft transceivers (SCTs) must combine three core traits {{< q "1-23D5" >}}:

- **Operation on Channel 16** (`156.800 MHz`) **simplex voice** (plus at least one additional simplex voice channel, commonly Channel 06 or 13 depending on design—check the specific exam trap below!).
- **Watertight** construction (specifically able to withstand immersion to a depth of **1 meter for 5 minutes**).
- A **fixed, non-removable (permanently affixed) antenna** so the vital radiator cannot snap off or get lost during abandonment.

## Which Channels Are Required—and Which Are Exam Traps

All GMDSS survival-craft radiotelephony equipment **must operate on VHF Channel 16** {{< q "1-23D4" >}}. *(Watch out for `457.525 MHz`—that is an older onboard/non-GMDSS frequency under § 80.271—and `121.5 MHz`, which is aeronautical AM distress.)*

Two "which statement is **NOT** true" questions test the exact channel exclusions:

- **NOT true — Channel 70:** Survival-craft VHF radios operate *simplex voice* on **Channel 16** and at least one other channel—**not** on **Channel 70**, which is reserved exclusively for digital DSC alerts {{< q "1-23D1" >}}.
- **NOT true — Channel 13:** Between the exam options, **Channel 13** (bridge-to-bridge navigational safety) is **not** a required survival-craft channel {{< q "1-23D2" >}}.

*(Notice that both questions confirm true statements: watertight to 1 m for 5 min, fixed non-removable antenna, simplex voice only, Channel 16, and **0.25 W minimum ERP**.)*

## Who May Communicate With Survival-Craft Radios

In an abandon-ship scenario, every rescuer and raft needs direct voice coordination on scene. Portable survival-craft transceivers are authorized to communicate with **all three** partners {{< q "1-23D3" >}}:

- **Between survival craft** (lifeboat to liferaft),
- **Between survival craft and ship** (the distressed mother ship or another vessel), and
- **Between survival craft and a rescue unit** (Coast Guard cutters, small boats, or helicopters).

## Sorting Out Minimum Power: `1 Watt` vs. `0.25 Watt ERP`

Look carefully at the wording across this Key Topic:

- When asked generally for the **minimum power of the survival-craft transceiver (SCT)**, the FCC Element 1 pool answer is **one watt (`1 W`)** {{< q "1-23D6" >}} (referring to nominal transmitter output power—often paired with a low-power setting of 1 W or less on marine handhelds).
- By contrast, the two *"NOT true"* items (**1-23D1** and **1-23D2**) list **`0.25 watts` minimum *effective radiated power (ERP)*** as a true GMDSS handheld specification (accounting for a compact, stubby survival-craft antenna).

*(Historical note: **47 CFR § 80.271** separately covers legacy portable survival-craft transceivers with at least `0.1 W` ERP.)* Keeping **ERP = 0.25 W** distinct from **SCT minimum power question = 1 W** protects you from getting tripped up on exam day.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| NOT true of survival-craft VHF (Ch 70 trap) | Does **NOT** operate on **Ch 70** (DSC-only) | {{< q "1-23D1" >}} |
| NOT true of survival-craft VHF (Ch 13 trap) | Does **NOT** require **Ch 13** (bridge-to-bridge) | {{< q "1-23D2" >}} |
| Stations SCTs may communicate with | Craft-to-craft, craft-to-ship, craft-to-rescue (**All of the above**) | {{< q "1-23D3" >}} |
| Required GMDSS survival-craft voice channel | **Channel 16** | {{< q "1-23D4" >}} |
| Required physical & operating characteristics | Ch 16 + watertight + permanent antenna (**All of these**) | {{< q "1-23D5" >}} |
| Minimum power of the SCT (direct pool Q) | **One watt (`1 W`)** *(vs. `0.25 W` ERP in 1-23D1/D2)* | {{< q "1-23D6" >}} |

{{< pool-quiz >}}
