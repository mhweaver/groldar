---
title: "SSB Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 58
weight: 58
status: "fact-checked"
summary: "Official FCC Figure 3H17 SSB transmitter block diagram and two-tone amplitude linearity oscilloscope testing."
questions:
  - "3-58H1"
  - "3-58H2"
  - "3-58H3"
  - "3-58H4"
  - "3-58H5"
  - "3-58H6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

Single-sideband suppressed-carrier (`J3E`) transmitters—operated in marine service as described in [MF-HF Equipment Controls]({{< relref "/element-1/kt-15-mf-hf-equipment-controls.md" >}}) and analyzed stage-by-stage in [SSB Transmitters]({{< relref "/element-3/kt-55-ssb-transmitters.md" >}})—concentrate transmitter output into a single narrow voice sideband, which requires linear amplification and carrier reinsertion at a receiver's [product detector]({{< relref "/element-3/kt-48-detectors.md" >}}). Because ordinary speech fluctuates unpredictably on an oscilloscope, bench technicians verify SSB linearity using a standardized **two-tone test**, read transmitter architecture from block diagrams such as **Figure 3H17**, and contrast suppressed-carrier SSB with high-level **double-sideband AM**.

## SSB Transmitter Block Diagram (Figure 3H17)

**Figure 3H17** presents the classic filter-method **Single-Sideband (SSB) radio transmitter** block diagram with four numbered points (`1` through `4`):
- **Carrier Oscillator (`1`)** (crystal-controlled at $455\text{ kHz}$) and **Audio / Microphone Amplifier (`2`)** (feeding an unlabeled filter/shaping block) feed into the **Balanced Modulator (`3`)** (circle with an `×`), generating a Double-Sideband Suppressed-Carrier (DSB-SC) IF signal passed into the `I.F. AMP`.
- Immediately downstream of the `I.F. AMP` sits **Block `4`**—a **transmit mixer (heterodyne frequency translator)**, also drawn as a circle with an `×`, which upconverts the $455\text{ kHz}$ SSB IF signal to the final RF transmit frequency before two linear RF amplifier stages and the antenna. Together, the crystal carrier oscillator, balanced modulator, IF stage, and heterodyne mixer feeding linear RF amplifiers identify the block diagram as an **SSB radio transmitter**.

In **Figure 3H17**, block `4` indicates that the diagram represents an **SSB radio transmitter** {{< q "3-58H1" >}}, while block diagram symbol `2` marks the audio input where modulating speech intelligence is applied {{< q "3-58H2" >}}.

{{< diagram src="figures/element3/fig-3h17.png" caption="Official FCC Figure 3H17: SSB radio transmitter block diagram. Symbol 2 marks where audio intelligence is applied (3-58H2), and mixer stage 4 identifies the heterodyne SSB transmitter chain (3-58H1)." >}}

## Verifying SSB Amplitude Linearity: The Two-Tone Test

Injecting a *single* pure audio sine wave (such as $1{,}000\text{ Hz}$, or whistling steadily into the microphone) into an SSB transmitter simply shifts that single audio tone up to a single steady RF frequency ($f_c + 1{,}000\text{ Hz}$). Viewing a steady, unvarying RF sine wave on an oscilloscope produces a flat horizontal band that reveals nothing about how linearly the amplifier tracks varying voice amplitudes from zero up to Peak Envelope Power.

Instead, bench technicians inject **two equal-amplitude, non-harmonically related audio sine waves** simultaneously into the microphone input—classic standard tones are **$700\text{ Hz}$ and $1{,}900\text{ Hz}$** (where $1{,}900$ is not an integer multiple of $700$, and both sit comfortably inside the $300\text{–}2{,}700\text{ Hz}$ SSB audio passband). Because the two resulting RF tones continuously drift in and out of phase, their vector sum sweeps smoothly and repetitively from **zero volts** up to **full Peak Envelope Power**, displaying a stationary string of symmetric half-sine "bow-tie" envelopes on the oscilloscope screen:
- **Healthy Linear SSB Transmitter:** Smooth, rounded crests and sharp, clean crossover valleys touching zero cleanly.
- **Overdriven or Nonlinear Transmitter:** Rounded peaks flatten into squared-off plateaus ("flat-topping"), or zero crossovers blur, indicating intermodulation distortion and adjacent-channel splatter.

Three key exam points summarize this test:
- **Test Signal:** A **two-tone audio-frequency sine wave** is used to check the amplitude linearity of an SSB phone transmitter on an oscilloscope {{< q "3-58H3" >}}—not a single tone, whistle, or square wave (whose abrupt edges contain unwanted harmonics).
- **What the Display Shows:** The oscilloscope pattern directly illustrates the **amplitude linearity of an SSB transmitter** {{< q "3-58H4" >}}.
- **Required Tone Relationship:** Use **two non-harmonically related audio signals** inside the transmitter's modulation bandpass {{< q "3-58H6" >}}. Harmonically related tones (such as $1{,}000\text{ Hz}$ and $2{,}000\text{ Hz}$) allow the second harmonic of the lower tone to land on top of the upper tone, and two identical frequencies shifted by $90^\circ$ simply combine into a single steady sine wave—neither reveals amplifier distortion properly.

{{< diagram src="diagrams/e3-kt58/ssb-two-tone-test.svg" caption="SSB two-tone linearity test oscilloscope patterns comparing a clean linear envelope with flat-topped overdriven distortion (3-58H3, 3-58H4, 3-58H6)." >}}

## Generating Double-Sideband AM (High-Level Modulation)

Unlike suppressed-carrier SSB or constant-amplitude [Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}}), classic **double-sideband AM** (such as aviation VHF AM communications and AM broadcast) transmits both a full carrier and upper and lower sidebands by varying the amplitude of an efficient **Class C** RF final amplifier.

In **high-level AM modulation**, an audio power modulator connects in series with the DC supply feeding the collector (or plate) of the Class C final RF stage. As the audio signal swings positive and negative, the final amplifier's instantaneous supply voltage swings from $0\text{ V}$ up to $2 \times V_{CC}$, impressing the audio envelope onto the RF carrier. Thus, a **double-sideband phone signal** is produced by **modulating the supply voltage to a Class C amplifier** {{< q "3-58H5" >}}—in direct contrast to feeding audio to the oscillator to generate FM.

## Quick Exam Checkpoints

- **Figure 3H17 Identification:** Symbol **`2`** marks the audio intelligence input; block **`4`** identifies the system as an **SSB radio transmitter**.
- **Two-Tone Test Signals:** Requires **two non-harmonically related audio sine waves** inside the transmitter's modulation bandpass—not a single tone, whistle, square wave, or harmonically related pair.
- **Two-Tone Test Purpose:** Illustrates the **amplitude linearity** of an SSB transmitter on an oscilloscope.
- **FM vs. DSB-AM Generation:** Feeding audio to the **oscillator** produces **FM**; modulating the **supply voltage to a Class C amplifier** produces **double-sideband (AM) phone**.

{{< pool-quiz >}}
