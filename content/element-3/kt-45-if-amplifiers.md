---
title: "IF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 45
weight: 45
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

After the first mixer translates an incoming signal to a fixed Intermediate Frequency, the **IF amplifier and filter strip** establishes the receiver's adjacent-channel selectivity and supplies most of its overall voltage gain. Matching the IF bandpass width closely to the modulation mode—narrow for marine HF SSB voice, wider for double-sideband AM aviation signals, and wider still for wideband VHF FM marine radiotelephony—rejects interference without distorting the desired signal. In compact handheld and mobile transceivers, micro-miniature **Surface Acoustic Wave (SAW)** filters perform this precision filtering in a package only millimeters across.

## Matching IF Filter Bandwidth to Signal Bandwidth

Every radio emission occupies a predictable slice of spectrum determined by its modulation type. Setting the receiver's IF bandpass filter width involves balancing distortion against interference (a division of labor across multi-stage IF strips examined further in [Filters and IF Amplifiers]({{< relref "/element-3/kt-46-filters-and-if-amplifiers.md" >}})):

* **Too narrow:** Slices off upper voice sidebands or FM deviation peaks, causing muffled audio, distortion, and filter ringing.
* **Too wide:** Lets nearby adjacent-channel transmissions and unnecessary extra background noise pass straight through—allowing **undesired signals** to reach the **audio stage** {{< q "3-45F5" >}}.
* **Just right:** Sized **slightly greater** than the **received-signal bandwidth** {{< q "3-45F6" >}}, giving enough margin for small transmitter frequency tolerances while blocking adjacent channels.

## Optimal IF Selectivity Bandwidths by Modulation Mode

Three standard IF filter widths correspond to the major commercial voice modulation modes (shown alongside CW for comparison):

| Emission / Modulation Mode | Typical Signal Occupied Bandwidth | Optimal Receiver IF Selectivity | Practical Commercial Radio Example |
| :--- | :---: | :---: | :--- |
| **CW (Morse Code)** | ~100–300 Hz | ~250–500 Hz | Marine radiotelegraphy / NDB ID tones |
| **SSB Voice (J3E)** | ~2.1–2.7 kHz (one voice sideband, 300–2700 Hz) | **2.4 kHz** {{< q "3-45F3" >}} | Marine MF/HF SSB (2182 kHz, 4–22 MHz) |
| **Double-Sideband AM (A3E)** | ~6–10 kHz (carrier + both upper & lower sidebands) | **10 kHz** {{< q "3-45F4" >}} | AM broadcast & aviation VHF AM communications |
| **Wideband FM Phone (F3E)** | ~12–16 kHz (Carson's Rule: $2(\Delta f + f_m) = 2(5 + 3) = 16\text{ kHz}$ on 25 kHz channels) | **15 kHz** {{< q "3-45F1" >}} | Marine VHF FM (156–162 MHz, $\pm 5\text{ kHz}$ dev.) |

Notice how each width tracks its occupied spectrum: SSB carries just one speech sideband (2.4 kHz), DSB AM carries both mirrored sidebands (10 kHz), and ±5 kHz wideband FM voice fills roughly 15–16 kHz by Carson's rule on 25 kHz channels.

## Fitting Sharp IF Filters Into Handhelds

Classic multi-pole LC transformer cans and mechanical filters deliver crisp skirts, but they occupy substantial circuit-board area—impractical inside a palm-sized handheld marine VHF radio, aviation GPS receiver, or cellular handset.

Compact equipment replaces those bulky cans with a **SAW (Surface Acoustic Wave) filter**. A SAW filter patterns microscopic interlocking metallic fingers ("interdigital transducers") onto a tiny chip of piezoelectric quartz or lithium niobate crystal. Incoming RF electrical energy converts into microscopic mechanical acoustic ripples traveling across the crystal's polished surface—where wavelengths are roughly 100,000 times shorter than electromagnetic waves in air—before converting back to filtered electrical RF at the output transducer. Because acoustic wavelengths are so short, a precision VHF/UHF bandpass filter fits inside a package only a few millimeters square—making the **SAW IF filter** ideal for **micro-miniature circuits** {{< q "3-45F2" >}}.

{{< diagram src="diagrams/e3-kt45/if-bandwidth-matching.svg" caption="Nested IF filter passband comparison (SSB 2.4 kHz, AM 10 kHz, wideband FM 15 kHz) and SAW filter summary (3-45F1–3-45F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Wideband FM IF width | 15 kHz selectivity for ±5 kHz FM phone | {{< q "3-45F1" >}} |
| Micro-miniature IF filter | SAW (Surface Acoustic Wave) filter | {{< q "3-45F2" >}} |
| SSB IF width | 2.4 kHz optimum for single voice sideband | {{< q "3-45F3" >}} |
| DSB AM IF width | 10 kHz optimum for double-sideband AM | {{< q "3-45F4" >}} |
| Too-wide IF filter | Undesired signals reach the audio stage | {{< q "3-45F5" >}} |
| Ideal IF bandwidth ratio | Slightly greater than received-signal bandwidth | {{< q "3-45F6" >}} |

{{< pool-quiz >}}
