---
title: "Detectors"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 48
weight: 48
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Even after the IF strip amplifies and filters a desired channel, the signal still rides on an ultrasonic intermediate frequency (such as 455 kHz or 10.7 MHz) far above human hearing. Converting that modulated IF wave back into spoken voice, Morse tones, or digital data is **detection** (or *demodulation*)—the **recovery of intelligence** from the modulated RF signal {{< q "3-48F6" >}}. Because AM, SSB/CW, and FM encode information onto an RF carrier in fundamentally different ways, each modulation mode requires a dedicated detector topology.

## Matching the Detector to Each Modulation Mode

### 1. Diode Envelope Detector for Standard AM Signals
In standard Amplitude Modulation (AM, used in aviation VHF voice and AM broadcast), the audio waveform rides directly as the outer amplitude outline ("envelope") of a transmitted carrier.
- Passing the AM IF signal through a semiconductor diode—often a low-capacitance point-contact or hot-carrier device described in [Diodes]({{< relref "/element-3/kt-24-diodes.md" >}})—removes the negative half-cycles (**rectification**), leaving pulsating positive RF peaks whose contour traces the audio wave.
- A shunt capacitor and load resistor (**RC low-pass filter**) smooth away the rapid RF carrier pulses while following the slower audio envelope.

Together, a radio diode detector performs **rectification and filtering** of the RF signal {{< q "3-48F3" >}}.

### 2. Product Detector for SSB and CW Signals
Feeding a Single-Sideband (SSB) or Morse (CW) signal into a simple AM diode envelope detector produces only unintelligible distortion or clicks, because an SSB transmitter suppresses the carrier as detailed in [SSB Modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}}). Without a carrier reference to beat against the remaining sideband, a simple rectifier cannot reconstruct the original audio frequencies.

A **product detector** solves this by acting as a second mixer at the end of the IF strip, paired with a **Beat Frequency Oscillator (BFO)** tuned to the missing carrier frequency. It uses a **mixing process** with a **locally generated carrier** {{< q "3-48F1" >}} to translate the sideband directly down to intelligible baseband audio.

### 3. Frequency Discriminator for FM Phone Signals
In [Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}}) (such as marine VHF and commercial land-mobile two-way radio), the carrier's amplitude remains constant—with stray impulse spikes clipped by an IF limiter—while the audio signal shifts the carrier's instantaneous **frequency** above and below center frequency.

Demodulating FM requires a frequency-to-voltage converter—a **frequency discriminator** (such as a Foster-Seeley discriminator, ratio detector, or quadrature detector) that outputs $0\text{ V}$ at exact center IF frequency, positive voltage as frequency swings upward, and negative voltage as frequency swings downward—to detect **FM and FM-phone signals** {{< q "3-48F2" >}} {{< q "3-48F4" >}}.

## Where CTCSS Sub-Audible Tones Are Filtered in an FM Receiver

Commercial land-mobile repeaters and private FM channels frequently transmit a continuous sub-audible tone between $67.0\text{ Hz}$ and $254.1\text{ Hz}$—known as **CTCSS** (*Continuous Tone-Coded Squelch System*)—underneath the speaker's voice so only radios programmed with that matching tone unmute their speakers.

Before the discriminator, the CTCSS tone exists only as tiny frequency deviations on the IF carrier and cannot be separated by an audio high-pass filter. Once the **frequency discriminator** recovers the composite baseband audio (`CTCSS tone + Voice`), a decoder branch samples the low-frequency tone to open the squelch gate, while a **high-pass audio filter** (cutting off below roughly 300 Hz) removes the sub-audible tone before the voice reaches the audio amplifier. That high-pass filter belongs **after the discriminator** and **before the audio section** {{< q "3-48F5" >}}, preventing the continuous tone from being heard through the loudspeaker.

{{< diagram src="diagrams/e3-kt48/am-ssb-fm-detectors.svg" caption="Demodulator chains matched by mode: AM diode envelope detector, SSB/CW product detector with BFO, and FM discriminator with CTCSS high-pass filter (3-48F1–3-48F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Definition of detection | Recovery of intelligence from modulated RF | {{< q "3-48F6" >}} |
| AM diode detector | Rectification and filtering of RF | {{< q "3-48F3" >}} |
| SSB/CW product detector | Mixing with a locally generated carrier (BFO) | {{< q "3-48F1" >}} |
| Frequency discriminator | Detects FM / FM-phone signals | {{< q "3-48F2" >}}, {{< q "3-48F4" >}} |
| CTCSS high-pass filter | Placed after discriminator, before audio section | {{< q "3-48F5" >}} |

{{< pool-quiz >}}
