---
title: "Timing Circuits"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 31
weight: 31
status: "draft"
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

## Overview & Shipboard Context

Key Topic 31 revisits the radar's master **Timing Circuit (Synchronizer)** from the bridge display's perspective—reinforcing how one crisp **pulse or square-wave** master clock ties the transmitter **modulator** and the display **sweep drive** into exact microsecond lockstep while remaining completely independent of the mechanically rotating antenna **resolver**!

---

## Six Rock-Solid Synchronizer / Timing Circuit Rules

Walk through all six Element 8 timing-circuit questions as one cohesive story:

1. **Circuit Name (`8-31D2`):** **That master timing stage is known as the synchronizer** {{< q "8-31D2" >}} (also known as the master timer or trigger generator).
2. **Primary Timing Function (`8-31D1`):** Before the transmitter can fire a burst or the display can measure range from zero miles, **timing circuits are used to develop synchronizing pulses for the transmitter system** {{< q "8-31D1" >}}.
3. **Output Waveform Shape (`8-31D5`):** Smooth sine waves or sloping triangle waves have ambiguous crossing points that would cause range jitter! To fire SCR/thyratron triggers and digital counters at exact nanosecond instants, **the synchronizer typically outputs a crisp pulse or square wave** {{< q "8-31D5" >}}.
4. **Primary Transmitter Stage Driven (`8-31D4`):** Inside the transmitter chain, the synchronizer trigger pulse fires directly into the modulator's SCR or thyratron switch—so **the synchronizer primarily affects the modulator** {{< q "8-31D4" >}} *(not the mixer, IF amp, or receiver front end!)*.
5. **Initiating the Display Sweep (`8-31D6`):** At the exact instant the modulator fires the magnetron, the display sweep must begin pulling the electron beam outward from zero range—therefore, **the sweep drive is initiated by the synchronizer** {{< q "8-31D6" >}}.
6. **What Is NOT Affected by the Timing Circuit? The Resolver Output (`8-31D3`)!** Think physically: the antenna scanner up on the ship's mast spins continuously at a steady mechanical ~24 RPM driven by an independent drive motor, and its geared **resolver** reports the physical compass angle continuously regardless of what PRF or range scale the radar timer is running! Therefore, while Pulse Repetition Frequency, Sweep Drive, and Modulation all depend directly on the master timer, **the resolver output is NOT affected by the timing circuit** {{< q "8-31D3" >}}.

{{< diagram src="diagrams/e8-kt31/synchronizer-display-timing.svg" caption="RADAR timing circuit (synchronizer) generating pulse or square-wave triggers for the transmitter modulator and display sweep drive, separate from the independent antenna resolver (8-31D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Resolver Is Strictly Independent of Timing (`8-31D3`):** Notice how **Resolver** appears as the exact exclusion answer across *three* different Key Topics (`8-23C4` not video input, `8-30D2` not video input, and `8-31D3` not affected by timing circuit!).
- **Modulator, Not Receiver (`8-31D4`):** The synchronizer primarily affects the **modulator** (and initiates the **sweep drive**, `8-31D6`).

{{< pool-quiz >}}
