---
title: "Power Sources"
element: 1
subelement: "D"
subelement_title: "Other Equipment"
key_topic: 20
weight: 20
status: "fact-checked"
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

Shipboard safety rules assume that a vessel's primary electrical plant can fail during the very emergency that requires a distress call. GMDSS regulations therefore require layered power sources backed by routine testing and logkeeping.

## Three Layers of Shipboard Radio Power

A fire or flooded engine room can kill a ship's main switchboard in seconds—right when the bridge needs to call for help. That is why GMDSS rules (**47 CFR § 80.1099**) build **three independent layers** of power underneath distress communications:

1. **Main source of electrical power:** The ship's normal underway generators.
2. **Emergency source of electrical power:** Typically an emergency diesel generator positioned above the waterline to take over when main power fails.
3. **Reserve Source of Energy (RSE):** Dedicated backup batteries designed specifically for the radio room.

**All newly constructed ships under GMDSS must carry *both* emergency and reserve power sources** for radio communications {{< q "1-20D5" >}}. Having a second 406 MHz EPIRB or a big battery bank does *not* waive the emergency generator, and having an emergency generator does *not* waive the RSE.

{{< diagram src="diagrams/e1-kt20/gmdss-power-architecture.svg" caption="Figure 1. Three-tier GMDSS power architecture: if both main generators and the emergency diesel generator fail, the independent Reserve Source of Energy (RSE) battery bank keeps distress and safety radio gear alive." >}}

## Defining the Reserve Source of Energy (RSE)

Several Element 1 pool items test the exact concept of the **Reserve Source of Energy (RSE)** from slightly different angles:

- **Backup role:** The RSE supplies GMDSS radio installations for **Distress and Safety communications when both the vessel's main and emergency generators cannot** {{< q "1-20D3" >}}.
- **Console terminology:** It is the specific term for the last-line backup power source powering the GMDSS console when ship generators fail {{< q "1-20D4" >}}—not the emergency diesel generator or a portable standby generator.
- **Formal meaning:** By definition, RSE refers to the energy source that keeps GMDSS **Distress and Safety radio gear operating if both main and emergency power are lost** {{< q "1-20D6" >}}.
- **Electrical independence:** Crucially, the RSE **must be independent of the ship's electrical system** (and propelling power) whenever it is needed to supply power to GMDSS equipment {{< q "1-20D2" >}}. *(When normal power is healthy, a charger floats the batteries; the moment ship power dies, the batteries isolate and carry the radio console on their own.)*

## Testing Reserve Batteries on Small Passenger Vessels

Batteries quietly lose capacity with age, heat, and sulfation. Regulations therefore require routine verification:

- **Small passenger vessels:** Reserve batteries must be tested **at intervals not exceeding 12 months—or during the vessel inspection** {{< q "1-20D1" >}} (rather than every 3 months, every 6 months, or before every voyage).
- **Routine GMDSS checks:** Separately, compulsorily equipped GMDSS ships perform daily equipment tests, monthly (≤ 30-day) battery checks (47 CFR § 80.409(e)(7), § 80.1099(f)(2)), and monthly EPIRB inspections recorded under [Log Entries]({{< relref "/element-1/kt-05-log-entries.md" >}}) and [Equipment Tests]({{< relref "/element-1/kt-17-equipment-tests.md" >}}). For lead-acid cell chemistry, specific-gravity measurement, and charger maintenance, see [Element 3: Batteries (Part 1)]({{< relref "/element-3/kt-60-batteries-1.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Small passenger vessel reserve battery test interval | **≤ 12 months, or during the inspection** | {{< q "1-20D1" >}} |
| Key characteristic of GMDSS RSE | **Independent of ship's electrical system** when supplying GMDSS | {{< q "1-20D2" >}} |
| Backup when main & emergency generators fail | **Reserve Source of Energy (RSE)** | {{< q "1-20D3" >}} |
| Term for last-line GMDSS console power source | **Reserve Source of Energy (RSE)** | {{< q "1-20D4" >}} |
| Requirement for newly built GMDSS ships | **Both emergency and reserve** power sources | {{< q "1-20D5" >}} |
| Formal meaning of RSE | Energy to run **Distress & Safety radio** if main + emergency fail | {{< q "1-20D6" >}} |

{{< pool-quiz >}}
