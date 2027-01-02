---
title: "Urgency and Safety Communications"
element: 1
subelement: "B"
subelement_title: "Communications Procedures"
key_topic: 11
weight: 11
status: "fact-checked"
summary: "PAN-PAN urgency calls vs. SECURITE safety broadcasts, authorization to transmit urgency signals, priority placement, and real-world maritime examples."
questions:
  - "1-11B1"
  - "1-11B2"
  - "1-11B3"
  - "1-11B4"
  - "1-11B5"
  - "1-11B6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement B, Key Topic 11 — 1-11B1 through 1-11B6)"
  - "47 CFR § 80.327 — Urgency signals and messages (eCFR)"
  - "47 CFR § 80.329 — Safety signals and messages (eCFR)"
---

Beneath [Distress (`MAYDAY`)]({{< relref "/element-1/kt-10-distress-communications.md" >}}), maritime radio reserves **Urgency (`PAN-PAN`)** and **Safety (`SECURITE`)** so urgent medical needs and navigational warnings clear the air without falsely triggering full distress procedures. This chapter covers when each signal applies, who may authorize it, and how it ranks against routine traffic.

## Why Maritime Radio Needs Two Tiers Below `MAYDAY`

Not every serious situation at sea involves a sinking hull or imminent loss of life. Calling `MAYDAY` for a broken propeller shaft or a gale warning would drown out vessels truly fighting to stay afloat. Maritime rules therefore define two distinct priority tiers beneath [Distress (`MAYDAY`)]({{< relref "/element-1/kt-10-distress-communications.md" >}}): **Urgency (`PAN-PAN`)** and **Safety (`SECURITE`)**.

## Urgency Communications (`PAN-PAN`)

The international **Urgency** signal is the spoken phrase **`"PAN-PAN"`**, repeated **three times** before the call (**47 CFR § 80.327(c)**) {{< q "1-11B2" >}}. Its historic radiotelegraph counterpart is `XXX` sent three times.

An urgency transmission indicates you have a **very urgent message** concerning the safety of a vessel, aircraft, or person that has *not* escalated to grave and imminent danger. A classic example is a **request for medical assistance** below the level of a Distress, or a critical weather bulletin more pressing than a routine safety advisory {{< q "1-11B1" >}}.

Because `PAN-PAN` clears the frequency and requires listening stations to monitor for at least **3 minutes** (**§ 80.327(f)**), two rules strictly govern it:

- **Authorization:** The Urgency signal may be sent only on the authority of the **master of the ship** or the person responsible for the mobile station (**§ 80.327(a)**) {{< q "1-11B4" >}}—not simply because an operator holds an FCC license.
- **Priority:** Urgency ranks above Safety and all routine calls, and lower only than **Distress (`MAYDAY`)** (**§ 80.327(d)**) {{< q "1-11B5" >}}.

If an Urgency broadcast directed "to all stations" calls for action and the situation later resolves, the sending station must cancel it.

## Safety Communications (`SECURITE`)

One step below Urgency sits the **Safety** tier. A Safety transmission alerts nearby mariners that your station is about to send an important **navigational or meteorological warning**—such as a storm warning, dangerous ice, a submerged wreck, a drifting shipping container, or an extinguished lighthouse (**47 CFR § 80.329**) {{< q "1-11B3" >}}.

The internationally recognized radiotelephony Safety signal is **`"SECURITE"`** (pronounced *say-cure-ih-tay*, as in French), spoken **three times** and followed by the station call sign or vessel identification spoken three times {{< q "1-11B6" >}}. Its historic Morse radiotelegraphy equivalent is `TTT` sent three times. Stations hearing `SECURITE` must refrain from interfering with the warning message—and under the station recordkeeping rules in [Log Entries]({{< relref "/element-1/kt-05-log-entries.md" >}}), urgency traffic and non-VHF safety messages affecting your own vessel belong in the station log, whereas routine VHF safety broadcasts are exempt.

## Quick Comparison: Distress vs. Urgency vs. Safety

| Signal | Voice Word (×3) | Historic CW | Meaning | Typical Example |
| --- | --- | --- | --- | --- |
| **Distress** | `MAYDAY` | `SOS` | Grave & imminent danger | Flooding, fire, sinking, man overboard |
| **Urgency** | `PAN-PAN` | `XXX` | Very urgent safety issue | Non-life-threatening medical request, disabled adrift |
| **Safety** | `SECURITE` | `TTT` | Nav or weather warning | Storm warning, debris hazard, aid to navigation out |

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Typical Urgency transmission | **Medical request below Distress** / critical weather above Safety | {{< q "1-11B1" >}} |
| International radiotelephony Urgency signal | **`PAN-PAN`** spoken **three times** | {{< q "1-11B2" >}} |
| What a Safety transmission is | Notice of an important **navigation or weather warning** | {{< q "1-11B3" >}} |
| Who may authorize an Urgency signal | **Master of ship or person responsible for mobile station** | {{< q "1-11B4" >}} |
| Urgency has lower priority than | **Distress** only | {{< q "1-11B5" >}} |
| Safety signal call word (spoken ×3) | **`SECURITE`** (not `"SAFETY"`) | {{< q "1-11B6" >}} |

{{< pool-quiz >}}
