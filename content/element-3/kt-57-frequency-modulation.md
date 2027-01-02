---
title: "Frequency Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 57
weight: 57
status: "fact-checked"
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

Two closely related dimensionless ratios govern how widely a commercial VHF FM transmitter swings relative to its modulating audio: **modulation index** (introduced alongside Carson's bandwidth rule in [Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}})) and **deviation ratio** (the transmitter's worst-case design specification). Distinguishing these two ratios—and understanding how direct FM is generated at the oscillator—connects transmitter alignment directly to receiver stages such as the [frequency discriminator]({{< relref "/element-3/kt-48-detectors.md" >}}) and [de-emphasis network]({{< relref "/element-3/kt-49-audio-squelch-circuits.md" >}}).

## Modulation Index vs. Deviation Ratio

These two ratios share the same algebraic form, differing only in whether the values represent an instantaneous tone or maximum transmitter limits:

1. **Modulation Index ($m_f$):**
   Applies to *any* specific modulating audio frequency ($f_m$) and whatever carrier frequency deviation ($\Delta f$) it produces at that instant:
   $$m_f = \frac{\Delta f}{f_m}$$
   Formally, **modulation index** is the ratio between the deviation of a frequency-modulated signal and the modulating frequency {{< q "3-57H5" >}}. Unlike deviation ratio, modulation index does not specify maximum system limits—it evaluates any operating tone and deviation.

2. **Deviation Ratio ($D$):**
   A single fixed transmitter specification computed using the **maximum** rated carrier frequency deviation ($\Delta f_{\max}$) divided by the **highest (maximum)** audio modulating frequency ($f_{m(\max)}$) the transmitter's audio passband accepts:
   $$D = \frac{\Delta f_{\max}}{f_{m(\max)}}$$
   In transmitter design ratings, the **deviation ratio** is defined as the ratio of maximum carrier frequency deviation to the highest audio modulating frequency {{< q "3-57H1" >}}. Stated equivalently for an FM-phone signal, dividing the peak rated deviation from the carrier frequency by the upper audio modulating frequency limit yields the **deviation ratio** {{< q "3-57H6" >}}.

### Worked Deviation-Ratio Calculations

1. **Standard Wideband VHF Marine / Land-Mobile FM:**
   With a maximum frequency deviation $\Delta f_{\max} = \pm 5\text{ kHz}$ and a maximum modulation rate $f_{m(\max)} = 3\text{ kHz}$:
   $$D = \frac{5\text{ kHz}}{3\text{ kHz}} = 1.6667 \approx \mathbf{1.66}$$ {{< q "3-57H2" >}}

2. **Wider-Deviation Commercial FM System:**
   With a maximum frequency swing $\Delta f_{\max} = \pm 7.5\text{ kHz}$ and a maximum modulation rate $f_{m(\max)} = 3.5\text{ kHz}$:
   $$D = \frac{7.5\text{ kHz}}{3.5\text{ kHz}} = 2.1429 \approx \mathbf{2.14}$$ {{< q "3-57H3" >}}

In wideband FM voice systems, peak carrier deviation exceeds the maximum audio modulation rate, so the deviation ratio is greater than $1.0$ rather than an inverted fraction such as $0.6$ or $0.47$.

## Generating an FM-Phone Signal Directly

Different transmitter architectures impress voice onto a carrier in fundamentally different ways:
- Varying the DC supply voltage to a Class C final amplifier changes its *amplitude*, producing high-level double-sideband AM rather than FM.
- Combining audio and RF in a balanced modulator cancels the carrier to generate double-sideband suppressed-carrier (DSB-SC) or SSB rather than FM.
- Varying the *frequency* of an RF carrier smoothly in step with microphone audio requires modulating the frequency-determining oscillator itself—for example, applying audio voltage across a varactor diode or reactance modulator inside a VCO tank circuit.

An FM-phone signal is produced directly in a transmitter by feeding the audio signal to the oscillator {{< q "3-57H4" >}}. Because the resulting FM carrier maintains constant amplitude, it can pass through efficient nonlinear Class C frequency multipliers and power amplifiers without distortion.

{{< diagram src="diagrams/e3-kt57/fm-deviation-ratio-and-direct-fm.svg" caption="Direct FM generation block diagram and modulation index versus deviation ratio with worked examples (3-57H1–3-57H6)." >}}

## Quick Exam Checkpoints

- **Modulation Index vs. Deviation Ratio:** **Modulation index** compares any FM deviation to its modulating frequency; **deviation ratio** divides **maximum** carrier deviation by the **maximum** (highest) audio modulating frequency.
- **Fraction Order:** Keep carrier deviation in the numerator and audio modulating frequency in the denominator: $5/3 \approx \mathbf{1.66}$ and $7.5/3.5 \approx \mathbf{2.14}$.
- **Direct FM Generation:** Feed modulating audio directly to the **oscillator** (whereas modulating the Class C supply voltage produces AM, and a balanced modulator produces DSB/SSB).

{{< pool-quiz >}}
