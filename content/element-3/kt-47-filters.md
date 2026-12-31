---
title: "Filters"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 47
weight: 47
status: "draft"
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

## Overview & Commercial Radio Context

Filters are the frequency sculptors of every radio transceiver. At the transmitter antenna jack, a **low-pass filter** passes the fundamental HF signal while blocking 2nd and 3rd harmonics; inside an SSB transceiver, a razor-sharp **crystal band-pass filter** carves out a single 2.1 kHz voice sideband; and in a multi-transmitter vessel or repeater rack, a **band-stop (notch) filter** carves a deep silence hole right on top of a co-located interfering transmitter. This Key Topic classifies the fundamental filter shapes (**Figure 3F16**), specifies SSB crystal filter bandwidth, and rounds out the mathematical contrast among **Butterworth**, **constant-k**, and **m-derived** filter topologies.

---

## The Basic Filter Groupings and Reading Figure 3F16

Every frequency-selective filter is categorized by which portion of the frequency spectrum it allows to pass cleanly (its **passband**) and which portion it blocks (its **stopband**).

At the highest classification level, **the three general groupings of filters are high-pass, low-pass, and band-pass** {{< q "3-47F3" >}} (with **band-stop / band-reject / notch** forming the fourth complementary shape, inverting a band-pass response):

1. **Low-Pass Filter:** Passes all frequencies *below* the cutoff frequency ($f_c$) and attenuates all frequencies *above* $f_c$. (High output on the left, sloping down to zero on the right.)
2. **High-Pass Filter:** Attenuates all frequencies *below* $f_c$ and passes all frequencies *above* $f_c$. (Zero on the left, rising to high output on the right.)
3. **Band-Pass Filter:** Passes only a defined window of frequencies *between* a lower and upper cutoff while rejecting both lower and higher frequencies. (A single bell/mesa peak in the middle.)
4. **Band-Stop (Band-Reject / Notch) Filter:** Passes *both* low and high frequencies while carving out a deep V-shaped valley that blocks a specific unwanted frequency band in the middle.

Inspecting the four response curves (`A`, `B`, `C`, `D`) plotted on frequency-vs-amplitude axes in official FCC **Figure 3F16** confirms that **A is a low-pass curve and D is a band-stop curve** {{< q "3-47F2" >}}.

{{< diagram src="figures/element3/fig-3f16.png" caption="Official FCC Figure 3F16: Idealized filter frequency-response curves (A = Low-Pass, B = High-Pass, C = Band-Pass, D = Band-Stop) referenced by 3-47F2." >}}

---

## Crystal Band-Pass Filters for SSB Phone

Human voice communication carries almost all its intelligibility between roughly $300\text{ Hz}$ and $2{,}400\text{–}2{,}700\text{ Hz}$—a span of about $2.1\text{ kHz}$ to $2.4\text{ kHz}$. In a single-sideband (SSB) transceiver, quartz crystal ladder or lattice filters achieve ultra-steep skirts that pass just one voice sideband while crushing both the residual carrier and the unwanted opposite sideband by 50–70 dB.

Among standard IF filter widths (`500 Hz` for CW, `2.1 kHz` for tight SSB voice, `5 kHz` for narrow AM, and `15 kHz` for wideband FM), **a `2.1 kHz` crystal band-pass filter** is a strong fit for single-sideband voice service {{< q "3-47F1" >}}. *(Many commercial HF marine/amateur transceivers offer both a 2.4 kHz standard SSB filter and a tighter 2.1 kHz or 1.8 kHz SSB filter for slicing through heavy adjacent-channel QRM!)*

---

## Comparing Butterworth, Constant-k, and m-Derived Filters

Key Topic 47 finishes the exact textbook definitions of the three classic filter prototypes you began in Key Topic 46:

1. **Butterworth Filter (Maximally Flat Passband):**
   Engineered mathematically so that its passband response has zero ripples—staying as smooth and level as possible right up to the $-3\text{ dB}$ cutoff knee before rolling off monotonically. Formally, **the distinguishing feature of a Butterworth filter is that it has a maximally flat response over its passband** {{< q "3-47F6" >}}.

2. **Constant-k Filter (Strong Far-Out Attenuation):**
   A classic LC ladder filter (T-section or Pi-section) in which the product of its series and shunt impedances remains constant across all frequencies ($Z_1 \cdot Z_2 = k^2$). While its initial slope right outside cutoff is gradual, its attenuation keeps climbing relentlessly as frequency moves further away from the passband. Accordingly, **an advantage of a constant-k filter is that it has high attenuation of signals at frequencies far removed from the pass band** {{< q "3-47F5" >}}.

3. **m-Derived Filter (Sharp Trap Close to Cutoff):**
   Built by tuning an auxiliary resonant branch (characterized by a design parameter $m$ between $0$ and $1$) inside a constant-k section to place a sharp resonant **trap** right near the cutoff edge. Formally, **an m-derived filter is a filter that uses a trap to attenuate undesired frequencies too near cutoff for a constant-k filter** {{< q "3-47F4" >}}. *(Note: Because an m-derived filter's attenuation rebounds slightly *far* past its trap notch, classic radio engineers often cascade an **m-derived** section for a razor-steep cliff near cutoff with a **constant-k** section for deep stopband attenuation far away!)*

{{< diagram src="diagrams/e3-kt47/butterworth-constantk-mderived.svg" caption="Side-by-side comparison of Butterworth (maximally flat), Constant-k (deep far-out attenuation), and m-derived (sharp near-cutoff notch) filters (3-47F4–3-47F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Filter Family Memory Anchor:**
  - **Butterworth (`3-47F6`):** **Maximally flat** response over passband (smooth as butter!).
  - **Chebyshev (`3-46F5`):** Allows **ripple** in passband.
  - **Constant-k (`3-47F5`):** High attenuation **far removed** from passband (and $Z_{\text{series}} \times Z_{\text{shunt}} = \text{constant}$—watch out for that distractor appearing inside the Butterworth and m-derived questions!).
  - **m-Derived (`3-47F4`):** Uses a **trap** to knock out frequencies **too near cutoff** for a constant-k filter (never pick *"schematic shape is the letter M"*!).
- **SSB Filter Widths (`3-45F3` vs. `3-47F1`):** Both **2.4 kHz** (KT 45) and **2.1 kHz** (KT 47) are classic SSB voice passbands—500 Hz is for CW, 5–10 kHz is for AM, and 15 kHz is for wideband FM.

{{< pool-quiz >}}
