---
title: "Frequency Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 57
weight: 57
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Two closely related dimensionless ratios govern how widely a commercial VHF FM transmitter swings relative to its modulating audio: **modulation index** ($m_f = \Delta f / f_m$, introduced alongside Carson's bandwidth rule in [Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}})) and **deviation ratio** (the transmitter's worst-case design specification). Distinguishing those two ratios—and seeing how direct FM is generated at the oscillator—connects transmitter alignment straight to receiver stages such as the [frequency discriminator]({{< relref "/element-3/kt-48-detectors.md" >}}) and [de-emphasis network]({{< relref "/element-3/kt-49-audio-squelch-circuits.md" >}}).

## Modulation Index vs. Deviation Ratio

Both ratios share the same algebraic form, differing only in whether the inputs are an instantaneous tone or the transmitter's rated limits:

1. **Modulation Index ($m_f$):**
   Recalling from [Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}}) that $m_f = \Delta f / f_m$, this ratio applies to *any* specific modulating tone ($f_m$) and whatever carrier deviation ($\Delta f$) it produces—measuring operating swing rather than fixed system limits {{< q "3-57H5" >}}.

2. **Deviation Ratio ($D$):**
   A single fixed transmitter specification using the **maximum** rated carrier frequency deviation ($\Delta f_{\max}$) divided by the **highest** audio modulating frequency ($f_{m(\max)}$) the transmitter's audio passband accepts:
   $$D = \frac{\Delta f_{\max}}{f_{m(\max)}}$$
   In FM design specifications, dividing maximum carrier deviation by the highest audio modulating frequency yields the deviation ratio {{< q "3-57H1" >}}—equivalently stated for an FM-phone signal as the ratio of peak rated carrier deviation to the upper audio modulating frequency limit {{< q "3-57H6" >}}.

### Worked Deviation-Ratio Calculations

1. **Standard Wideband VHF Marine / Land-Mobile FM:**
   With a maximum frequency deviation $\Delta f_{\max} = \pm 5\text{ kHz}$ and a maximum modulation rate $f_{m(\max)} = 3\text{ kHz}$:
   $$D = \frac{5\text{ kHz}}{3\text{ kHz}} = 1.6667 \quad (\text{pool truncates to } \mathbf{1.66}\text{; rounds to } 1.67)$$ {{< q "3-57H2" >}}

2. **Wider-Deviation Commercial FM System:**
   With a maximum frequency swing $\Delta f_{\max} = \pm 7.5\text{ kHz}$ and a maximum modulation rate $f_{m(\max)} = 3.5\text{ kHz}$:
   $$D = \frac{7.5\text{ kHz}}{3.5\text{ kHz}} = 2.1429 \approx \mathbf{2.14}$$ {{< q "3-57H3" >}}

In wideband FM voice systems, peak carrier deviation exceeds the maximum audio modulation rate, so the deviation ratio always sits above $1.0$.

## Generating an FM-Phone Signal Directly

Different transmitter architectures impress voice onto a carrier in fundamentally different ways. Varying the DC supply voltage to a Class C final amplifier changes its *amplitude*, producing high-level double-sideband AM rather than FM, while combining audio and RF in a balanced modulator cancels the carrier to generate DSB-SC or SSB. Shifting the *frequency* of an RF carrier smoothly in step with microphone audio requires acting on the frequency-determining oscillator itself—for example, applying audio voltage across a varactor diode or reactance modulator inside a VCO tank circuit.

An FM-phone signal is therefore produced directly by feeding the audio signal to the oscillator {{< q "3-57H4" >}}. Because the resulting FM carrier maintains constant amplitude, it passes through efficient nonlinear Class C frequency multipliers and power amplifiers without distortion.

{{< diagram src="diagrams/e3-kt57/fm-deviation-ratio-and-direct-fm.svg" caption="Direct FM generation block diagram and modulation index versus deviation ratio with worked examples (3-57H1–3-57H6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Deviation ratio definition | Max carrier deviation ÷ highest audio modulating frequency | {{< q "3-57H1" >}}, {{< q "3-57H6" >}} |
| Wideband VHF FM ($5 / 3$) | Deviation in numerator: $5\text{ kHz} / 3\text{ kHz} \approx 1.66$ | {{< q "3-57H2" >}} |
| Commercial FM ($7.5 / 3.5$) | Deviation in numerator: $7.5\text{ kHz} / 3.5\text{ kHz} \approx 2.14$ | {{< q "3-57H3" >}} |
| Direct FM generation | Feed modulating audio directly to the oscillator | {{< q "3-57H4" >}} |
| Modulation index definition | Any operating FM deviation ÷ its modulating frequency | {{< q "3-57H5" >}} |

{{< pool-quiz >}}
