---
title: "Log Entries"
element: 1
subelement: "A"
subelement_title: "Rules & Regulations"
key_topic: 5
weight: 5
status: "fact-checked"
summary: "Mandatory log entry fields, test-logging cadence, GMDSS log location, key-letter abbreviations, and the VHF Safety logging exception."
questions:
  - "1-5A1"
  - "1-5A2"
  - "1-5A3"
  - "1-5A4"
  - "1-5A5"
  - "1-5A6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement A, Key Topic 5 — 1-5A1 through 1-5A6)"
  - "47 CFR § 80.409(a), (b), (e) — Station logs and ship radiotelephone logs (eCFR)"
  - "47 CFR § 80.1075 — GMDSS radio records (eCFR)"
  - "46 CFR § 25.26-50 — Monthly EPIRB testing (USCG/eCFR)"
---

Building on the custody, correction, and retention rules of [logkeeping]({{< relref "/element-1/kt-04-logkeeping.md" >}}), Part 80 specifies the exact details, test schedules, and traffic summaries that must appear in the station log.

## Basic Elements of Every Required Transmission Entry

When a radiotelephone station is required to log its transmissions, each entry must be specific enough to reconstruct *who* talked, *when*, and *to whom*. Required details include the **station identity, date, and time**, the **name of the operator on duty**, and the **call signs of the stations communicated with** {{< q "1-5A1" >}}. Using UTC (Coordinated Universal Time) prevents time-zone confusion as ships cross meridians.

## Abbreviations and Where the GMDSS Log Lives

Under **47 CFR § 80.409(b)(2)**, the GMDSS radio log must be kept orderly and readily accessible—specifically **at the GMDSS operating position** (typically on the bridge radio console), not off in the captain's office or sea cabin {{< q "1-5A3" >}}.

Shorthand keeps watch logs brisk during busy passages, and FCC rules (**47 CFR § 80.409(a)(1)**) expressly allow **key letters or abbreviations** in GMDSS radio logbooks **provided their proper meaning or explanation is noted elsewhere in the same log** {{< q "1-5A4" >}}. Anyone inspecting the log later must be able to decode every symbol without guessing.

## Test-Logging Cadence and Pre-Voyage Checks

Different pieces of GMDSS hardware follow distinct test schedules (remembered easily by how fast they degrade or how disruptive a test would be):

- **[EPIRB]({{< relref "/element-1/kt-21-epirbs.md" >}}) tests** are normally logged **monthly** (alongside checking physical condition, lanyard, hydrostatic release, and battery expiration date, consistent with USCG **46 CFR § 25.26-50**) {{< q "1-5A2" >}}. *(On-air false alerts are avoided by using only the beacon's built-in self-test mode.)*
- **Pre-voyage, pre-departure, and daily equipment checks** must be recorded to confirm the station is ready for sea, including DSC and equipment condition checks {{< q "1-5A5" >}}.

Keep the FCC and USCG logging intervals distinct: GMDSS radiotelephone checks are daily (**§ 80.409(e)(4)–(5)**), rather than merely weekly, and battery tests are not logged daily. Under **47 CFR § 80.409(e)(6)(iii)** and **(e)(7)**, FCC rules require a **weekly** entry that the EPIRB has been *inspected* and an entry at least every **30 days (monthly)** that batteries or other reserve power sources have been checked, while USCG **46 CFR § 25.26-50** requires **monthly** EPIRB *self-tests*—matching the exam's monthly EPIRB test-logging item.

## What Communications Must Be Logged—and the VHF Safety Exception

Under **47 CFR § 80.409(e)**, compulsory radiotelephone and GMDSS logs must capture:

- A summary of **all Distress communications heard** (and distress alerts relayed or SAR acknowledgements).
- **Urgency communications** affecting the station's own ship.
- **Safety communications *other than VHF*** affecting the station's own ship {{< q "1-5A5" >}}.

Notice why **VHF Safety** messages are excluded from mandatory logging: busy coastal channels carry constant routine VHF weather broadcasts, drawbridge notices, and harbor navigation alerts that would swamp a watch officer in paperwork. Consequently, mandatory logging does *not* extend to all Safety communications received on VHF {{< q "1-5A6" >}}; by contrast, logging required equipment tests, signing on and off watch, and entering the vessel's daily position *are* standard required entries.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Required fields in logged transmissions | Station/date/time + operator name + station call signs (**All of these**) | {{< q "1-5A1" >}} |
| True test-logging schedule | **EPIRB tests normally logged monthly** | {{< q "1-5A2" >}} |
| Location of GMDSS radio log | **At the GMDSS operating position** | {{< q "1-5A3" >}} |
| Abbreviations/key letters in GMDSS log | **Allowed** if their meaning is noted elsewhere in the log | {{< q "1-5A4" >}} |
| Pre-voyage/daily tests + distress/urgency/non-VHF safety | **Both** test entries and non-VHF safety summary rules are true | {{< q "1-5A5" >}} |
| VHF Safety logging exception | Not all Safety communications received on **VHF** need be logged | {{< q "1-5A6" >}} |

{{< pool-quiz >}}
