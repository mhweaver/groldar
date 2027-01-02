---
title: "Timer - Trigger - Synchronizer Circuits"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 17
weight: 17
status: "fact-checked"
summary: "RADAR triggering section (synchronizer/timer) origin, single-swing blocking oscillator precision timing, PRR generation, range markers, and CRT blanking/unblanking pulses."
questions:
  - "8-17B1"
  - "8-17B2"
  - "8-17B3"
  - "8-17B4"
  - "8-17B5"
  - "8-17B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain radar synchronizer, blocking oscillator, and CRT blanking/unblanking)"
---

For a marine radar to measure range accurately, the modulator, magnetron, range-ring generator, sweep deflection coils, and display must all operate within fractions of a microsecond of one another. As introduced in [Marine RADAR Systems]({{< relref "/element-8/kt-01-marine-radar-systems.md" >}}) and examined from the display perspective in [Timing Circuits]({{< relref "/element-8/kt-31-timing-circuits.md" >}}), this master clock module is called interchangeably the **timer**, **triggering section**, or **synchronizer**.

## How the Timer / Synchronizer Coordinates Every Cycle

In marine radar schematics, the **synchronizer** is the standard name for the triggering section {{< q "8-17B2" >}} (also called the master *timer circuit*). Because no transmitter burst or indicator sweep can start until this master clock fires, every pulse cycle in the radar originates inside the **triggering section** {{< q "8-17B3" >}}.

By fixing the interval between master trigger pulses, the timer sets the **pulse repetition rate (PRR)** {{< q "8-17B1" >}}—leaving pulse *width* to the PFN or artificial transmission line. On each cycle, those same timing pulses carry out three concurrent tasks: setting the PRR, gating precision **range markers** from zero range, and supplying **blanking and unblanking** signals for the display {{< q "8-17B4" >}}. At $t = 0$, the timer fires an unblanking gate matching the duration of the outward radial sweep so the **CRT** electron beam paints returning echoes; once the beam reaches the edge, the gate drops so the beam is blanked (cut off) during the rapid snap-back ("retrace") to center, preventing visible retrace streaks. Unblanking pulses from the timer therefore feed directly to the **CRT** {{< q "8-17B6" >}}.

## Precision Master Timing: The Single-Swing Blocking Oscillator

To fire the modulator switch and sweep circuits with minimal timing jitter, the synchronizer needs a steep-edged, narrow, high-amplitude trigger pulse. As covered in [Circuits-1]({{< relref "/element-8/kt-09-circuits-1.md" >}}), a **blocking oscillator** uses positive transformer feedback to snap into a brief regenerative pulse and cut itself off via its RC timing network. Unlike a free-running (*astable*) oscillator that can drift on its own, a **single-swing** (*monostable / triggered*) blocking oscillator rests dormant until commanded by an external clock pulse, generating exactly one crisp output pulse per cycle—making it ideal for accurate pulse-radar timing {{< q "8-17B5" >}}.

{{< diagram src="diagrams/e8-kt17/synchronizer-timer-hub.svg" caption="Hub-and-spoke diagram of the RADAR triggering section/synchronizer (8-17B2, 8-17B3) powered by a single-swing blocking oscillator (8-17B5) driving PRR (8-17B1), range markers (8-17B4), and CRT unblanking pulses (8-17B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| PRR timing block | **Timer (synchronizer)** sets PRR; PFN sets width | {{< q "8-17B1" >}} |
| Triggering section name | Known as the **synchronizer** | {{< q "8-17B2" >}} |
| Pulse-cycle origin | Begins in the **triggering section** | {{< q "8-17B3" >}} |
| Three timer jobs | PRR, range markers, and CRT blanking/unblanking | {{< q "8-17B4" >}} |
| Precision trigger source | **Single-swing blocking oscillator** | {{< q "8-17B5" >}} |
| Unblanking destination | Sent directly to the **CRT** | {{< q "8-17B6" >}} |

{{< pool-quiz >}}
