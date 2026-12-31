---
title: "IF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 45
weight: 45
status: "draft"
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

## Overview & Commercial Radio Context

Once the first mixer translates the desired station onto a fixed Intermediate Frequency, the **IF amplifier and filter strip** does the heavy lifting that separates a crisp, readable commercial receiver from an unusable mess of adjacent-channel chatter. The IF strip must match its bandpass filter width tightly to the exact modulation mode being received—narrow for marine HF SSB voice, wider for double-sideband AM aviation/broadcast signals, and wider still for wideband VHF FM marine phone—all inside compact modern transceivers using micro-miniature filter technologies like **SAW (Surface Acoustic Wave)** filters.

---

## Matching IF Filter Bandwidth to Signal Bandwidth

Every radio emission occupies a predictable slice of radio spectrum determined by its modulation type. What is the ideal relationship between the receiver's IF bandpass filter width and the received signal's bandwidth?

* **Too narrow:** Slices off upper voice sidebands or FM deviation peaks, causing muffled audio, distortion, and filter ringing.
* **Too wide:** Lets nearby adjacent-channel transmissions and unnecessary extra background noise pour straight into the detector and speaker! Specifically, **an undesirable effect of using too wide a filter bandwidth in the IF section of a receiver is that undesired signals will reach the audio stage** {{< q "3-45F5" >}}.
* **Just right:** **The filter bandwidth of a receiver IF section should be slightly greater than the received-signal bandwidth** {{< q "3-45F6" >}}—giving enough margin for slight transmitter frequency tolerances and clean modulation recovery while slamming the door tightly on adjacent channels!

---

## Optimal IF Selectivity Bandwidths by Modulation Mode

Memorize the three benchmark IF filter widths tested directly on Element 3 (alongside CW for comparison):

| Emission / Modulation Mode | Typical Signal Occupied Bandwidth | Optimal Receiver IF Selectivity | Practical Commercial Radio Example |
| :--- | :---: | :---: | :--- |
| **CW (Morse Code)** | ~100–300 Hz | ~250–500 Hz | Marine radiotelegraphy / NDB ID tones |
| **SSB Voice (J3E)** | ~2.1–2.7 kHz (one voice sideband, 300–2700 Hz) | **2.4 kHz** {{< q "3-45F3" >}} | Marine MF/HF SSB (2182 kHz, 4–22 MHz) |
| **Double-Sideband AM (A3E)** | ~6–10 kHz (carrier + BOTH upper & lower sidebands) | **10 kHz** {{< q "3-45F4" >}} | AM broadcast & aviation VHF AM communications |
| **Wideband FM Phone (F3E)** | ~12–16 kHz (Carson's Rule: $2(\Delta f + f_m) = 2(5 + 3) = 16\text{ kHz}$ on 25 kHz channels) | **15 kHz** {{< q "3-45F1" >}} | Marine VHF FM (156–162 MHz, $\pm 5\text{ kHz}$ dev.) |

Double-check all three exam benchmarks:
1. **2.4 kHz IF selectivity is optimum for SSB voice signals** {{< q "3-45F3" >}}. (Only one voice sideband is transmitted, so 2.4 kHz cleanly passes intelligible speech while stripping out adjacent HF chatter!)
2. **10 kHz IF selectivity is optimum for double-sideband AM signals** {{< q "3-45F4" >}}. (Because AM transmits *both* upper and lower sidebands mirrored around the carrier—e.g., $\pm 5\text{ kHz}$ audio—it needs roughly 10 kHz total bandwidth.)
3. **15 kHz selectivity is desirable in the IF circuitry of a wideband FM phone receiver** {{< q "3-45F1" >}}. (For standard $\pm 5\text{ kHz}$ deviation FM voice on 25 kHz marine VHF channels, Carson's rule calls for $\approx 15\text{–}16\text{ kHz}$ passband.)

---

## Micro-Miniature Receiver IF Filters: SAW Filters

Classic multi-pole LC tank transformers and bulky mechanical Collins filters occupy huge chunks of circuit-board real estate—impossible to squeeze into a palm-sized handheld marine VHF radio, aviation GPS receiver, or cellular handset!

Enter the **SAW (Surface Acoustic Wave) filter**. A SAW filter prints microscopic interlocking metallic fingers ("interdigital transducers") onto a tiny chip of piezoelectric quartz or lithium niobate crystal. Incoming RF electrical energy converts into tiny mechanical acoustic ripples racing across the crystal's polished surface—where wavelengths are 100,000 times shorter than electromagnetic waves in air!—before converting back to filtered electrical RF at the output transducer. Because acoustic wavelengths are microscopic, a precision VHF/UHF bandpass filter shrinks down to just a few millimeters square!

Consequently, **a receiver SAW IF filter is the filter that can be used in micro-miniature electronic circuits** {{< q "3-45F2" >}}.

{{< diagram src="diagrams/e3-kt45/if-bandwidth-matching.svg" caption="Nested IF filter passband comparison (SSB 2.4 kHz, AM 10 kHz, wideband FM 15 kHz) and SAW filter summary (3-45F1–3-45F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Mode Bandwidth Trio (`3-45F1`, `3-45F3`, `3-45F4`):** Keep the ascending ladder crystal-clear: **SSB = 2.4 kHz**, **DSB AM = 10 kHz**, **Wideband FM = 15 kHz**. (And in Key Topic 47, `2.1 kHz` is also a classic narrow crystal filter for SSB phone!)
- **Ideal IF Bandwidth Ratio (`3-45F6`):** **Slightly greater** than the received-signal bandwidth—NEVER "half", "two times", or "four times"!

{{< pool-quiz >}}
