---
title: "Filters and IF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 46
weight: 46
status: "fact-checked"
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

A commercial superheterodyne receiver rarely relies on a single intermediate-frequency (IF) stage. Extending the mode-matched passbands introduced in [IF Amplifiers]({{< relref "/element-3/kt-45-if-amplifiers.md" >}}), receiver designers divide labor across the IF strip—placing sharp **selectivity** up front in the first IF stage before strong adjacent signals can overload downstream stages, then building clean **gain** in the final IF stage ahead of the detector. Selecting the intermediate frequency itself balances **image rejection** against **selectivity**, while shaping filter skirts depends on active op-amp stages and classic passive filter prototypes.

## Choosing an Intermediate Frequency and Dividing IF Stage Roles

### The IF Trade-Off: Image Rejection vs. Selectivity
When designing a superheterodyne receiver, choosing a high IF (such as 45 MHz) or a low IF (such as 455 kHz) involves competing constraints:
- **High IF for Image Rejection:** Because the image frequency sits $2 \times f_{\text{IF}}$ away from the desired station, a 45 MHz IF places the image 90 MHz away—easy for the RF front end to reject. However, building a narrow 2.4 kHz bandpass filter at 45 MHz demands an extreme fractional $Q$ factor ($Q = 45{,}000 / 2.4 = 18{,}750$), making tight adjacent-channel selectivity difficult and expensive.
- **Low IF for Selectivity:** At 455 kHz, compact ceramic or crystal filters achieve sharp adjacent-channel selectivity ($Q \approx 190$), *but* the image sits only 910 kHz away and is much harder to reject at VHF. High-grade marine and aviation receivers resolve this trade-off with **dual-conversion** or **triple-conversion** architectures: a high first IF (such as 45 MHz or 10.7 MHz) for strong image rejection, followed by a low second IF (such as 455 kHz) for tight selectivity.

For these reasons, the two key factors considered when selecting an intermediate frequency are **image rejection and selectivity** {{< q "3-46F2" >}}.

### First IF Stage vs. Final IF Stage
Once the IF is chosen, the front and back ends of the IF strip perform distinct primary roles:
- **First IF Amplifier Stage:** Sits directly behind the first mixer alongside the main roofing or channel filter to attenuate nearby adjacent-channel signals *before* they are amplified and drive later stages into distortion. The primary purpose of the first IF amplifier stage in a receiver is **selectivity** {{< q "3-46F3" >}}.
- **Final IF Amplifier Stage:** With unwanted adjacent signals already removed, the final IF stage amplifies the desired IF signal by tens of decibels so it drives the detector or FM limiter reliably. The primary purpose of the final IF amplifier stage in a receiver is **gain** {{< q "3-46F1" >}}.

## Active Op-Amp Audio Filters and Classic Filter Families

### Op-Amp Audio Filter Design Parameter
When designing an active audio filter around an operational amplifier—such as a 300–3,000 Hz communications voice filter or an 800 Hz CW peak filter—the designer must first specify the desired frequency-response shape (center frequency, cutoff points, and passband width) before selecting component values, taking advantage of the active signal gain noted in [Op Amps]({{< relref "/element-3/kt-30-op-amps.md" >}}). Accordingly, **bandpass characteristics** is the parameter that must be selected when designing an audio filter using an op-amp {{< q "3-46F4" >}}.

### Chebyshev Filters: Steeper Roll-Off in Exchange for Passband Ripple
Every filter design balances two competing goals: a flat passband (uniform gain across desired frequencies) versus a steep transition skirt dropping rapidly into the stopband past cutoff.
- A **Butterworth filter** prioritizes a *maximally flat* passband with zero ripple, accepting a more gradual transition skirt (examined further in [Filters]({{< relref "/element-3/kt-47-filters.md" >}})).
- A **Chebyshev filter** achieves a significantly **steeper roll-off skirt** for the same number of reactive components by trading away passband flatness. Specifically, the distinguishing feature of a Chebyshev filter is that it **allows ripple in the passband** {{< q "3-46F5" >}}—small uniform peaks and valleys (typically 0.1 dB to 1 dB) across the passband.

### Constant-k vs. m-Derived Filters: Adding a Near-Cutoff Trap
In classical passive LC ladder filter engineering:
- A **constant-k filter** (named because the product of its series and shunt element impedances equals a constant $k^2 = L/C$ at all frequencies) delivers strong attenuation *far* from the passband, but has a relatively gentle roll-off slope close to its cutoff frequency.
- An **m-derived filter** modifies a constant-k section by adding a resonant **trap** tuned just outside cutoff, creating a deep attenuation notch ("pole of attenuation") right beside the passband edge.

Consequently, it is more desirable to use an **m-derived filter** over a constant-k filter when you need more attenuation at a certain frequency that is **too close to the cut-off frequency** for a constant-k filter {{< q "3-46F6" >}}.

{{< diagram src="diagrams/e3-kt46/if-stages-and-filter-families.svg" caption="IF strip division of labor (1st IF selectivity vs. final IF gain) plus Chebyshev passband ripple and m-derived near-cutoff notch curves (3-46F1–3-46F6)." >}}

## Quick Exam Checkpoints

- **First IF vs. Final IF:** The first IF stage prioritizes **selectivity** to strip adjacent signals early, whereas the final IF stage prioritizes **gain** to drive the detector.
- **IF Selection Trade-Off:** Choosing an intermediate frequency always balances **image rejection** (favored by a high IF) against **selectivity** (favored by a low IF).
- **Chebyshev vs. Butterworth:** **Butterworth** maintains a *maximally flat* passband, whereas **Chebyshev** *allows ripple in the passband* in exchange for a steeper roll-off skirt.
- **m-Derived vs. Constant-k:** Select an **m-derived** filter when strong attenuation is needed at a frequency *too close to cutoff* for a constant-k section.

{{< pool-quiz >}}
