---
title: "Amplifiers-1"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 51
weight: 51
status: "draft"
summary: "Amplifier Classes A, AB, B, and C: bias points relative to cutoff, conduction angles, linearity, and efficiency trade-offs."
questions:
  - "3-51G1"
  - "3-51G2"
  - "3-51G3"
  - "3-51G4"
  - "3-51G5"
  - "3-51G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

Inside a commercial marine or aviation transceiver, not every amplifier stage is biased the same way. An audio preamplifier or a 150-watt HF single-sideband (SSB) linear amplifier must preserve the exact shape and amplitude envelope of a human voice without splattering distortion across neighboring maritime distress channels. By contrast, a 25-watt VHF FM marine transmitter radiates a constant-amplitude carrier—so its final RF power amplifier does not need to reproduce amplitude swings at all and can be biased aggressively to convert DC battery power into RF output with minimal wasted heat! Engineers categorize these biasing trade-offs into four classic amplifier operating classes: **Class A**, **Class AB**, **Class B**, and **Class C**.

---

## Defining Amplifier Classes by Bias Point and Conduction Angle

Every analog amplifier class is defined by **where the transistor or tube's DC resting (quiescent) bias point sits** on its input-output transfer curve—which directly determines what fraction of a $360^\circ$ input sine-wave cycle produces output current (the **conduction angle** or **operating angle**):

### 1. Class A — Full $360^\circ$ Conduction, Maximum Linearity
A **Class A amplifier** biases the active device squarely in the middle of its straight-line (linear) active region so collector/plate current flows continuously at all times—even with zero input signal.
- **Continuous Output Without Cutoff:** **Class A is the class of amplifier distinguished by the presence of output throughout the entire signal cycle and where the input never goes into the cutoff region** {{< q "3-51G1" >}}.
- **Conduction Angle:** **The distinguishing feature of a Class A amplifier is output for the entire 360 degrees of the signal cycle** {{< q "3-51G2" >}}.
- **Linearity Crown:** Because the entire input waveform stays on the straightest part of the transistor's curve without ever clipping at cutoff or saturation, **Class A has the highest linearity and least distortion** {{< q "3-51G3" >}}.
- **Trade-Off:** Worst efficiency! Because full quiescent current flows constantly even during pauses between spoken words, typical Class A efficiency sits around 20%–35% (50% theoretical maximum with transformer coupling), making Class A standard for low-level audio, receiver RF/IF stages, and low-power linear driver stages rather than high-power finals.

### 2. Class AB — The Linear Power Amplifier Compromise ($180^\circ$ to $360^\circ$)
If you slide the DC bias point down close to cutoff—leaving just a modest resting idling current—the device conducts through all of the positive half-cycle plus a small slice of the negative half-cycle.
- **Conduction Angle:** **Class AB is the class of amplifier that has an operating angle of more than 180 degrees but less than 360 degrees when driven by a sine wave signal** {{< q "3-51G6" >}}.
- **Why SSB Loves Class AB:** Wired in a push-pull pair (two transistors handling opposite halves of the waveform), Class AB eliminates the harsh "crossover distortion" around zero volts while delivering far higher efficiency (~50%–65%) than Class A—making **Class AB** the universal standard for HF SSB linear power amplifiers and hi-fi audio output stages.

### 3. Class B — Biased Right at Cutoff ($180^\circ$)
Biased squarely at the cutoff threshold (zero resting current with no signal), a **Class B** device conducts for exactly one half-cycle ($180^\circ$) and remains off for the other half-cycle—raising theoretical efficiency to 78.5% (typically ~60%–65% in practice) while requiring push-pull pairs or a resonant flywheel tank circuit to reconstruct the missing half-cycle. *(Covered in greater detail in Key Topic 52.)*

### 4. Class C — Biased Well Beyond Cutoff, Highest Efficiency
Slide the DC bias point even further past cutoff so the transistor or vacuum tube sits completely turned OFF until only the very tallest positive crest of the input RF drive wave punches above the turn-on threshold!
- **Deep Cutoff Bias:** **Class C is the class of amplifier distinguished by the bias being set well beyond cutoff** {{< q "3-51G5" >}}.
- **Efficiency Crown:** Because the transistor conducts only in brief, sharp current pulses (less than $180^\circ$, typically $90^\circ$–$140^\circ$) right when its collector-to-emitter voltage swings lowest, internal heat dissipation ($V \times I$) plunges dramatically. Consequently, **Class C provides the highest efficiency** {{< q "3-51G4" >}} (commonly 70%–85%+ in real RF transmitters!).
- **Limitation:** Those brief current pulses are wildly nonlinear and packed with harmonics, so a Class C amplifier **cannot** amplify SSB or low-level AM directly—it is reserved strictly for constant-envelope modes (**FM**, **CW**, **FSK**) or high-level plate/collector-modulated AM, always paired with a resonant **output tank circuit** whose "flywheel effect" restores a clean sine wave and strips off harmonics!

### Master Amplifier Class Comparison Table

| Class | DC Bias Point | Conduction Angle | Typical Efficiency | Linearity / Distortion | Classic Commercial Radio Role |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Class A** | Midpoint of linear region (never hits cutoff) | **$360^\circ$** (`3-51G1`, `3-51G2`) | Lowest (~25%–50%) | **Highest linearity / least distortion** (`3-51G3`) | Audio amps, receiver RF/IF, SSB drivers |
| **Class AB** | Slightly above cutoff (small idle current) | **$>180^\circ$ and $<360^\circ$** (`3-51G6`) | Moderate (~50%–65%) | High linearity (in push-pull) | **SSB linear power amplifiers**, push-pull audio |
| **Class B** | Right at cutoff (zero idle current) | **$180^\circ$** | Good (~60%–75%) | Good (in push-pull / tuned RF) | High-power linear RF push-pull finals |
| **Class C** | **Well beyond cutoff** (`3-51G5`) | **$<180^\circ$** | **Highest** (~70%–85%+) (`3-51G4`) | Nonlinear (needs tank flywheel) | **FM, CW, FSK** RF finals; high-level AM finals |

{{< diagram src="diagrams/e3-kt51/amplifier-classes-bias-angles.svg" caption="Amplifier Classes A, AB, B, and C bias points, conduction angles, linearity, and efficiency trade-offs (3-51G1–3-51G6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Linearity vs. Efficiency Opposites (`3-51G3` vs. `3-51G4`):** **Class A** always wins **highest linearity / least distortion**; **Class C** always wins **highest efficiency** (among analog classes A, AB, B, C).
- **Conduction Angle Ladder:** **A** = $360^\circ$ (`3-51G2`); **AB** = $>180^\circ$ and $<360^\circ$ (`3-51G6`); **B** = $180^\circ$; **C** = $<180^\circ$ (biased well beyond cutoff, `3-51G5`).

{{< pool-quiz >}}
