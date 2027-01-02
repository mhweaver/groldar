---
title: "IF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 45
weight: 45
status: "fact-checked"
summary: "Mode-specific IF filter bandwidths (SSB 2.4 kHz, AM 10 kHz, FM 15 kHz) and surface acoustic wave (SAW) filters."
questions:
  - "3-45F1"
  - "3-45F2"
  - "3-45F3"
  - "3-45F4"
  - "3-45F5"
  - "3-45F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain superheterodyne IF filtering & selectivity standards)"
---

After the first mixer translates an incoming signal to a fixed Intermediate Frequency, the **IF amplifier and filter strip** establishes the receiver's adjacent-channel selectivity and supplies most of its overall voltage gain. Matching the IF bandpass width closely to the modulation mode—narrow for marine HF SSB voice, wider for double-sideband AM aviation signals, and wider still for wideband VHF FM marine radiotelephony—rejects interference without distorting the desired signal. In compact handheld and mobile transceivers, micro-miniature **Surface Acoustic Wave (SAW)** filters perform this precision filtering in a package only millimeters across.

## Matching IF Filter Bandwidth to Signal Bandwidth

Every radio emission occupies a predictable slice of spectrum determined by its modulation type. Setting the receiver's IF bandpass filter width involves balancing distortion against interference (a division of labor across multi-stage IF strips examined further in [Filters and IF Amplifiers]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}})):

* **Too narrow:** Slices off upper voice sidebands or FM deviation peaks, causing muffled audio, distortion, and filter ringing.
* **Too wide:** Lets nearby adjacent-channel transmissions and unnecessary extra background noise pass straight into the detector and speaker. Specifically, **an undesirable effect of using too wide a filter bandwidth in the IF section of a receiver is that undesired signals will reach the audio stage** {{< q "3-45F5" >}}.
* **Just right:** **The filter bandwidth of a receiver IF section should be slightly greater than the received-signal bandwidth** {{< q "3-45F6" >}}—allowing enough margin for small transmitter frequency tolerances and clean modulation recovery while blocking adjacent channels.

## Optimal IF Selectivity Bandwidths by Modulation Mode

Three standard IF filter widths correspond to the major commercial voice modulation modes (shown alongside CW for comparison):

| Emission / Modulation Mode | Typical Signal Occupied Bandwidth | Optimal Receiver IF Selectivity | Practical Commercial Radio Example |
| :--- | :---: | :---: | :--- |
| **CW (Morse Code)** | ~100–300 Hz | ~250–500 Hz | Marine radiotelegraphy / NDB ID tones |
| **SSB Voice (J3E)** | ~2.1–2.7 kHz (one voice sideband, 300–2700 Hz) | **2.4 kHz** {{< q "3-45F3" >}} | Marine MF/HF SSB (2182 kHz, 4–22 MHz) |
| **Double-Sideband AM (A3E)** | ~6–10 kHz (carrier + both upper & lower sidebands) | **10 kHz** {{< q "3-45F4" >}} | AM broadcast & aviation VHF AM communications |
| **Wideband FM Phone (F3E)** | ~12–16 kHz (Carson's Rule: $2(\Delta f + f_m) = 2(5 + 3) = 16\text{ kHz}$ on 25 kHz channels) | **15 kHz** {{< q "3-45F1" >}} | Marine VHF FM (156–162 MHz, $\pm 5\text{ kHz}$ dev.) |

Summarizing the three standard IF filter benchmarks:
1. **2.4 kHz IF selectivity is optimum for SSB voice signals** {{< q "3-45F3" >}}. Because only one voice sideband is transmitted, 2.4 kHz cleanly passes intelligible speech while stripping out adjacent HF traffic.
2. **10 kHz IF selectivity is optimum for double-sideband AM signals** {{< q "3-45F4" >}}. Because AM transmits *both* upper and lower sidebands mirrored around the carrier (for example, $\pm 5\text{ kHz}$ audio), it requires roughly 10 kHz total bandwidth.
3. **15 kHz selectivity is desirable in the IF circuitry of a wideband FM phone receiver** {{< q "3-45F1" >}}. For standard $\pm 5\text{ kHz}$ deviation FM voice on 25 kHz marine VHF channels, Carson's rule calls for approximately $15\text{–}16\text{ kHz}$ passband.

## Micro-Miniature Receiver IF Filters: SAW Filters

Classic multi-pole LC tank transformers and mechanical filters occupy substantial circuit-board area, making them impractical for a palm-sized handheld marine VHF radio, aviation GPS receiver, or cellular handset.

Modern compact equipment solves this space constraint with a **SAW (Surface Acoustic Wave) filter**. A SAW filter patterns microscopic interlocking metallic fingers ("interdigital transducers") onto a tiny chip of piezoelectric quartz or lithium niobate crystal. Incoming RF electrical energy converts into microscopic mechanical acoustic ripples traveling across the crystal's polished surface—where wavelengths are roughly 100,000 times shorter than electromagnetic waves in air—before converting back to filtered electrical RF at the output transducer. Because acoustic wavelengths are so short, a precision VHF/UHF bandpass filter fits inside a package only a few millimeters square.

Consequently, **a receiver SAW IF filter is the filter that can be used in micro-miniature electronic circuits** {{< q "3-45F2" >}}.

{{< diagram src="diagrams/e3-kt45/if-bandwidth-matching.svg" caption="Nested IF filter passband comparison (SSB 2.4 kHz, AM 10 kHz, wideband FM 15 kHz) and SAW filter summary (3-45F1–3-45F6)." >}}

## Quick Exam Checkpoints

- **Mode Bandwidth Trio:** Keep the ascending progression clear: **SSB = 2.4 kHz**, **DSB AM = 10 kHz**, and **Wideband FM = 15 kHz** (with narrower **2.1 kHz** SSB crystal filters and standard filter topologies covered in [Filters]({{< relref "/element-3/kt-47-filters.md" >}})).
- **Ideal IF Bandwidth Ratio:** **Slightly greater** than the received-signal bandwidth—rather than half, twice, or four times wider.
- **Excessive IF Bandwidth:** Allows **undesired signals to reach the audio stage**.
- **Micro-Miniature IF Filtering:** Uses a **SAW (Surface Acoustic Wave) filter**.

{{< pool-quiz >}}
