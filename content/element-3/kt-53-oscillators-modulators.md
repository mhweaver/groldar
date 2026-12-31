---
title: "Oscillators & Modulators"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 53
weight: 53
status: "draft"
summary: "FM modulation index, Carson's bandwidth rule, PM independence from carrier frequency, and filter-method SSB generation."
questions:
  - "3-53G1"
  - "3-53G2"
  - "3-53G3"
  - "3-53G4"
  - "3-53G5"
  - "3-53G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

Two major voice modulation technologies dominate commercial FCC radiotelephone operations: **Frequency Modulation (FM)** (and its close cousin **Phase Modulation, PM**) on VHF marine and UHF land-mobile channels, and **Single-Sideband Suppressed-Carrier (SSB)** on long-range MF/HF maritime and aeronautical circuits. Every GROL technician needs to calculate **FM modulation index**, compute occupied **FM transmission bandwidth** via Carson's rule, recognize how **phase modulation index** relates to RF carrier frequency, and trace the classic **balanced modulator + crystal filter** path that generates a clean SSB signal.

---

## FM Modulation Index and Carson's Bandwidth Rule

### 1. FM Modulation Index ($m_f$)
In an FM transmitter, loud audio pushes the RF carrier further away from its resting center frequency (**frequency deviation, $\Delta f$**), while the pitch of the audio tone sets how fast it swings back and forth (**modulating frequency, $f_m$**). The **modulation index** ($m_f$, also symbolized $\beta$) is simply the dimensionless ratio of frequency deviation to the modulating audio frequency:

$$m_f = \frac{\Delta f}{f_m}$$

Notice that both $\Delta f$ and $f_m$ must use the same units (both Hz, or both kHz):
- **Worked Problem 1 (`3-53G1`):** Maximum frequency deviation $\Delta f = 3{,}000\text{ Hz}$, modulating frequency $f_m = 1{,}000\text{ Hz}$:
  $$m_f = \frac{3{,}000\text{ Hz}}{1{,}000\text{ Hz}} = \mathbf{3}$$ {{< q "3-53G1" >}}
- **Worked Problem 2 (`3-53G2`):** Maximum carrier deviation $\Delta f = 6\text{ kHz}$, modulating frequency $f_m = 2\text{ kHz}$:
  $$m_f = \frac{6\text{ kHz}}{2\text{ kHz}} = \mathbf{3}$$ {{< q "3-53G2" >}}

### 2. Total Occupied FM Bandwidth — Carson's Rule
Because angle modulation produces an infinite series of Bessel sidebands spaced at multiples of $f_m$, engineers use **Carson's Bandwidth Rule** to capture ~98% of the transmitted FM power:

$$\text{BW}_{\text{FM}} = 2 \times (\Delta f + f_m)$$

**Worked Problem (`3-53G3`):** What is the total bandwidth of an FM phone transmission having a $5\text{ kHz}$ deviation ($\Delta f$) and a $3\text{ kHz}$ modulating frequency ($f_m$)—the exact standard parameters of wideband marine VHF FM?

$$\text{BW}_{\text{FM}} = 2 \times (5\text{ kHz} + 3\text{ kHz}) = 2 \times 8\text{ kHz} = \mathbf{16\text{ kHz}}$$ {{< q "3-53G3" >}}

*(Look how everything connects across Element 3: that $16\text{ kHz}$ occupied FM bandwidth fits cleanly inside a standard $25\text{ kHz}$ VHF marine channel with guard bands on both sides, and matches the $15\text{ kHz}$ optimal wideband FM receiver IF selectivity you learned in Key Topic 45!)*

### 3. Phase-Modulation (PM) Index vs. RF Carrier Frequency
In a **phase-modulated (PM)** emission, the modulation index equals the peak phase shift in radians ($\Delta\phi$), which depends strictly on the *modulating audio voltage amplitude* (and any frequency-multiplication factor *after* the modulator). Simply shifting an entire PM system to a different **RF carrier frequency** does **not** alter that phase-angle swing!

Accordingly, **the modulation index of a phase-modulated emission does not depend on the RF carrier frequency** {{< q "3-53G4" >}}.

---

## Generating a Single-Sideband (SSB) Signal: Balanced Modulator + Filter

How does a marine HF transceiver create a crisp Single-Sideband Suppressed-Carrier (J3E) voice signal without transmitting a power-wasting carrier or a redundant second sideband? The universal commercial architecture is the **filter method**:

1. **Step 1 — Balanced Modulator (Cancels the Carrier → Produces DSB-SC):**
   Audio voice ($300\text{–}2{,}700\text{ Hz}$) and a steady RF carrier oscillator enter a symmetric bridge circuit (such as a matched four-diode ring or Gilbert cell) called a **balanced modulator**. Inside the balanced bridge, equal-and-opposite currents cause the original RF carrier frequency to **cancel out** cleanly—leaving *both* the Upper Sideband (USB) and Lower Sideband (LSB) intact!
   - Formally, **a balanced modulator is a modulator that produces a double sideband, suppressed carrier (DSB-SC) signal** {{< q "3-53G6" >}}.

2. **Step 2 — Sharp Sideband Filter (Removes the Unwanted Sideband → Produces SSB):**
   That DSB-SC signal then feeds straight into a steep quartz crystal (or mechanical) bandpass filter (~2.1–2.4 kHz wide) that passes only the desired sideband (e.g., USB for marine HF voice) while attenuating the opposite sideband by 50–70 dB!
   - Formally, **a single-sideband phone signal can be generated by using a balanced modulator followed by a filter** {{< q "3-53G5" >}}.

{{< diagram src="diagrams/e3-kt53/fm-bandwidth-and-ssb-generation.svg" caption="FM modulation index, Carson's 16 kHz bandwidth rule, and filter-method SSB transmitter block diagram (3-53G1–3-53G6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Forgetting the "× 2" in Carson's Rule (`3-53G3`):** Adding $5 + 3 = 8\text{ kHz}$ gives only *half* the bandwidth (one side of the carrier, distractor B!). Multiply by **2** for both upper and lower sidebands: $2 \times (5 + 3) = \mathbf{16\text{ kHz}}$.
- **Balanced Modulator Output (`3-53G6`):** A balanced modulator by itself outputs **Double Sideband, Suppressed Carrier (DSB-SC)**—NOT single sideband! You must follow it with a **filter** to get SSB (`3-53G5`).
- **Modulation Index Is Unitless (`3-53G1`, `3-53G2`):** Always convert both numerator and denominator to the same units (`kHz/kHz` or `Hz/Hz`)—giving pure ratio **`3`** (never `3,000`!).

{{< pool-quiz >}}
