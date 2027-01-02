---
title: "Filters and IF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 46
weight: 46
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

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

## Active Filter Specification and Why IF Strips Need Steep Skirts

Moving from stage roles to the filters inside those stages starts with specifying what each filter must pass. When designing an active audio filter around an op-amp—building on the gain-over-insertion-loss advantage noted in [Op Amps]({{< relref "/element-3/kt-30-op-amps.md" >}})—you begin by selecting its **bandpass characteristics** {{< q "3-46F4" >}} (center frequency, cutoffs, and width) before choosing resistor and capacitor values.

At IF frequencies, sharp adjacent-channel rejection demands steep transition skirts right outside the passband edge—a trade-off detailed across the full prototype comparison in [Filters]({{< relref "/element-3/kt-47-filters.md" >}}). Two classic design levers let engineers steepen those skirts beyond a flat Butterworth or basic constant-k response:
- **Chebyshev Ripple Trade-Off:** A Chebyshev response steepens its roll-off skirt for the same part count by allowing **passband ripple** {{< q "3-46F5" >}} (small uniform peaks and dips across the passband).
- **Near-Cutoff Rejection With m-Derived Sections:** When an unwanted signal sits **too close to cutoff** for a constant-k ladder filter to knock down, designers switch to an **m-derived filter** {{< q "3-46F6" >}}, which plants a resonant trap right beside the passband edge. *(The next chapter pairs these previews with Figure 3F16, Butterworth flatness, and constant-k far-out attenuation.)*

{{< diagram src="diagrams/e3-kt46/if-stages-and-filter-families.svg" caption="IF strip division of labor (1st IF selectivity vs. final IF gain) plus Chebyshev passband ripple and m-derived near-cutoff notch curves (3-46F1–3-46F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Final IF stage role | Provides bulk voltage gain to drive the detector | {{< q "3-46F1" >}} |
| Selecting an IF | Balances image rejection against selectivity | {{< q "3-46F2" >}} |
| First IF stage role | Establishes selectivity before strong signals distort | {{< q "3-46F3" >}} |
| Op-amp audio filter step | Select bandpass characteristics before part values | {{< q "3-46F4" >}} |
| Chebyshev filter trait | Allows ripple in the passband for steeper skirts | {{< q "3-46F5" >}} |
| When to use m-derived | Need extra attenuation too close to cutoff for constant-k | {{< q "3-46F6" >}} |

{{< pool-quiz >}}
