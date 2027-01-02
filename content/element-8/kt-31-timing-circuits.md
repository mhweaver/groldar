---
title: "Timing Circuits"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 31
weight: 31
status: "fact-checked"
summary: "Master timing circuit (synchronizer) outputting pulse or square-wave triggers to the modulator and sweep drive, independent of the antenna resolver."
questions:
  - "8-31D1"
  - "8-31D2"
  - "8-31D3"
  - "8-31D4"
  - "8-31D5"
  - "8-31D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

While [Timer - Trigger - Synchronizer Circuits]({{< relref "/element-8/kt-17-timer-trigger-synchronizer-circuits.md" >}}) introduced the master timer from the transmitter's perspective, this chapter examines the same **synchronizer** from the bridge display side. Using one sharp pulse or square-wave reference, the timing circuit locks the transmitter **modulator** and the display [sweep drive]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}}) into microsecond synchronization while remaining completely independent of the mechanically rotating antenna **resolver**.

## Inside the Master Timer

The master timing stage in a marine radar is the **synchronizer** {{< q "8-31D2" >}}, also known as the master timer or trigger generator. Before the transmitter fires a pulse or the display begins counting range from zero miles, the timing circuit generates synchronizing pulses for the transmitter system {{< q "8-31D1" >}}. Smooth sine or triangle waves lack abrupt switching edges and would introduce range jitter, so the synchronizer outputs a sharp **pulse or square wave** {{< q "8-31D5" >}} capable of firing SCRs, thyratrons, and digital counters at repeatable instants.

## What the Timer Controls—and What It Doesn't

Each sharp trigger pulse branches simultaneously to keep transmission and display ranging locked together. On the transmitter side, the trigger fires the high-voltage switching stage, so the timing circuit primarily affects the **modulator** {{< q "8-31D4" >}} rather than the mixer or IF strip. On the display side, the beam must start pulling outward from screen center at the exact microsecond the magnetron fires, so the synchronizer initiates the **sweep drive** {{< q "8-31D6" >}}. By contrast, the masthead scanner turns continuously under its own drive motor, and its geared angle sensor reports azimuth regardless of the selected PRF or range scale—meaning the **resolver output** is completely independent of the timing circuit {{< q "8-31D3" >}}.

{{< diagram src="diagrams/e8-kt31/synchronizer-display-timing.svg" caption="RADAR timing circuit (synchronizer) generating pulse or square-wave triggers for the transmitter modulator and display sweep drive, separate from the independent antenna resolver (8-31D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Primary timing function | Develops synchronizing pulses for the transmitter system | {{< q "8-31D1" >}} |
| Master timer name | Known as the synchronizer | {{< q "8-31D2" >}} |
| Independent stage | Antenna resolver output is unaffected by timing circuits | {{< q "8-31D3" >}} |
| Transmitter stage driven | Primarily affects the modulator | {{< q "8-31D4" >}} |
| Typical output waveform | Sharp pulse or square wave (low jitter) | {{< q "8-31D5" >}} |
| Display stage initiated | Starts the display sweep drive at $t = 0$ | {{< q "8-31D6" >}} |

{{< pool-quiz >}}
