---
title: "Frequency Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 57
weight: 57
status: "draft"
summary: "Direct FM generation, modulation index versus deviation ratio, and worked FM deviation-ratio calculations."
questions:
  - "3-57H1"
  - "3-57H2"
  - "3-57H3"
  - "3-57H4"
  - "3-57H5"
  - "3-57H6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

When an FCC inspector or marine service technician aligns a commercial VHF FM transmitter on a service monitor, two closely related dimensionless ratios quantify how widely the carrier swings relative to the audio voice signal: **modulation index** (calculated for *any* instantaneous test tone and deviation) and **deviation ratio** (the worst-case design specification calculated strictly from *maximum* carrier deviation and *maximum* audio modulating frequency). Alongside those two definitions and calculations, this Key Topic highlights the cleanest physical method for generating a direct FM-phone signal inside a transmitter.

---

## Modulation Index vs. Deviation Ratio: Spot the Exact Difference!

Students frequently mix up these two twin formulas because their algebraic structure looks identical—the sole difference is the word **"maximum"**:

1. **Modulation Index ($m_f$):**
   Applies to *any* specific modulating audio frequency ($f_m$) and whatever carrier frequency deviation ($\Delta f$) it produces at that instant:
   $$m_f = \frac{\Delta f}{f_m}$$
   Formally, **modulation index means the ratio between the deviation of a frequency modulated signal and the modulating frequency** {{< q "3-57H5" >}}. *(Notice Choice D in `3-57H5` sneaks in the word "maximum"—that's the definition of **deviation ratio**, NOT general modulation index!)*

2. **Deviation Ratio ($D$):**
   A single fixed transmitter specification computed using the **maximum** rated carrier frequency deviation ($\Delta f_{\max}$) divided by the **highest (maximum)** audio modulating frequency ($f_{m(\max)}$) the transmitter's audio passband accepts:
   $$D = \frac{\Delta f_{\max}}{f_{m(\max)}}$$
   Check both official phrasing variants:
   - **The deviation ratio is the ratio of the maximum carrier frequency deviation to the highest audio modulating frequency** {{< q "3-57H1" >}}.
   - **In an FM-phone signal, the term for the maximum deviation from the carrier frequency divided by the maximum audio modulating frequency is the deviation ratio** {{< q "3-57H6" >}}.

### Worked Exam Deviation-Ratio Calculations

1. **Standard Wideband VHF Marine / Land-Mobile FM (`3-57H2`):**
   Maximum frequency deviation $\Delta f_{\max} = \pm 5\text{ kHz}$; maximum modulation rate $f_{m(\max)} = 3\text{ kHz}$:
   $$D = \frac{5\text{ kHz}}{3\text{ kHz}} = 1.6667 \approx \mathbf{1.66}$$ {{< q "3-57H2" >}}

2. **Wider-Deviation Commercial FM System (`3-57H3`):**
   Maximum frequency swing $\Delta f_{\max} = \pm 7.5\text{ kHz}$; maximum modulation rate $f_{m(\max)} = 3.5\text{ kHz}$:
   $$D = \frac{7.5\text{ kHz}}{3.5\text{ kHz}} = 2.1429 \approx \mathbf{2.14}$$ {{< q "3-57H3" >}}

*(Quick sanity check on both calculations: Deviation is ALWAYS larger than audio rate in wideband FM voice, so the ratio MUST be greater than $1.0$! That immediately eliminates inverted distractors like `0.6` and `0.47`!)*

---

## Generating an FM-Phone Signal Directly

Contrast how AM, SSB, and FM signals are born inside a transmitter:
- Modulating the DC supply voltage to a Class C final amplifier varies its *amplitude* (creating high-level **AM / DSB**, NOT FM!).
- Feeding audio and RF into a balanced modulator cancels the carrier to create **DSB-SC / SSB** (NOT FM!).
- To vary the *frequency* of an RF carrier smoothly in step with your microphone audio, you modulate the frequency-determining oscillator itself—for example, applying the audio voltage across a varactor diode or reactance modulator right inside the VCO/oscillator tank!

Therefore, **an FM-phone signal can be produced in a transmitter by feeding the audio directly to the oscillator** {{< q "3-57H4" >}}. *(Then the constant-amplitude FM carrier passes safely through efficient nonlinear Class C frequency multipliers and power amplifiers without distortion!)*

{{< diagram src="diagrams/e3-kt57/fm-deviation-ratio-and-direct-fm.svg" caption="Direct FM generation block diagram and modulation index versus deviation ratio with worked examples (3-57H1–3-57H6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Spotting "Maximum" in `3-57H5` vs. `3-57H1`/`3-57H6`:**
  - *No* "maximum" $\rightarrow$ **Modulation index** (`3-57H5`).
  - **Maximum** deviation $\div$ **maximum/highest** audio frequency $\rightarrow$ **Deviation ratio** (`3-57H1`, `3-57H6`).
- **Don't Invert the Fraction (`3-57H2`, `3-57H3`):** Always put **Carrier Deviation on TOP** and **Audio Modulation Rate on BOTTOM**: $5/3 = \mathbf{1.66}$ (not $3/5 = 0.6$); $7.5/3.5 = \mathbf{2.14}$ (not $3.5/7.5 = 0.47$).

{{< pool-quiz >}}
