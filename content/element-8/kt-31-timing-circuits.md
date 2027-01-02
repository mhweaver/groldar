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

## Synchronizer Functions and Timing Independence

1. **Circuit name:** The master timing stage in a RADAR system is known as the **synchronizer** {{< q "8-31D2" >}} (also called the master timer or trigger generator).
2. **Primary timing function:** Before the transmitter fires a pulse or the display begins measuring range from zero miles, timing circuits develop **synchronizing pulses for the transmitter system** {{< q "8-31D1" >}}.
3. **Output waveform:** Smooth sine or triangle waves lack abrupt switching thresholds and would cause range jitter. To fire SCR or thyratron switches and digital counters at exact instants, the synchronizer typically outputs a **pulse or square wave** {{< q "8-31D5" >}}.
4. **Transmitter stage driven:** Within the transmitter chain, the synchronizer trigger pulse fires the modulator switch, so the timing circuit primarily affects the **modulator** {{< q "8-31D4" >}} rather than the mixer or IF stages.
5. **Initiating the display sweep:** At the exact instant the modulator fires the magnetron, the display must begin pulling the electron beam outward from zero range; accordingly, the **sweep drive** is initiated by the synchronizer {{< q "8-31D6" >}}.
6. **Independence from the antenna resolver:** The masthead scanner rotates continuously at a steady mechanical speed driven by its own motor, and its geared **resolver** reports antenna azimuth regardless of the radar's PRF or range scale. Therefore, while pulse repetition frequency, sweep drive, and modulation all depend on the master timer, the **resolver output** is *not* affected by the timing circuit {{< q "8-31D3" >}}.

{{< diagram src="diagrams/e8-kt31/synchronizer-display-timing.svg" caption="RADAR timing circuit (synchronizer) generating pulse or square-wave triggers for the transmitter modulator and display sweep drive, separate from the independent antenna resolver (8-31D1–D6)." >}}

## Quick Exam Checkpoints

- **Resolver independence:** The **resolver** output is *not* affected by the timing circuit {{< q "8-31D3" >}}, just as the resolver stays out of the [video amplifier]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}}) brightness path.
- **Synchronizer targets and waveform:** The timing circuit (synchronizer) {{< q "8-31D2" >}} outputs a **pulse or square wave** {{< q "8-31D5" >}} to supply transmitter synchronizing pulses {{< q "8-31D1" >}}, primarily affecting the **modulator** {{< q "8-31D4" >}} and initiating the **sweep drive** {{< q "8-31D6" >}}.

{{< pool-quiz >}}
