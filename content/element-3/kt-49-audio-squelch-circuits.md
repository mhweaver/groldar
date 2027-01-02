---
title: "Audio & Squelch Circuits"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 49
weight: 49
status: "fact-checked"
summary: "FM pre-emphasis and de-emphasis, noise/CTCSS/DCS squelch mechanisms, and DSP adaptive filtering and autocorrelation."
questions:
  - "3-49F1"
  - "3-49F2"
  - "3-49F3"
  - "3-49F4"
  - "3-49F5"
  - "3-49F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain FM audio conditioning, squelch gating, and DSP fundamentals)"
---

An unconditioned VHF FM receiver monitoring an idle channel produces continuous broadband static at the output of its [discriminator]({{< relref "/element-3/kt-48-detectors.md" >}}), while high-frequency FM demodulator noise can obscure speech consonants on weak signals. Modern receivers address these baseband challenges with three complementary techniques: **pre-emphasis and de-emphasis** networks for FM noise reduction, **squelch gating** (noise-operated, CTCSS tone-coded, and Digital Coded Squelch), and **Digital Signal Processing (DSP)** for mathematical noise subtraction.

## FM Pre-Emphasis and De-Emphasis: Flat Audio and Noise Reduction

A physical property of [Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}}) demodulation is that receiver noise out of a frequency discriminator is *not* flat across the audio band—it rises linearly with audio frequency (a "triangular" noise spectrum). As a result, high-pitched hiss (1,000–3,000 Hz) is much stronger than low-frequency noise, precisely where natural human voice energy weakens.

Transceivers counteract this effect with a complementary pair of RC filters:
1. **Transmitter Pre-Emphasis (High-Pass Boost):** Before modulating the FM carrier, a $6\text{ dB/octave}$ boost network elevates higher audio frequencies (above roughly 300–500 Hz) so speech consonants sit well above the channel's high-frequency noise floor.
2. **Receiver De-Emphasis (Low-Pass Cut):** Immediately after the receiver's FM discriminator, a mirror-image $6\text{ dB/octave}$ cut network attenuates those boosted treble frequencies back down to natural, **flat** tonal balance—simultaneously pulling down the high-frequency FM noise introduced along the path.

Therefore, the purpose of **de-emphasis** in the receiver audio stage is that, when coupled with transmitter pre-emphasis, **flat audio and noise reduction** are received {{< q "3-49F2" >}}. Both outcomes are essential: flat audio alone would not justify adding pre-emphasis and de-emphasis circuits if high-frequency noise were not reduced in the process.

## Three Types of Receiver Squelch Systems

A **squelch** circuit acts as an automatic electronic mute switch that silences the audio amplifier when no desired signal is present on the channel, then unmutes cleanly when a valid transmission arrives.

### 1. Standard Noise-Operated (Carrier) Squelch
When an FM channel is idle, the high-gain IF strip amplifies random internal noise, generating strong high-frequency hiss (typically above 4–8 kHz, above the voice band) at the discriminator output. When an FM carrier arrives, it "quiets" the receiver and suppresses that ultrasonic noise. A standard squelch circuit samples and rectifies the high-frequency noise into a DC control voltage: when noise is present, the squelch mutes the audio stage; when a carrier quiets the noise, the squelch opens the speaker. Accordingly, **the presence of noise** causes a standard squelch circuit to function {{< q "3-49F4" >}}.

### 2. CTCSS (Continuous Tone-Coded Squelch System)
On shared commercial repeater or dispatch channels, standard carrier squelch opens for every user on the frequency. **CTCSS** transmits a continuous sub-audible sine-wave tone (between 67.0 and 254.1 Hz) alongside the voice; receivers remain muted until they decode their assigned tone. Thus, **tones** make a CTCSS squelch work {{< q "3-49F5" >}}.

### 3. DCS (Digital Coded Squelch)
Also called CDCSS or DPL (*Digital Private Line*), **Digital Coded Squelch** replaces the single analog tone with a continuous low-speed binary bitstream (a 23-bit Golay-encoded word transmitted at roughly 134.4 bps below 300 Hz). Receivers unmute only when the incoming bitstream matches their programmed 3-digit octal code. Thus, **digital codes** make a Digital Coded Squelch work {{< q "3-49F3" >}}.

## Digital Signal Processing (DSP) and Noise Subtraction

Modern commercial transceivers and software-defined receivers—whose broader architecture is examined in [Signal Processing, Software and Codes]({{< relref "/element-3/kt-84-signal-processing-software-and-codes.md" >}})—replace bulky analog audio filters and noise clippers with high-speed numeric processors.

* **Core DSP Pipeline:** The radio circuit that samples analog signals, records and processes them as numbers, and converts them back to analog signals is the **digital signal processing (DSP)** circuit {{< q "3-49F6" >}} (`Analog In` $\rightarrow$ `ADC` $\rightarrow$ `Numeric DSP Math` $\rightarrow$ `DAC` $\rightarrow$ `Analog Out`).
* **DSP Noise Subtraction Algorithms:** To separate a human voice or CW tone from random broadband noise occupying the *same* audio frequencies, a DSP algorithm exploits statistical predictability. Periodic or structured signals (voice pitch formants, Morse tones) correlate strongly with slightly delayed copies of themselves (**autocorrelation**), whereas random white noise does not correlate from sample to sample. Using real-time **adaptive filtering** guided by **autocorrelation**, the DSP models the coherent signal and subtracts away uncorrelated background noise.

Accordingly, the digital signal processing term for noise subtraction circuitry is **adaptive filtering and autocorrelation** {{< q "3-49F1" >}}.

{{< diagram src="diagrams/e3-kt49/pre-deemphasis-squelch-dsp.svg" caption="FM pre-emphasis/de-emphasis noise reduction, noise/CTCSS/DCS squelch mechanisms, and DSP audio processing pipeline (3-49F1–3-49F6)." >}}

## Quick Exam Checkpoints

- **De-Emphasis Purpose:** Paired with transmitter pre-emphasis, receiver de-emphasis delivers **flat audio and noise reduction** (not flat audio alone).
- **Standard Squelch Trigger:** A conventional noise-operated squelch circuit operates (mutes the audio stage) due to the **presence of noise**, releasing when a carrier quiets that noise.
- **Selective Squelch Mechanisms:** **CTCSS** relies on sub-audible **tones**, whereas **DCS** relies on sub-audible **digital codes**.
- **DSP Noise Subtraction:** Look for the paired mathematical technique **adaptive filtering and autocorrelation**, implemented inside the ADC–numeric processor–DAC **DSP** pipeline.

{{< pool-quiz >}}
