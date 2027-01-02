---
title: "Equipment Tests"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 17
weight: 17
status: "fact-checked"
summary: "Proper radiotelephone testing procedure, 10-second limit on 2182 kHz/Ch 16, daily GMDSS VHF-DSC tests, NBDP ARQ testing, and Inmarsat-C self-tests."
questions:
  - "1-17C1"
  - "1-17C2"
  - "1-17C3"
  - "1-17C4"
  - "1-17C5"
  - "1-17C6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement C, Key Topic 17 — 1-17C1 through 1-17C6)"
  - "47 CFR § 80.101 — Radiotelephone testing procedures (eCFR)"
  - "47 CFR § 80.409(e)(4) & § 80.1085 — GMDSS daily testing requirements (eCFR)"
---

Periodic testing verifies that shipboard transmitters, digital alerting controllers, and satellite terminals will work in an emergency without creating congestion on safety channels.

## On-Air Radiotelephone Test Procedure

Routine radio checks keep safety gear trustworthy, provided they never clog shared emergency channels. Under **47 CFR § 80.101**, the proper procedure for testing a radiotelephone installation is to **transmit your station's call sign, followed by the word `"test"`, on the frequency being used for the test** {{< q "1-17C1" >}}. Listen first to make sure the channel is clear (following the standard pre-transmission monitoring rule in [Operating Procedures-2]({{< relref "/element-1/kt-09-operating-procedures-2.md" >}})), and if another station objects or asks you to wait, stop immediately.

When may you run an on-air radiotelephone test? **At any time**—except during **silent periods**—as necessary to assure proper operation {{< q "1-17C6" >}}. On `2182 kHz`, the legacy rule observed twice-hourly silent periods at `:00–:03` and `:30–:33` UTC *(mandatory `2182 kHz` silence periods were later retired under GMDSS and USCG ended its `2182 kHz` voice watch in 2013; see [Watchkeeping]({{< relref "/element-1/kt-03-watchkeeping.md" >}}))*.

On the critical calling-and-distress channels (**2182 kHz** and **VHF Channel 16**), FCC rules impose a strict brevity cap: testing must not continue for more than **`10 seconds`** in any 5-minute period {{< q "1-17C2" >}} (**47 CFR § 80.101(a)(3)** requires at least 5 minutes between tests on those two frequencies). Keep it short, clear, and decisive.

## GMDSS Daily, NBDP, and Inmarsat-C Testing

Different GMDSS subsystems verify end-to-end readiness in different ways:

- **Compulsory VHF-DSC at sea:** Test at minimum **daily** intervals while at sea using the radio's built-in internal self-test, never by sending live DSC distress alerts on Channel 70 {{< q "1-17C3" >}}. Record these daily checks in the station log alongside the routine [EPIRB]({{< relref "/element-1/kt-21-epirbs.md" >}}) and [reserve power]({{< relref "/element-1/kt-20-power-sources.md" >}}) tests covered in [Log Entries]({{< relref "/element-1/kt-05-log-entries.md" >}}).
- **MF-HF NBDP (SITOR / radiotelex):** The best real-world verification is to initiate an **ARQ call** to a Coast Station and wait for the automatic exchange of answerbacks {{< q "1-17C4" >}}. Unlike one-way FEC, an ARQ handshake proves *both* your transmit path and your receive/decode path work across the ocean link.
- **Inmarsat-C terminal:** The best test—confirming end-to-end satellite uplink, Land Earth Station routing, and downlink reception—is to compose and send a brief message to **your own Inmarsat-C terminal** {{< q "1-17C5" >}}. Watching a "Send" indicator flash only confirms transmission began; receiving your own message back proves the whole satellite loop works.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Proper radiotelephone on-air test procedure | Call sign + **`"test"`** on the frequency used | {{< q "1-17C1" >}} |
| Max test duration on `2182 kHz` or `Ch 16` | **`10 seconds`** in any 5-minute period | {{< q "1-17C2" >}} |
| Minimum GMDSS VHF-DSC test interval at sea | **Daily** | {{< q "1-17C3" >}} |
| Best test for MF-HF NBDP system | **ARQ call to a Coast Station** + automatic answerback exchange | {{< q "1-17C4" >}} |
| Best test for Inmarsat-C terminal | Send a brief **message to your own Inmarsat-C terminal** | {{< q "1-17C5" >}} |
| When you may test a radiotelephone on the air | **Any time** necessary (**except silent periods**) | {{< q "1-17C6" >}} |

{{< pool-quiz >}}
