---
title: "Equipment Faults-1"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 44
weight: 44
status: "draft"
summary: "Visual PPI screen fault diagnosis: STC blank center, oval range rings, slow TR recovery, concave pier, fixed bright ring, and missing memory block."
questions:
  - "8-44F1"
  - "8-44F2"
  - "8-44F3"
  - "8-44F4"
  - "8-44F5"
  - "8-44F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

## Overview & Shipboard Context

Subelement F puts you directly on the ship's bridge with a multimeter, an oscilloscope, and a worried captain pointing at a distorted radar screen! Every single question in Key Topic 44 describes a classic **visual display symptom** on a PPI or raster-scan radar—and asks you to pinpoint the exact front-panel misadjustment or failing circuit card behind it. Once you visualize *why* each geometric distortion happens on screen, all six diagnostics become unmistakable!

---

## Six Classic RADAR Screen Symptoms & Their Exact Root Causes

### 1. Blank Hole in Center of CRT (Shrinks as Range Scale Increases!) — Control vs. Hardware (`8-44F1` & `8-44F3`)
Picture a dead black circular hole right around the center of the PPI screen (`0` to say `1.5 NM` completely missing all targets and sea return!), and notice that when you switch from the `3-mile` scale out to the `12-mile` scale, that black hole shrinks physically smaller in diameter (meaning the blind period lasts a *fixed number of microseconds* right after each transmit pulse!).

Two completely different causes—one **operator knob**, one **defective component**—produce this exact fixed-time close-in blind spot:
* **Misadjusted Front-Panel Control (`8-44F1`):** Cranking the **Sensitivity Time Control (STC)** knob all the way up drives close-in IF receiver gain down to zero for the first several microseconds, erasing every close-in target! Thus, **the misadjusted operator front-panel control is Sensitivity Time Control (STC)** {{< q "8-44F1" >}}.
* **Defective Hardware Component (`8-44F3`):** If turning the STC knob all the way down *still* leaves that exact black blind hole in the center, the gas-filled **TR (or TRL limiter) cell** has become sluggish—suffering excessive **recovery time** so it stays ionized/shorted long after the transmit pulse ends, blinding the receiver during the first few miles! Thus, **the most likely defective hardware area is the TR (TRL) Cell** {{< q "8-44F3" >}}.

### 2. Oval-Shaped Range Rings (`8-44F2`)
Fixed range rings are mathematically perfect time circles—so if they stretch out vertically or horizontally into **ovals** on a fixed-yoke PPI screen, the horizontal (X) and vertical (Y) sweep amplitudes are unequal! Therefore, **when range rings on the PPI indicator are oval in shape, suspect the sweep generation circuit** {{< q "8-44F2" >}}.

### 3. Straight Pier Bending in a Concave Curve Near Center (`8-44F4`)
While tied up alongside a dead-straight concrete dock pier, the straight pier should paint as a dead-straight line on your radar screen! Why would a straight shoreline near the center of the PPI curve **concavely** (bending inward toward the center, or bowing outward convexly)?

Because microwave pulses take measurable fractions of a microsecond to travel up the ship's waveguide run from magnetron to antenna and back down to the receiver! If the display sweep starts slightly *before* or *after* the microwave pulse actually exits the antenna (range-zero offset error!), a straight line passing close to origin gets mathematically warped into a concave or convex curve! Accordingly, **a straight pier appearing to bend in a concave fashion near the center of the PPI is a primary indication that the waveguide compensation delay line (trigger/range-zero delay) needs adjusting** {{< q "8-44F4" >}}.

### 4. Bright Wide Ring at Fixed Distance on All Digital Ranges (`8-44F5`)
Suppose a digital-video radar displays a solid **bright, wide ring at the exact same physical screen radius across ALL digital range scales** while the transmitter operates normally! Because that bright stuck bit repeats identically at a fixed memory address index across every single azimuth spoke regardless of range scale (forming a solid $360^\circ$ bright ring!), it is a classic stuck bit inside the digital video buffer! Therefore, **the receiver circuit causing a bright, wide ring at a fixed distance on all digital ranges is the video storage RAM or shift register** {{< q "8-44F5" >}}.

### 5. Missing Video in a Rectangular Block on a Raster-Scan Screen (`8-44F6`)
A raster-scan radar paints its entire rectangular screen by reading pixels sequentially out of a grid of digital frame-buffer memory chips (each chip or memory bank owning a specific rectangular tile of screen pixels!). If the sweep or power supply failed, the *entire* screen or full scan lines would vanish—whereas a dead **rectangular patch/block** of missing video pinpoints a dead memory chip/bank cleanly! Therefore, **when a raster-scan RADAR display has missing video in a rectangular block on the screen, the most likely problem area is a memory area failure** {{< q "8-44F6" >}}.

{{< diagram src="diagrams/e8-kt44/ppi-display-fault-gallery.svg" caption="Visual PPI screen fault gallery: STC blank center (8-44F1), oval range rings (8-44F2), TR slow recovery (8-44F3), concave pier (8-44F4), fixed bright ring (8-44F5), and missing memory block (8-44F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Compare `8-44F1` vs. `8-44F3` Carefully!** Both describe the *exact same* center blank spot that shrinks as range scale increases!
  - `8-44F1` asks for the **operator front panel control** $\implies$ **Sensitivity Time Control (STC)**.
  - `8-44F3` asks for the **defective hardware area** $\implies$ **The TR (TRL) Cell**!
- **Pier Bending Concave Near Center (`8-44F4`):** Always **waveguide compensation delay line** (not CRT centering magnets or deflection coils!).
- **Bright Fixed Ring vs. Missing Rectangular Block (`8-44F5` vs. `8-44F6`):** Both are digital memory faults! Fixed bright ring across digital ranges $\rightarrow$ **Video storage RAM or shift register**; Missing rectangular block on raster scan $\rightarrow$ **Memory area failure**.

{{< pool-quiz >}}
