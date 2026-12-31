---
title: "Timer - Trigger - Synchronizer Circuits"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 17
weight: 17
status: "draft"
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

## Overview & Shipboard Context

Think of a marine radar like a symphony orchestra: the magnetron, modulator, range-ring generator, sweep deflection coils, and CRT display must all hit their beats within fractions of a microsecond of one another, or target ranges drift and the PPI display collapses into a smeared mess! The conductor of the entire radar is a single master clock module called interchangeably the **timer**, **triggering section**, or **synchronizer**.

---

## Where Operation Begins & Every Job Performed by the Timer / Synchronizer

1. **Synonyms (`8-17B2`):** **In radar terminology, the triggering section goes by the name synchronizer** {{< q "8-17B2" >}} (and also called the master *timer circuit*).
2. **Where Every Pulse Cycle Starts (`8-17B3`):** Nothing in a pulse radar can fire until the master trigger pulse kicks off the sequence—therefore, **every pulse cycle in a RADAR system kicks off inside the triggering section** {{< q "8-17B3" >}}.
3. **Establishing PRR (`8-17B1`):** **The timer (synchronizer circuit) is the RADAR circuit that determines the pulse repetition rate (PRR)** {{< q "8-17B1" >}} (not the artificial transmission line/PFN, which sets pulse *width*!).
4. **All Three Master Outputs of the Timer Circuit (`8-17B4` & `8-17B6`):** Every time the timer fires a cycle, it simultaneously orchestrates three vital system functions—so for `8-17B4` choose **All of the above** {{< q "8-17B4" >}}:
   - **Determines the pulse repetition rate (PRR)** (triggers the modulator/magnetron);
   - **Determines range markers** (gates the precision fixed range-ring oscillator cleanly at range = 0);
   - **Provides blanking and unblanking signals for the CRT**!
   - Specifically, why does a classic PPI **CRT** need **unblanking pulses**? While the electron beam sweeps outward from screen center to edge (listening for returning echoes), the timer sends an **unblanking pulse** to turn the CRT beam ON so echoes paint brightly; the instant the sweep hits the rim and snaps back ("retrace") to the center, the timer **blanks** the CRT dark so ugly retrace lines never streak across the display! Accordingly, **unblanking pulses produced by the timer circuit are sent to the CRT** {{< q "8-17B6" >}}.

---

## Generating Precision Master Timing Pulses: The Single-Swing Blocking Oscillator (`8-17B5`)

What classic oscillator topology produces the ultra-sharp, steep-edged, high-amplitude narrow timing triggers a pulse radar synchronizer needs? Remember from Key Topic 9 (`8-9A1`) how a **blocking oscillator** snaps cleanly into a brief regenerative burst and immediately cuts itself off! Specifically, **a single-swing blocking oscillator is the circuit best used to provide accurate timing pulses for pulse RADARs** {{< q "8-17B5" >}} (delivering a crisp, fast-rising trigger pulse with minimal timing jitter to fire the modulator switch and sweep circuits in lockstep!).

{{< diagram src="diagrams/e8-kt17/synchronizer-timer-hub.svg" caption="Hub-and-spoke diagram of the RADAR triggering section/synchronizer (8-17B2, 8-17B3) powered by a single-swing blocking oscillator (8-17B5) driving PRR (8-17B1), range markers (8-17B4), and CRT unblanking pulses (8-17B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Timer Sets PRR, PFN Sets Pulse Width (`8-17B1` vs. `8-14B3`):** Never pick "artificial transmission line" for PRR—the **timer (synchronizer circuit)** sets **PRR**!
- **Unblanking Pulses Go to the CRT (`8-17B6`):** Blanking/unblanking controls the display beam visibility—always sent straight to the **CRT** (never IF amps, mixer, or discriminator!).
- **Single-Swing Blocking Oscillator (`8-17B5`):** Distinct from an AFC sinewave oscillator or non-symmetrical astable multivibrator!

{{< pool-quiz >}}
