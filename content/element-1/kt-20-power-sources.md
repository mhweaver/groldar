---
title: "Power Sources"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 20
weight: 20
status: "draft"
summary: "Small passenger vessel battery inspection intervals, GMDSS emergency vs. Reserve Source of Energy (RSE) requirements, and RSE independence."
questions:
  - "1-20D1"
  - "1-20D2"
  - "1-20D3"
  - "1-20D4"
  - "1-20D5"
  - "1-20D6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement D, Key Topic 20 — 1-20D1 through 1-20D6)"
  - "47 CFR § 80.1099 — GMDSS ship sources of energy (eCFR)"
  - "47 CFR § 80.917–§ 80.921 — Small passenger vessel reserve power supply requirements (eCFR)"
---

## Three Layers of Shipboard Radio Power

A fire or flooded engine room can kill a ship's main switchboard in seconds—right when the bridge needs to call for help. That is why GMDSS rules (**47 CFR § 80.1099**) build **three independent layers** of power underneath distress communications:

1. **Main source of electrical power:** The ship's normal underway generators.
2. **Emergency source of electrical power:** Typically an emergency diesel generator positioned above the waterline to take over when main power fails.
3. **Reserve Source of Energy (RSE):** Dedicated backup batteries designed specifically for the radio room.

**All newly constructed ships under GMDSS must carry *both* emergency and reserve power sources** for radio communications {{< q "1-20D5" >}}. Having a second 406 MHz EPIRB or a big battery bank does *not* waive the emergency generator, and having an emergency generator does *not* waive the RSE.

{{< diagram src="diagrams/e1-kt20/gmdss-power-architecture.svg" caption="Figure 1. Three-tier GMDSS power architecture: if both main generators and the emergency diesel generator fail, the independent Reserve Source of Energy (RSE) battery bank keeps distress and safety radio gear alive." >}}

## Defining the Reserve Source of Energy (RSE)

Several Element 1 pool items test the exact concept of the **Reserve Source of Energy (RSE)** from slightly different angles:

- It is the backup power source supplying GMDSS radio installations for **Distress and Safety communications when both the vessel's main and emergency generators cannot** {{< q "1-20D3" >}} {{< q "1-20D4" >}} {{< q "1-20D6" >}}.
- Crucially, the RSE **must be independent of the ship's electrical system** (and propelling power) whenever it is needed to supply power to GMDSS equipment {{< q "1-20D2" >}}. *(When normal power is healthy, a charger floats the batteries; the moment ship power dies, the batteries isolate and carry the radio console on their own.)*

## Testing Reserve Batteries on Small Passenger Vessels

Batteries quietly lose capacity with age, heat, and sulfation. To stay compliant for a **small passenger vessel**, those reserve batteries must undergo testing **at least every 12 months—or during the scheduled vessel inspection** {{< q "1-20D1" >}}.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Small passenger vessel reserve battery test interval | **≤ 12 months, or during the inspection** | {{< q "1-20D1" >}} |
| Key characteristic of GMDSS RSE | **Independent of ship's electrical system** when supplying GMDSS | {{< q "1-20D2" >}} |
| Backup when main & emergency generators fail | **Reserve Source of Energy (RSE)** | {{< q "1-20D3" >}} |
| Term for last-line GMDSS console power source | **Reserve Source of Energy (RSE)** | {{< q "1-20D4" >}} |
| Requirement for newly built GMDSS ships | **BOTH emergency AND reserve** power sources | {{< q "1-20D5" >}} |
| Formal meaning of RSE | Energy to run **Distress & Safety radio** if main + emergency fail | {{< q "1-20D6" >}} |

{{< pool-quiz >}}
