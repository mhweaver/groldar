---
title: "Filters and IF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 46
weight: 46
status: "draft"
summary: "IF stage roles (1st IF selectivity vs. final IF gain), IF trade-offs, Chebyshev passband ripple, and m-derived notches."
questions:
  - "3-46F1"
  - "3-46F2"
  - "3-46F3"
  - "3-46F4"
  - "3-46F5"
  - "3-46F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain superheterodyne IF architecture & filter network theory)"
---

## Overview & Commercial Radio Context

A commercial superheterodyne receiver rarely relies on a single IF stage. Instead, engineers design the IF strip with a deliberate division of labor—placing sharp **selectivity** up front in the first IF stage before strong adjacent signals can overload downstream amplifiers, then building massive **gain** cleanly in the final IF stage right ahead of the detector. Selecting the intermediate frequency itself involves a classic engineering trade-off between **image rejection** and **selectivity**. Meanwhile, shaping filter skirts relies on specialized mathematical filter prototypes: **Butterworth**, **Chebyshev**, **constant-k**, and **m-derived** filters, plus active **op-amp audio filters**.

---

## Choosing an Intermediate Frequency (IF) & Dividing IF Stage Roles

### The Great IF Trade-Off: Image Rejection vs. Selectivity
When designing a radio from scratch, should you choose a **high** IF (say 45 MHz) or a **low** IF (say 455 kHz)?
- **High IF → Superior Image Rejection:** Remember the image sits $2 \times f_{\text{IF}}$ away from the desired station! At a 45 MHz IF, the image is a massive 90 MHz away—effortless for the RF front end to reject! However, building a razor-narrow 2.4 kHz bandpass filter at 45 MHz requires an extreme fractional Q factor ($Q = 45{,}000 / 2.4 = 18{,}750$), making tight adjacent-channel selectivity difficult and expensive.
- **Low IF → Superior Selectivity:** At 455 kHz, inexpensive ceramic or crystal filters achieve razor-sharp adjacent-channel selectivity ($Q \approx 190$), *but* the image sits only 910 kHz away—harder to reject at VHF! *(That exact trade-off is why high-grade marine/aviation receivers use **dual-conversion** or **triple-conversion**: a high 1st IF like 45 MHz or 10.7 MHz for bulletproof image rejection, followed by a low 2nd IF like 455 kHz for razor-sharp selectivity!)*

Therefore, **the two key factors that should be considered when selecting an intermediate frequency are image rejection and selectivity** {{< q "3-46F2" >}}.

### First IF Stage vs. Final IF Stage
Once the IF is chosen, the front and back of the IF strip have distinct primary jobs:
- **First IF Amplifier Stage:** Sits directly behind the first mixer alongside the main roofing/channel filter to strip off nearby adjacent-channel signals *immediately* before they get amplified and cause distortion. Thus, **the primary purpose of the first IF amplifier stage in a receiver is selectivity** {{< q "3-46F3" >}}.
- **Final IF Amplifier Stage:** Now that unwanted adjacent stations have already been filtered out, the final IF stage boosts the clean desired IF signal by tens of decibels so it drives the detector/discriminator (or FM limiter) strongly and reliably. Thus, **the primary purpose of the final IF amplifier stage in a receiver is gain** {{< q "3-46F1" >}}.

---

## Designing Active Op-Amp Audio Filters & Classic Filter Families

### Op-Amp Audio Filter Design Parameter
When designing an active audio filter around an operational amplifier (such as a 300–3,000 Hz communications voice filter or an 800 Hz CW peak filter), the first specification you must define before picking R and C values is its frequency response shape—center frequency, cutoff points, and passband width. Formally, **bandpass characteristics is the parameter that must be selected when designing an audio filter using an op-amp** {{< q "3-46F4" >}}.

### Chebyshev Filters — Steeper Roll-Off in Exchange for Passband Ripple
Every filter design balances two competing desires: a perfectly flat passband (equal gain across all desired frequencies) versus a vertical "brick-wall" cliff dropping sharply into the stopband right past cutoff.
- A **Butterworth filter** prioritizes a *maximally flat* passband (zero ripple), accepting a more gradual transition skirt (covered in Key Topic 47).
- A **Chebyshev filter** achieves a significantly **steeper roll-off skirt** for the same number of inductors/capacitors by mathematically trading away passband flatness! Specifically, **the distinguishing feature of a Chebyshev filter is that it allows ripple in the passband** {{< q "3-46F5" >}} (small uniform peaks and valleys—typically 0.1 dB to 1 dB—rippling across the passband).

### Constant-k vs. m-Derived Filters — Adding a Sharp Stopband Trap
In classical passive LC ladder filter engineering:
- A **constant-k filter** (named because the product of its series and shunt element impedances equals a constant $k^2 = L/C$ at all frequencies) delivers strong attenuation *far* away from the passband, but has a relatively gentle roll-off slope right near its cutoff frequency.
- An **m-derived filter** modifies a constant-k section by adding a resonant **trap** tuned to a specific frequency just outside cutoff—creating a deep, needle-sharp attenuation notch ("pole of attenuation") right beside the passband edge!

Therefore, **it is more desirable to use an m-derived filter over a constant-k filter when you need more attenuation at a certain frequency that is too close to the cut-off frequency for a constant-k filter** {{< q "3-46F6" >}}.

{{< diagram src="diagrams/e3-kt46/if-stages-and-filter-families.svg" caption="IF strip division of labor (1st IF selectivity vs. final IF gain) plus Chebyshev passband ripple and m-derived near-cutoff notch curves (3-46F1–3-46F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **1st IF vs. Final IF (`3-46F3` vs. `3-46F1`):** Remember the exact order: **First IF = Selectivity** (strip junk out early!); **Final IF = Gain** (pump up the clean signal for the detector!).
- **Chebyshev vs. Butterworth (`3-46F5` vs. `3-47F6`):**
  - **Butterworth** = **maximally flat** passband (remember: smooth like **Butter**!).
  - **Chebyshev** = **allows ripple in the passband** (in exchange for steeper skirts!).
- **m-Derived vs. Constant-k (`3-46F6`):** Choose **m-derived** whenever you need extra attenuation at a specific frequency **too close to cutoff** for a constant-k filter.

{{< pool-quiz >}}
