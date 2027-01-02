---
title: "Filters"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 47
weight: 47
status: "ai-reviewed"
summary: "Low-pass, high-pass, band-pass, and band-stop curves (Figure 3F16) plus Butterworth, Constant-k, and m-derived filters."
questions:
  - "3-47F1"
  - "3-47F2"
  - "3-47F3"
  - "3-47F4"
  - "3-47F5"
  - "3-47F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Frequency-selective filters shape the spectrum throughout every radio transceiver. At a transmitter output, a **low-pass filter** passes the fundamental signal while blocking second and third harmonics; inside an SSB transceiver, a narrow **crystal band-pass filter** isolates a single voice sideband; and in a multi-transmitter installation, a **band-stop (notch) filter** attenuates a co-located interfering signal. Drawing on the resonant behavior of [R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}}), this chapter classifies the fundamental filter response curves (**Figure 3F16**), specifies SSB crystal filter bandwidth, and completes the comparison among **Butterworth**, **constant-k**, and **m-derived** topologies introduced in [Filters and IF Amplifiers]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}}).

## Basic Filter Groupings and Figure 3F16

Every frequency-selective filter is classified by which portion of the frequency spectrum it passes (its **passband**) and which portion it attenuates (its **stopband**). At the broadest classification level, the three general groupings of filters are **high-pass, low-pass, and band-pass** {{< q "3-47F3" >}}, with **band-stop** (band-reject or notch) forming the inverse complement to band-pass:

1. **Low-Pass Filter:** Passes frequencies *below* the cutoff frequency ($f_c$) and attenuates frequencies *above* $f_c$ (high output on the left, sloping downward to the right).
2. **High-Pass Filter:** Attenuates frequencies *below* $f_c$ and passes frequencies *above* $f_c$ (near zero on the left, rising to high output on the right).
3. **Band-Pass Filter:** Passes only a defined window of frequencies *between* a lower and upper cutoff while rejecting both lower and higher frequencies.
4. **Band-Stop (Band-Reject / Notch) Filter:** Passes *both* low and high frequencies while forming a deep valley that blocks a specific band in the middle.

Inspecting the four response curves (`A`, `B`, `C`, `D`) plotted on frequency-versus-amplitude axes in official FCC **Figure 3F16** shows curve **A** as **low-pass** and curve **D** as **band-stop** {{< q "3-47F2" >}}.

{{< diagram src="figures/element3/fig-3f16.png" caption="Official FCC Figure 3F16: Idealized filter frequency-response curves (A = Low-Pass, B = Band-Pass, C = High-Pass, D = Band-Stop) referenced by 3-47F2." >}}

## Crystal Band-Pass Filters for SSB Phone

Human speech carries most of its intelligibility between roughly $300\text{ Hz}$ and $2{,}400\text{–}2{,}700\text{ Hz}$—a span of about $2.1\text{ kHz}$ to $2.4\text{ kHz}$. In a single-sideband (SSB) transceiver, quartz crystal ladder or lattice filters achieve steep transition skirts that pass one voice sideband while suppressing both the residual carrier and the opposite sideband by 50–70 dB.

Among standard IF filter widths (`500 Hz` for CW, `2.1 kHz` for tight SSB voice, `5 kHz` for narrow AM, and `15 kHz` for wideband FM), a **`2.1 kHz` crystal band-pass filter** is well suited for single-sideband voice service {{< q "3-47F1" >}}. Many commercial HF marine and amateur transceivers provide both a standard $2.4\text{ kHz}$ SSB filter and a narrower $2.1\text{ kHz}$ or $1.8\text{ kHz}$ filter for rejecting heavy adjacent-channel interference.

## Comparing Butterworth, Constant-k, and m-Derived Filters

Expanding on the steep-skirt preview in [Filters and IF Amplifiers]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}}) (where Chebyshev traded ripple for steeper roll-off), these three classic prototypes complete the passband-versus-stopband picture:

1. **Butterworth Filter (Maximally Flat Passband):** Engineered mathematically for zero passband ripple, staying smooth and level up to the $-3\text{ dB}$ cutoff knee before rolling off monotonically—defined by its **maximally flat** passband response {{< q "3-47F6" >}}.
2. **Constant-k Filter (Strong Far-Out Attenuation):** A classic LC ladder filter (T-section or Pi-section) keeping $Z_1 \cdot Z_2 = k^2$ across all frequencies. Its roll-off right outside cutoff is gradual, yet it excels at **high attenuation** at frequencies **far removed from the passband** {{< q "3-47F5" >}}.
3. **m-Derived Filter (Sharp Trap Close to Cutoff):** Adds an auxiliary resonant branch (parameterized by $m$ between $0$ and $1$) to a constant-k section, planting a **trap** that attenuates undesired frequencies **too near cutoff** for a constant-k section {{< q "3-47F4" >}}. Because attenuation rebounds slightly far past the notch, radio engineers often cascade an m-derived section with a constant-k section for deep rejection both close to cutoff and far out.

{{< diagram src="diagrams/e3-kt47/butterworth-constantk-mderived.svg" caption="Side-by-side comparison of Butterworth (maximally flat), Constant-k (deep far-out attenuation), and m-derived (sharp near-cutoff notch) filters (3-47F4–3-47F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Three general groupings | High-pass, low-pass, and band-pass | {{< q "3-47F3" >}} |
| Figure 3F16 curves | Curve `A` = low-pass; curve `D` = band-stop | {{< q "3-47F2" >}} |
| SSB crystal filter width | `2.1 kHz` band-pass filter suits SSB voice | {{< q "3-47F1" >}} |
| Butterworth response | Maximally flat over the passband (no ripple) | {{< q "3-47F6" >}} |
| Constant-k advantage | High attenuation far removed from passband | {{< q "3-47F5" >}} |
| m-Derived advantage | Uses a trap for frequencies too near cutoff | {{< q "3-47F4" >}} |

{{< pool-quiz >}}
