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

When both the main ship generators and the emergency generator fail, the **Reserve Source of Energy (RSE)** is the dedicated last-line backup supply—typically a protected battery bank—that keeps the GMDSS console and its **Distress and Safety** radio installations operating {{< q "1-20D3" >}} {{< q "1-20D4" >}} {{< q "1-20D6" >}}.

To remain reliable during a total blackout, the RSE must be **independent of the ship's electrical system** (and propelling power) whenever it supplies power to GMDSS equipment {{< q "1-20D2" >}}. During normal operation a charger floats the batteries; the moment ship power drops out, the batteries isolate and carry the radio console on their own.

## Testing Reserve Batteries on Small Passenger Vessels

Batteries quietly lose capacity with age, heat, and sulfation, so regulations require routine verification. On small passenger vessels, reserve batteries must be tested at intervals not exceeding **12 months**, or during the **vessel inspection** {{< q "1-20D1" >}}.

Separately, compulsorily equipped GMDSS ships perform daily equipment tests, monthly (≤ 30-day) battery checks (**47 CFR § 80.409(e)(7)**, **§ 80.1099(f)(2)**), and monthly EPIRB inspections recorded under [Log Entries]({{< relref "/element-1/kt-05-log-entries.md" >}}) and [Equipment Tests]({{< relref "/element-1/kt-17-equipment-tests.md" >}}). For lead-acid cell chemistry, specific-gravity measurement, and charger maintenance, see [Element 3: Batteries (Part 1)]({{< relref "/element-3/kt-60-batteries-1.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Small passenger vessel reserve battery test interval | **≤ 12 months**, or during the inspection | {{< q "1-20D1" >}} |
| Key characteristic of GMDSS RSE | **Independent of ship's electrical system** | {{< q "1-20D2" >}} |
| Backup when main & emergency generators fail | **Reserve Source of Energy (RSE)** | {{< q "1-20D3" >}} |
| Term for last-line GMDSS console power source | **Reserve Source of Energy (RSE)** | {{< q "1-20D4" >}} |
| Requirement for newly built GMDSS ships | **Both emergency and reserve** power sources | {{< q "1-20D5" >}} |
| Formal meaning of RSE | Supplies **Distress & Safety radio** if main + emergency fail | {{< q "1-20D6" >}} |

{{< pool-quiz >}}
