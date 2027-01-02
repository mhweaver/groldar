---
title: "Distress Communications"
element: 1
subelement: "B"
subelement_title: "Communications Procedures"
key_topic: 10
weight: 10
status: "fact-checked"
summary: "Definition of MAYDAY distress traffic, absolute priority over all other maritime traffic, and required contents of a radiotelephone distress call and message."
questions:
  - "1-10B1"
  - "1-10B2"
  - "1-10B3"
  - "1-10B4"
  - "1-10B5"
  - "1-10B6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement B, Key Topic 10 — 1-10B1 through 1-10B6)"
  - "47 CFR § 80.91, § 80.311–§ 80.325 — Distress communications and priority (eCFR)"
---

Distress traffic sits at the top of the maritime priority hierarchy, overriding every routine, safety, and urgency exchange on the air.

## What Counts as Distress (`MAYDAY`)

In maritime radio, **Distress** is reserved for the gravest emergencies—specifically an internationally recognized communication signaling that a station is threatened by **grave and imminent danger and requests immediate assistance** (**47 CFR § 80.314**) {{< q "1-10B3" >}}. The spoken distress word is **`MAYDAY`** (from the French *m'aider*, "help me").

**Distress traffic** encompasses more than just that initial cry for help: it includes **all messages relative to the immediate assistance required** by a ship, aircraft, or other vehicle threatened by grave or imminent danger, including life-and-safety emergencies such as **man overboard** {{< q "1-10B6" >}}. Once distress traffic is underway on a channel, nearby stations may not interfere and must remain silent unless able to render assistance (the controlling station can impose silence with `SEELONCE MAYDAY`).

## Highest Priority in Maritime Service

Under **47 CFR § 80.91**, the maritime priority ladder is unambiguous: **Distress calls stand highest**, followed by communications preceded by [Urgency (`PAN-PAN`) and Safety (`SECURITE`)]({{< relref "/element-1/kt-11-urgency-and-safety-communications.md" >}}) {{< q "1-10B2" >}}. Every other communication—routine ship business, port calls, and even non-distress government traffic—sits *below* those three safety tiers {{< q "1-10B4" >}}.

{{< diagram src="diagrams/e1-kt10/distress-priority-sequence.svg" caption="Figure 1. Left: Maritime communication priority hierarchy placing MAYDAY (Distress) above PAN-PAN (Urgency), SECURITE (Safety), and routine traffic. Right: The four-step radiotelephone MAYDAY call and message structure." >}}

## What Goes Into a Distress Call and Message

A rescuer cannot launch a boat or helicopter toward a vague shout for help. Under **47 CFR § 80.314** and **§ 80.320**, every distress message must give responders the essential facts to find and assist you—at minimum the **name of the vessel**, its **location**, and the **type of distress plus specifics of the help requested** {{< q "1-10B1" >}}.

In full radiotelephone form, speak slowly and distinctly and include all three parts {{< q "1-10B5" >}}:

1. **Distress call:** `"MAYDAY"` spoken **three times**, followed by `"This is"` and the **name of the vessel and call sign (in phonetics) spoken three times**.
2. **Position and vessel description:** Latitude and longitude (or bearing/distance from a charted landmark), plus rescue-aiding details such as **length, color, type of vessel, and number of persons on board (POB)**.
3. **Nature of distress and assistance required:** Fire, flooding, sinking, dismasted, man overboard, and what immediate help is needed.

Repeat the call and message at intervals until acknowledged. If nobody answers on the primary distress frequencies monitored under [Watchkeeping]({{< relref "/element-1/kt-03-watchkeeping.md" >}}) (VHF Ch 16 or 2182 kHz), **47 CFR § 80.311** authorizes a vessel in distress to use **any means and any available frequency** to attract attention and obtain help. Stations hearing or handling distress traffic must also enter a summary in the station logbook ([Log Entries]({{< relref "/element-1/kt-05-log-entries.md" >}})).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Required info in a Distress message | Vessel name + location + type/help requested (**All of these**) | {{< q "1-10B1" >}} |
| Highest priority ship-at-sea comms | **Distress**, then **Urgency**, then **Safety** | {{< q "1-10B2" >}} |
| Definition of a Distress communication | **Grave and imminent danger**, requesting **immediate assistance** | {{< q "1-10B3" >}} |
| Full radiotelephone priority order | **Distress → Urgency → Safety → all other comms** | {{< q "1-10B4" >}} |
| Complete radiotelephone Distress call & message | MAYDAY×3 + ID×3 + position/details + nature/help (**All of these**) | {{< q "1-10B5" >}} |
| Definition of Distress traffic | **All messages** relative to immediate assistance (incl. man overboard) | {{< q "1-10B6" >}} |

{{< pool-quiz >}}
