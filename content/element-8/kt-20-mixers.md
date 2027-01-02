---
title: "Mixers"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 20
weight: 20
status: "fact-checked"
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

Amplifying a faint 9.4 GHz microwave echo directly at RF is impractical in classic radar receivers, so the front end immediately heterodynes the incoming return down to a **30 MHz or 60 MHz Intermediate Frequency (IF)** inside the **RF mixer** (historically called the **first detector**). Understanding how microwave diodes perform low-level frequency conversion connects the duplexer output directly to the [local oscillator]({{< relref "/element-8/kt-21-local-oscillators.md" >}}) and explains both **Fig. 8A1** and **Fig. 8C9**.

## Purpose & Semiconductor Devices of the RADAR RF Mixer

1. **Core role of the RF mixer:** Mixing combines a weak incoming microwave target echo (for example, $9{,}410\text{ MHz}$) with steady local oscillator injection ($9{,}470\text{ MHz}$) to generate the difference IF ($60\text{ MHz}$). In a RADAR system, **an RF mixer converts a low-level signal to a different frequency** {{< q "8-20C3" >}}.
2. **Microwave mixer diodes:** Rather than low-frequency pentagrid converter vacuum tubes (which lose effectiveness above ~100 MHz), microwave radar mixers mount ultra-low-capacitance semiconductor diodes directly inside a tuned waveguide mixer cavity:
   - **In the receive mode, frequency conversion is handled by a crystal diode** {{< q "8-20C2" >}}.
   - Across classic and modern marine radar front ends—where silicon point-contact crystals perform mixing and PIN diodes act as microwave limiters or integrated front-end elements—**RADAR mixers use silicon crystal and PIN diodes** {{< q "8-20C4" >}} {{< q "8-20C6" >}}. Because mixer crystals are easily damaged by static discharge or excess current, handle them using the grounding precautions covered in [Components - 1]({{< relref "/element-8/kt-07-components-1.md" >}}), and check forward-to-reverse resistance or replace a failed crystal together with the TR tube as detailed in [Equipment Faults-3]({{< relref "/element-8/kt-46-equipment-faults-3.md" >}}).
3. **Identifying Block 49 in Fig. 8A1:** Across the five-block front-end diagram in **Fig. 8A1** (`46` = TR box, `47` = RF Attenuator, `48` = Klystron LO, `49` = Crystal Detector/Mixer in the AFC branch, `50` = Discriminator), **block 49 represents the crystal detector (the mixer)** {{< q "8-20C5" >}}.

## Analyzing Official Exam Schematic: Fig. 8C9

**Figure 8C9** illustrates a simplified crystal-diode RADAR mixer receiving continuous-wave local oscillator injection ($4{,}155\text{ MHz}$ CW) and incoming RF echoes ($4{,}095\text{ MHz}$), coupling its output through a **tuned $60\text{ MHz}$ IF transformer** to the IF strip:

- When a target echo arrives at $4{,}095\text{ MHz}$, it beats against the $4{,}155\text{ MHz}$ local oscillator inside the nonlinear crystal diode to produce a $60\text{ MHz}$ difference pulse that passes cleanly through the tuned IF output transformer.
- When *no* echoes are arriving, *only* the single continuous-wave local oscillator signal reaches the crystal diode. That produces steady rectified DC crystal current (roughly $1\text{–}3\text{ mA}$) and microwave LO energy, both of which the $60\text{ MHz}$ tuned transformer blocks. Without a second RF frequency to beat against the LO, no $60\text{ MHz}$ difference signal is generated.

Consequently, **in Fig. 8C9, when no echoes are present at the input, no output is developed** {{< q "8-20C1" >}}—neither $60\text{ MHz}$ CW nor leaked microwave LO frequency appears at the IF transformer secondary.

{{< diagram src="figures/element8/fig-8c9.png" caption="Official FCC Figure 8C9: Simplified crystal diode RADAR mixer schematic. When no incoming echo is received, no beat difference frequency is produced and zero IF output is developed (8-20C1)." >}}

{{< diagram src="diagrams/e8-kt20/radar-mixer-diodes-and-8a1.svg" caption="RADAR first-detector mixer (Fig. 8A1 Block 49) converting low-level echoes to IF (8-20C3, C5), paired with silicon crystal and PIN diode semiconductor devices (8-20C2, C4, C6)." >}}

## Quick Exam Checkpoints

- **No echo in Fig. 8C9:** A mixer requires *two* input frequencies to produce a difference IF; with no incoming echoes, **no output is developed** {{< q "8-20C1" >}}.
- **Conversion role and device:** The RF mixer **converts a low-level signal to a different frequency** {{< q "8-20C3" >}} during reception via a **crystal diode** {{< q "8-20C2" >}}.
- **Semiconductor pair:** Marine radar mixers use **both PIN diodes and silicon crystals** {{< q "8-20C4" >}} {{< q "8-20C6" >}}, rather than a single device type alone when the pair is listed.
- **Fig. 8A1 Block 49:** Block `49` represents the **crystal detector (the mixer)** {{< q "8-20C5" >}}.

{{< pool-quiz >}}
