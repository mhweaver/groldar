---
title: "Filters"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 47
weight: 47
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain passive & crystal RF filter theory)"
---

Frequency-selective filters shape the spectrum throughout every radio transceiver. At a transmitter output, a **low-pass filter** passes the fundamental signal while blocking second and third harmonics; inside an SSB transceiver, a narrow **crystal band-pass filter** isolates a single voice sideband; and in a multi-transmitter installation, a **band-stop (notch) filter** attenuates a co-located interfering signal. Drawing on the resonant behavior of [R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}}), this chapter classifies the fundamental filter response curves (**Figure 3F16**), specifies SSB crystal filter bandwidth, and completes the comparison among **Butterworth**, **constant-k**, and **m-derived** topologies introduced in [Filters and IF Amplifiers]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}}).

## Basic Filter Groupings and Figure 3F16

Every frequency-selective filter is classified by which portion of the frequency spectrum it passes (its **passband**) and which portion it attenuates (its **stopband**). At the broadest classification level, the three general groupings of filters are **high-pass, low-pass, and band-pass** {{< q "3-47F3" >}}, with **band-stop** (band-reject or notch) forming the inverse complement to band-pass:

1. **Low-Pass Filter:** Passes frequencies *below* the cutoff frequency ($f_c$) and attenuates frequencies *above* $f_c$ (high output on the left, sloping downward to the right).
2. **High-Pass Filter:** Attenuates frequencies *below* $f_c$ and passes frequencies *above* $f_c$ (near zero on the left, rising to high output on the right).
3. **Band-Pass Filter:** Passes only a defined window of frequencies *between* a lower and upper cutoff while rejecting both lower and higher frequencies.
4. **Band-Stop (Band-Reject / Notch) Filter:** Passes *both* low and high frequencies while forming a deep valley that blocks a specific band in the middle.

Inspecting the four response curves (`A`, `B`, `C`, `D`) plotted on frequency-versus-amplitude axes in official FCC **Figure 3F16** shows that **curve A is a low-pass response and curve D is a band-stop response** {{< q "3-47F2" >}}.

{{< diagram src="figures/element3/fig-3f16.png" caption="Official FCC Figure 3F16: Idealized filter frequency-response curves (A = Low-Pass, B = Band-Pass, C = High-Pass, D = Band-Stop) referenced by 3-47F2." >}}

## Crystal Band-Pass Filters for SSB Phone

Human speech carries most of its intelligibility between roughly $300\text{ Hz}$ and $2{,}400\text{–}2{,}700\text{ Hz}$—a span of about $2.1\text{ kHz}$ to $2.4\text{ kHz}$. In a single-sideband (SSB) transceiver, quartz crystal ladder or lattice filters achieve steep transition skirts that pass one voice sideband while suppressing both the residual carrier and the opposite sideband by 50–70 dB.

Among standard IF filter widths (`500 Hz` for CW, `2.1 kHz` for tight SSB voice, `5 kHz` for narrow AM, and `15 kHz` for wideband FM), a **`2.1 kHz` crystal band-pass filter** is well suited for single-sideband voice service {{< q "3-47F1" >}}. Many commercial HF marine and amateur transceivers provide both a standard $2.4\text{ kHz}$ SSB filter and a narrower $2.1\text{ kHz}$ or $1.8\text{ kHz}$ filter for rejecting heavy adjacent-channel interference.

## Comparing Butterworth, Constant-k, and m-Derived Filters

These three classic passive and active filter prototypes exhibit distinct passband and stopband trade-offs:

1. **Butterworth Filter (Maximally Flat Passband):**
   Engineered mathematically so its passband response has zero ripple, staying smooth and level up to the $-3\text{ dB}$ cutoff knee before rolling off monotonically. The distinguishing feature of a Butterworth filter is that it has a **maximally flat response over its passband** {{< q "3-47F6" >}}.
2. **Constant-k Filter (Strong Far-Out Attenuation):**
   A classic LC ladder filter (T-section or Pi-section) in which the product of its series and shunt impedances remains constant across all frequencies ($Z_1 \cdot Z_2 = k^2$). Although its initial roll-off right outside cutoff is gradual, attenuation increases steadily at frequencies well beyond cutoff. Accordingly, an advantage of a constant-k filter is **high attenuation of signals at frequencies far removed from the passband** {{< q "3-47F5" >}}.
3. **m-Derived Filter (Sharp Trap Close to Cutoff):**
   Built by tuning an auxiliary resonant branch (parameterized by $m$ between $0$ and $1$) inside a constant-k section to place a sharp resonant **trap** just outside the cutoff edge. Formally, an m-derived filter **uses a trap to attenuate undesired frequencies too near cutoff for a constant-k filter** {{< q "3-47F4" >}}. Because attenuation rebounds slightly far beyond the trap notch, radio engineers often cascade an m-derived section for a steep cliff near cutoff with a constant-k section for deep far-out stopband rejection.

{{< diagram src="diagrams/e3-kt47/butterworth-constantk-mderived.svg" caption="Side-by-side comparison of Butterworth (maximally flat), Constant-k (deep far-out attenuation), and m-derived (sharp near-cutoff notch) filters (3-47F4–3-47F6)." >}}

## Quick Exam Checkpoints

- **Filter Groupings & Figure 3F16:** The three general filter groupings are **high-pass, low-pass, and band-pass**; in Figure 3F16, curve **A** is low-pass and curve **D** is band-stop.
- **Butterworth vs. Chebyshev:** **Butterworth** provides a *maximally flat* passband response, whereas **Chebyshev** allows *passband ripple* for a steeper transition skirt.
- **Constant-k vs. m-Derived:** A **constant-k** filter achieves high attenuation *far removed* from the passband (with $Z_{\text{series}} \times Z_{\text{shunt}} = k^2$), while an **m-derived** filter adds a resonant *trap* to reject frequencies *too near cutoff* for a constant-k section.
- **SSB Crystal Filter Width:** Both **2.1 kHz** and **2.4 kHz** serve SSB voice service, compared with 500 Hz for CW, 5–10 kHz for AM, and 15 kHz for wideband FM.

{{< pool-quiz >}}
