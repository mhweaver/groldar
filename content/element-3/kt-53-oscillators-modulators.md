---
title: "Oscillators & Modulators"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 53
weight: 53
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Two voice modulation architectures dominate commercial FCC radiotelephone operations: **Frequency Modulation (FM)** (along with **Phase Modulation, PM**) on VHF marine and UHF land-mobile channels, and **Single-Sideband Suppressed-Carrier (SSB)** on long-range MF/HF maritime and aviation circuits. Working with transmitter exciter stages—alongside the carrier [oscillators]({{< relref "/element-3/kt-43-oscillators.md" >}}) introduced earlier—requires calculating the **FM modulation index**, computing occupied **FM transmission bandwidth** via Carson's rule, recognizing how **phase modulation index** relates to RF carrier frequency, and tracing the **balanced modulator and filter** path that generates an SSB signal.

## FM Modulation Index and Carson's Bandwidth Rule

### 1. FM Modulation Index ($m_f$)
In an FM transmitter, loud audio pushes the RF carrier further from its resting center frequency (**frequency deviation, $\Delta f$**), while the pitch of the audio tone sets how rapidly it swings back and forth (**modulating frequency, $f_m$**). The **modulation index** ($m_f$, also written $\beta$)—contrasted with worst-case *deviation ratio* in [Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}})—is the dimensionless ratio of frequency deviation to modulating audio frequency:

$$m_f = \frac{\Delta f}{f_m}$$

Both $\Delta f$ and $f_m$ must use the same frequency units (both Hz, or both kHz):
- **Example 1:** With a maximum frequency deviation $\Delta f = 3{,}000\text{ Hz}$ on either side of the carrier and a modulating frequency $f_m = 1{,}000\text{ Hz}$:
  $$m_f = \frac{3{,}000\text{ Hz}}{1{,}000\text{ Hz}} = \mathbf{3}$$ {{< q "3-53G1" >}}
- **Example 2:** With a maximum carrier deviation $\Delta f = 6\text{ kHz}$ and a modulating frequency $f_m = 2\text{ kHz}$:
  $$m_f = \frac{6\text{ kHz}}{2\text{ kHz}} = \mathbf{3}$$ {{< q "3-53G2" >}}

### 2. Total Occupied FM Bandwidth — Carson's Rule
Because angle modulation produces an infinite series of Bessel sidebands spaced at multiples of $f_m$, engineers use **Carson's Bandwidth Rule** to estimate the bandwidth containing ~98% of the transmitted FM power:

$$\text{BW}_{\text{FM}} = 2 \times (\Delta f + f_m)$$

**Worked Example:** For an FM phone transmission with $5\text{ kHz}$ deviation ($\Delta f$) and a $3\text{ kHz}$ modulating frequency ($f_m$)—the standard parameters for wideband marine VHF FM—the total occupied bandwidth is:

$$\text{BW}_{\text{FM}} = 2 \times (5\text{ kHz} + 3\text{ kHz}) = 2 \times 8\text{ kHz} = \mathbf{16\text{ kHz}}$$ {{< q "3-53G3" >}}

*(That $16\text{ kHz}$ occupied FM bandwidth fits comfortably inside a standard $25\text{ kHz}$ VHF marine channel with guard bands on both sides, matching the $15\text{ kHz}$ optimal wideband FM receiver IF selectivity discussed in [IF Amplifiers]({{< relref "/element-3/kt-45-if-amplifiers.md" >}}).)*

### 3. Phase-Modulation (PM) Index vs. RF Carrier Frequency
Frequency modulation and phase modulation are closely linked angle-modulation methods: shifting a carrier's phase dynamically also shifts its instantaneous frequency. In a **phase-modulated (PM)** emission, however, the modulation index equals the peak phase shift in radians ($\Delta\phi$), which is set by the modulating audio voltage amplitude (and any frequency-multiplication factor *after* the modulator). Unlike a resonant frequency choice when designing an exciter oscillator, moving a PM system to a higher or lower RF carrier frequency leaves that phase-angle swing unchanged—so the PM modulation index does not depend on the RF carrier frequency {{< q "3-53G4" >}}.

## Generating a Single-Sideband (SSB) Signal: Balanced Modulator + Filter

A marine HF transceiver creates a Single-Sideband Suppressed-Carrier (J3E) voice signal without transmitting a power-wasting carrier or a duplicate second sideband using the **filter method**:

1. **Balanced Modulator (Cancels the Carrier → Produces DSB-SC):**
   Audio voice ($300\text{–}2{,}700\text{ Hz}$) and a steady RF carrier oscillator enter a symmetric bridge circuit (such as a matched four-diode ring or Gilbert cell) called a **balanced modulator**. Inside the balanced bridge, equal-and-opposite currents cancel the original RF carrier frequency, leaving both the Upper Sideband (USB) and Lower Sideband (LSB) intact as a double-sideband, suppressed-carrier (DSB-SC) output {{< q "3-53G6" >}}.

2. **Sideband Filter (Removes the Unwanted Sideband → Produces SSB):**
   That DSB-SC signal feeds into a steep quartz crystal or mechanical bandpass filter (~2.1–2.4 kHz wide) that passes only the desired sideband (such as USB for marine HF voice) while attenuating the opposite sideband by 50–70 dB. Together, this two-stage chain generates a single-sideband phone signal using a balanced modulator followed by a filter {{< q "3-53G5" >}}.

{{< diagram src="diagrams/e3-kt53/fm-bandwidth-and-ssb-generation.svg" caption="FM modulation index, Carson's 16 kHz bandwidth rule, and filter-method SSB transmitter block diagram (3-53G1–3-53G6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| FM modulation index (3 kHz / 1 kHz) | Same units before dividing: $3{,}000 / 1{,}000 = 3$ | {{< q "3-53G1" >}} |
| FM modulation index (6 kHz / 2 kHz) | Dimensionless ratio: $6 / 2 = 3$ | {{< q "3-53G2" >}} |
| Carson's FM bandwidth rule | Factor of 2 for both sidebands: $2(5 + 3) = 16\text{ kHz}$ | {{< q "3-53G3" >}} |
| PM modulation index | Independent of RF carrier frequency | {{< q "3-53G4" >}} |
| Filter-method SSB chain | Balanced modulator followed by a sideband filter | {{< q "3-53G5" >}} |
| Balanced modulator output | Double sideband, suppressed carrier (DSB-SC) | {{< q "3-53G6" >}} |

{{< pool-quiz >}}
