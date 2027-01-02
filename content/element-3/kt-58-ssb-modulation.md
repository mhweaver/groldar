---
title: "SSB Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 58
weight: 58
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Unlike the constant-envelope carrier examined in [Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}}), a **single-sideband suppressed-carrier (`J3E`)** transmitter varies continuously in amplitude with spoken voice—operated in marine service as described in [MF-HF Equipment Controls]({{< relref "/element-1/kt-15-mf-hf-equipment-controls.md" >}}) and analyzed stage-by-stage in [SSB Transmitters]({{< relref "/element-3/kt-55-ssb-transmitters.md" >}}). Because all transmit power concentrates inside a single narrow voice sideband, every stage after modulation must remain linear until the signal reaches a receiver's [product detector]({{< relref "/element-3/kt-48-detectors.md" >}}). Reading the architecture on **Figure 3H17**, verifying amplitude linearity with a **two-tone oscilloscope test**, and contrasting suppressed-carrier SSB with high-level **double-sideband AM** tie the transmitter chain together.

## SSB Transmitter Block Diagram (Figure 3H17)

**Figure 3H17** presents the classic filter-method **Single-Sideband (SSB) radio transmitter** block diagram with four numbered points (`1` through `4`):
- **Carrier Oscillator (`1`)** (crystal-controlled at $455\text{ kHz}$, passing through an unlabeled buffer amplifier) and **Audio / Microphone Amplifier (`2`)** (feeding an unlabeled filter/shaping block) feed into the **Balanced Modulator (`3`)** (circle with an `×`), generating a Double-Sideband Suppressed-Carrier (DSB-SC) IF signal passed into the `I.F. AMP`. *(The simplified official schematic omits both the separate crystal sideband filter after the balanced modulator and the LO injection arrow into mixer block `4`.)*
- Immediately downstream of the `I.F. AMP` sits **Block `4`**—a **transmit mixer (heterodyne frequency translator)**, also drawn as a circle with an `×`, which upconverts the $455\text{ kHz}$ SSB IF signal to the final RF transmit frequency before two linear RF amplifier stages and the antenna. Together, the crystal carrier oscillator, balanced modulator, IF stage, and heterodyne mixer feeding linear RF amplifiers identify the block diagram as an **SSB radio transmitter**.

Following that signal flow on **Figure 3H17**, symbol `2` marks the audio input where modulating speech intelligence is applied {{< q "3-58H2" >}}, while mixer block `4` identifies the heterodyne chain as an SSB radio transmitter {{< q "3-58H1" >}}.

{{< diagram src="figures/element3/fig-3h17.png" caption="Official FCC Figure 3H17: SSB radio transmitter block diagram. Symbol 2 marks where audio intelligence is applied (3-58H2), and mixer stage 4 identifies the heterodyne SSB transmitter chain (3-58H1)." >}}

## Verifying SSB Amplitude Linearity: The Two-Tone Test

Injecting a *single* pure audio sine wave (such as $1{,}000\text{ Hz}$, or whistling steadily into the microphone) into an SSB transmitter simply shifts that single audio tone up to a single steady RF frequency ($f_c + 1{,}000\text{ Hz}$). Viewing a steady, unvarying RF sine wave on an oscilloscope produces a flat horizontal band that reveals nothing about how linearly the amplifier tracks varying voice amplitudes from zero up to Peak Envelope Power.

To evaluate the amplitude linearity of an SSB phone transmitter on an oscilloscope {{< q "3-58H4" >}}, bench technicians instead inject a **two-tone audio-frequency sine wave** into the microphone input {{< q "3-58H3" >}}. Those two equal-amplitude tones must be **non-harmonically related** and sit comfortably inside the transmitter's modulation bandpass {{< q "3-58H6" >}}—classic standard choices are $700\text{ Hz}$ and $1{,}900\text{ Hz}$. (Using harmonically related tones such as $1{,}000\text{ Hz}$ and $2{,}000\text{ Hz}$ lets the second harmonic of the lower tone land directly on top of the upper tone, and a square wave introduces unwanted harmonic edges, hiding distortion rather than revealing it.)

Because the two resulting RF tones continuously drift in and out of phase, their vector sum sweeps smoothly and repetitively from zero volts up to full Peak Envelope Power, forming a stationary string of symmetric half-sine envelope "beads" across the time-domain scope screen *(distinct from the X-Y trapezoid "bow-tie" display)*. A healthy linear SSB transmitter displays smooth, rounded crests and sharp, clean crossover valleys touching zero cleanly; an overdriven or nonlinear stage flattens those crests into squared-off plateaus ("flat-topping") or blurs the zero crossovers, warning of intermodulation distortion and adjacent-channel splatter.

{{< diagram src="diagrams/e3-kt58/ssb-two-tone-test.svg" caption="SSB two-tone linearity test oscilloscope patterns comparing a clean linear envelope with flat-topped overdriven distortion (3-58H3, 3-58H4, 3-58H6)." >}}

## Contrasting Architectures: SSB vs. High-Level DSB-AM

Unlike suppressed-carrier SSB—which cancels the carrier at low level and amplifies linearly—or constant-envelope FM (which feeds audio to the oscillator), classic **double-sideband AM** (used in aviation VHF AM voice and AM broadcast) radiates a full carrier alongside upper and lower sidebands by varying the supply power of an efficient **Class C** final stage. In **high-level AM modulation**, an audio power modulator connects in series with the DC supply feeding the collector (or plate) of the Class C RF amplifier; at 100% sinusoidal modulation, the supply voltage swings between $0\text{ V}$ and $2 \times V_{CC}$, impressing the speech envelope straight onto the carrier. A double-sideband phone signal is therefore produced by modulating the supply voltage to a Class C amplifier {{< q "3-58H5" >}}.

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Figure 3H17 block `4` | Heterodyne mixer confirms an SSB radio transmitter | {{< q "3-58H1" >}} |
| Figure 3H17 symbol `2` | Audio input where modulating intelligence enters | {{< q "3-58H2" >}} |
| Two-tone test waveform | Two-tone audio-frequency sine wave (not a single tone) | {{< q "3-58H3" >}} |
| Two-tone test purpose | Reveals amplitude linearity of the SSB transmitter | {{< q "3-58H4" >}} |
| High-level DSB-AM | Modulate the supply voltage of a Class C amplifier | {{< q "3-58H5" >}} |
| Required tone spacing | Two non-harmonically related tones inside the bandpass | {{< q "3-58H6" >}} |

{{< pool-quiz >}}
