---
title: "Detectors"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 48
weight: 48
status: "draft"
summary: "Demodulators matched by mode: AM diode envelope detector, SSB/CW product detector, and FM discriminator with CTCSS filter."
questions:
  - "3-48F1"
  - "3-48F2"
  - "3-48F3"
  - "3-48F4"
  - "3-48F5"
  - "3-48F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain AM, SSB, and FM demodulation theory)"
---

## Overview & Commercial Radio Context

Amplifying and filtering a radio signal at the intermediate frequency still leaves you with an inaudible ultrasonic RF carrier (say 455 kHz or 10.7 MHz) vibrating far above human hearing! To turn that modulated IF signal back into spoken voice, weather fax tones, or digital data, the receiver passes it through a **detector** (synonymously called a **demodulator**). Because AM, SSB/CW, and FM encode information onto the RF carrier in completely different physical ways, each mode requires its own specialized detector circuit.

---

## What Is Detection?

At its core, **the definition of detection in a radio receiver is the recovery of intelligence from the modulated RF signal** {{< q "3-48F6" >}}—stripping away the high-frequency carrier and extracting the original audio voice, Morse tones, or digital telemetry waveform that was impressed onto it at the transmitter.

---

## Matching the Right Detector to Each Modulation Mode

### 1. Diode Envelope Detector — Standard AM Signals
In standard Amplitude Modulation (AM — such as aviation VHF voice and AM broadcast), the audio voice waveform rides directly as the outer amplitude outline ("envelope") of a strong transmitted carrier.
- Passing that AM IF waveform through a **diode** slices off the negative half-cycles (**rectification**), leaving pulsating positive RF peaks whose top contour traces the audio wave.
- A small shunt capacitor and load resistor (**RC low-pass filter**) smooth away the rapid RF carrier ripples while easily following the slower audio voice outline!

Accordingly, **the process of detection in a radio diode detector circuit is rectification and filtering of RF** {{< q "3-48F3" >}}.

### 2. Product Detector — SSB and CW Signals
Try feeding a Single-Sideband (SSB) or Morse (CW) signal into a simple AM diode detector and you hear only unintelligible "Donald Duck" garble or silent clicks—because an SSB transmitter **suppressed the carrier**! Without a carrier reference to beat against the sideband, a simple rectifier cannot reconstruct the original audio pitch.

Enter the **product detector**—essentially a second RF mixer sitting at the end of the IF strip, paired with a **Beat Frequency Oscillator (BFO)** (or Carrier Insertion Oscillator, CIO) tuned right to where the missing carrier belongs! Multiplying (mixing) the incoming SSB/CW IF signal with the BFO's locally generated carrier translates the sideband directly down to intelligible baseband audio!

Formally, **a product detector uses a mixing process with a locally generated carrier** {{< q "3-48F1" >}}.

### 3. Frequency Discriminator — FM Phone Signals
In Frequency Modulation (FM — such as marine VHF and commercial land-mobile two-way radios), the carrier's amplitude stays completely constant (any stray static spikes are sliced off flat by an IF limiter stage!), while the audio voice shifts the carrier's instantaneous **frequency** up and down around center frequency.

To demodulate FM, you need a frequency-to-voltage converter—a tuned circuit (such as a Foster-Seeley discriminator, ratio detector, or quadrature detector) that outputs $0\text{ V}$ at exact center IF frequency, positive audio voltage when the carrier swings higher, and negative audio voltage when the carrier swings lower.

Both exam questions reinforce this exact pairing:
- **A frequency discriminator is the circuit used to detect FM-phone signals** {{< q "3-48F2" >}}.
- Stated in reverse, **a frequency discriminator in a radio receiver is a circuit for detecting FM signals** {{< q "3-48F4" >}}.

---

## Where CTCSS Sub-Audible Tones Are Filtered Out in an FM Receiver

Commercial land-mobile repeaters and private FM channels frequently transmit a continuous low-frequency sub-audible tone between $67.0\text{ Hz}$ and $254.1\text{ Hz}$—called **CTCSS** (*Continuous Tone-Coded Squelch System*, also known by the trade name PL / Private Line)—simultaneously underneath the speaker's voice so only authorized radios programmed with that matching tone open their speakers.

Where must the receiver tap off and filter out that low-pitched CTCSS hum so the operator does not hear an annoying $100\text{ Hz}$ drone booming out of the speaker?
- Before the discriminator, the CTCSS tone is still encoded as tiny FM frequency deviations inside the RF/IF carrier—you cannot high-pass filter a 100 Hz audio tone out of a 455 kHz IF!
- The moment the **frequency discriminator** demodulates the FM signal into raw composite audio (`CTCSS tone + Voice`), a decoder branch taps off the sub-audible tone to unmute the squelch gate, while a **high-pass audio filter** (cutting off below ~300 Hz) strips the CTCSS tone out before the voice reaches the loudspeaker amplifier!

Consequently, **the high-pass filter sits downstream of the FM discriminator and upstream of the audio amplifier stage**, removing the sub-audible tone before it reaches the loudspeaker {{< q "3-48F5" >}}.

{{< diagram src="diagrams/e3-kt48/am-ssb-fm-detectors.svg" caption="Demodulator chains matched by mode: AM diode envelope detector, SSB/CW product detector with BFO, and FM discriminator with CTCSS high-pass filter (3-48F1–3-48F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Detector-to-Mode Cheat Sheet:**
  - **Diode Detector (`3-48F3`):** **Rectification and filtering of RF** (AM).
  - **Product Detector (`3-48F1`):** **Mixing process with a locally generated carrier** (SSB/CW).
  - **Frequency Discriminator (`3-48F2`, `3-48F4`):** **Detects FM signals** (NOT a balanced modulator, which *generates* DSB/SSB!).
- **CTCSS Filter Location (`3-48F5`):** Must come **after the discriminator** (where the audio tone first exists!) and **before the audio section** (so you don't hear the hum!).

{{< pool-quiz >}}
