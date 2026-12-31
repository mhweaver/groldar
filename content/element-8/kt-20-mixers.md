---
title: "Mixers"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 20
weight: 20
status: "draft"
summary: "RADAR first-detector mixers: silicon crystal and PIN diodes, low-level frequency conversion, Fig. 8A1 Block 49, and zero IF output with no echo (Fig. 8C9)."
questions:
  - "8-20C1"
  - "8-20C2"
  - "8-20C3"
  - "8-20C4"
  - "8-20C5"
  - "8-20C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

## Overview & Shipboard Context

Because no ordinary transistor or vacuum tube amplifier from classic radar eras could amplify a faint 9.4 GHz microwave echo directly without drowning it in noise, a marine radar receiver immediately heterodynes the incoming microwave echo down to a manageable **30 MHz or 60 MHz Intermediate Frequency (IF)** inside its **RF mixer** (historically called the **first detector**). Key Topic 20 explains how microwave diode mixers perform low-level frequency conversion, identifies the semiconductor diodes used (**silicon crystals and PIN diodes**), ties back to **Fig. 8A1 Block 49**, and analyzes official schematic **Fig. 8C9**!

---

## Purpose & Semiconductor Devices of the RADAR RF Mixer

1. **Core Job of the RF Mixer (`8-20C3`):** Mixing combines a weak incoming microwave target echo (e.g., $9{,}410\text{ MHz}$) with the steady local oscillator injection (e.g., $9{,}470\text{ MHz}$) to generate the difference IF ($60\text{ MHz}$). Formally, **an RF mixer in a RADAR system converts a low-level signal to a different frequency** {{< q "8-20C3" >}}.
2. **Primary Frequency Conversion Device (`8-20C2`, `8-20C4`, `8-20C6`):** Instead of bulky low-frequency pentagrid converter vacuum tubes (which stop working well below 100 MHz!), microwave radar mixers use ultra-low-capacitance semiconductor diodes mounted right inside the waveguide mixer cavity:
   - **During reception, down-conversion is handled by a crystal diode** {{< q "8-20C2" >}}.
   - Specifically across classic and modern marine radar front ends (where silicon crystals / Schottky barrier diodes perform mixing and PIN diodes act as microwave limiters/mixers in integrated front-end modules), **radar mixers rely on silicon crystal and PIN diodes** {{< q "8-20C4" >}} {{< q "8-20C6" >}}!
3. **Identifying Block 49 in Official Fig. 8A1 (`8-20C5`):** Recall our master 5-block map of **Fig. 8A1** from Key Topic 7 (`46` = TR box, `47` = RF Attenuator, `48` = Klystron LO, `49` = Crystal Detector/Mixer, `50` = Discriminator): **in Fig. 8A1, block 49 represents the crystal detector (the mixer)** {{< q "8-20C5" >}}.

---

## Analyzing Official Exam Schematic: Fig. 8C9 (`8-20C1`)

**Figure 8C9** shows a simplified crystal-diode RADAR mixer circuit receiving a continuous-wave local oscillator signal (for example, $4{,}095\text{ MHz}$ or $4{,}155\text{ MHz}$) and feeding its output through a **tuned $60\text{ MHz}$ IF output transformer** into the IF amplifier!

Now read the exact scenario in **`8-20C1`**: *"What is the output of the circuit when **no echoes are being received**?"*
Think carefully!
- When a target echo arrives (say at $4{,}155\text{ MHz}$), it beats against the $4{,}095\text{ MHz}$ local oscillator inside the crystal diode to create a $60\text{ MHz}$ IF difference pulse that sails cleanly through the $60\text{ MHz}$ tuned IF output transformer!
- When **NO echoes are being received**, ONLY the single $4{,}095\text{ MHz}$ (or $4{,}155\text{ MHz}$) local oscillator signal is present at the crystal diode—generating steady DC rectified crystal current (typically ~1–3 mA) and microwave LO energy that the $60\text{ MHz}$ IF output transformer completely blocks! There is **no** second RF frequency to beat against the LO, so **no $60\text{ MHz}$ IF difference signal exists**!

Therefore, **in Fig. 8C9, when no echoes are being received, NO output is developed** {{< q "8-20C1" >}}! *(Don't get fooled by Choices A, B, or C listing `60 MHz CW`, `4095 MHz CW`, or `4155 MHz CW`—without an incoming echo to mix with the LO, the IF output transformer delivers ZERO signal!)*

{{< diagram src="figures/element8/fig-8c9.png" caption="Official FCC Figure 8C9: Simplified crystal diode RADAR mixer schematic. When no incoming echo is received, no beat difference frequency is produced and zero IF output is developed (8-20C1)." >}}

{{< diagram src="diagrams/e8-kt20/radar-mixer-diodes-and-8a1.svg" caption="RADAR first-detector mixer (Fig. 8A1 Block 49) converting low-level echoes to IF (8-20C3, C5), paired with silicon crystal and PIN diode semiconductor devices (8-20C2, C4, C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Zero Output Without an Echo in Fig. 8C9 (`8-20C1`):** Remember—a mixer needs *two* input frequencies to produce a difference IF! With no echoes arriving, **no output is developed**!
- **Both Silicon Crystals AND PIN Diodes (`8-20C4`, `8-20C6`):** In `8-20C6`, pick Choice A (**PIN diodes and silicon crystals**) rather than picking just one alone!
- **Fig. 8A1 Block 49 (`8-20C5`):** Block `49` = **Crystal detector (the mixer)**!

{{< pool-quiz >}}
