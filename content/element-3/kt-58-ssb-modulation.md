---
title: "SSB Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 58
weight: 58
status: "draft"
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

## Overview & Commercial Radio Context

Speaking into a microphone produces a chaotic, jagged voice waveform that dances unpredictably across an oscilloscope screen, making it impossible to judge visually whether a marine HF SSB transmitter's linear amplifier is distorting. Meanwhile, servicing an SSB transmitter requires reading its stage-by-stage block diagram (**Figure 3H17**) effortlessly and contrasting SSB generation with classic **high-level double-sideband AM**. This Key Topic walks through **Figure 3H17**, explains why bench technicians use a **two-tone non-harmonically related sine-wave test** to verify SSB amplitude linearity, and pins down how a **double-sideband AM phone signal** is generated.

---

## Reading Official Exam Block Diagram: Figure 3H17 (SSB Transmitter)

**Figure 3H17** presents the classic filter-method **Single-Sideband (SSB) radio transmitter** block diagram, numbering four key functional blocks (`1`, `2`, `3`, `4`):
- **Carrier Oscillator (`1`)** and **Audio / Microphone Amplifier (`2`)** feed into the **Balanced Modulator** (`3`), generating a Double-Sideband Suppressed-Carrier (DSB-SC) IF signal.
- Immediately downstream sits **Block `4`**—the signature **Sideband Filter (Crystal/Mechanical Bandpass Filter)** (or Linear Amplifier stage depending on the exact block numbering) that unmistakably identifies the entire schematic as an SSB transmitter!

Check both official Figure 3H17 questions:
1. **System Identification:** **In Figure 3H17, the block labeled `4` indicates that this schematic is most likely an SSB radio transmitter** {{< q "3-58H1" >}}.
2. **Audio Insertion Point:** **In Figure 3H17, block diagram symbol `2` represents where audio intelligence is inserted** {{< q "3-58H2" >}}.

{{< diagram src="figures/element3/fig-3h17.png" caption="Official FCC Figure 3H17: SSB radio transmitter block diagram. Block 2 is where audio intelligence is applied (3-58H2), and block 4 identifies the schematic as an SSB transmitter (3-58H1)." >}}

---

## Verifying SSB Amplitude Linearity: The Two-Tone Test

Suppose you inject a *single* pure audio sine wave (say $1{,}000\text{ Hz}$, or whistle steadily into the microphone) into an SSB transmitter. Remember what SSB does: it simply shifts that single $1{,}000\text{ Hz}$ audio tone up to a single steady RF carrier ($f_c + 1{,}000\text{ Hz}$)! Viewing a single steady RF sine wave on an oscilloscope looks like a completely flat horizontal ribbon—telling you **nothing** about how linearly the amplifier handles varying voice amplitudes from zero up to full PEP!

Now inject **two equal-amplitude, non-harmonically related audio sine waves** simultaneously into the microphone jack—classic bench standard tones are **$700\text{ Hz}$ and $1{,}900\text{ Hz}$** (notice $1{,}900$ is NOT an integer multiple of $700$, and both sit comfortably inside the $300\text{–}2{,}700\text{ Hz}$ SSB audio bandpass!). Because the two RF output tones continuously drift in and out of phase with each other, their sum sweeps smoothly and repetitively from **zero volts** up to **full Peak Envelope Power**—painting a crisp, stationary string of symmetric half-sine "bow-ties" or "beads" on the oscilloscope screen!
- **Healthy Linear SSB Transmitter:** Smooth, rounded crests and sharp, clean X-shaped crossover valleys touching zero cleanly.
- **Overdriven / Nonlinear Transmitter:** The rounded tops flatten into squared-off plateaus ("flat-topping"), or the zero valleys blur—immediately warning of intermodulation splatter!

Check all three Element 3 two-tone test questions:
1. **Input Signal Used:** **A two-tone audio-frequency sine wave could be used to test the amplitude linearity of a single-sideband phone transmitter while viewing the output on an oscilloscope** {{< q "3-58H3" >}}.
2. **What It Illustrates:** **A two-tone test illustrates the linearity of an SSB transmitter on an oscilloscope** {{< q "3-58H4" >}}.
3. **Exact Tone Requirements:** **Two non-harmonically related audio signals that are within the modulation bandpass of the transmitter are used to conduct an SSB two-tone test** {{< q "3-58H6" >}}. *(Why non-harmonically related? If you chose $1{,}000\text{ Hz}$ and $2{,}000\text{ Hz}$, the 2nd harmonic of the lower tone would land squarely on top of the upper tone, masking harmonic distortion!)*

{{< diagram src="diagrams/e3-kt58/ssb-two-tone-test.svg" caption="SSB two-tone linearity test oscilloscope patterns comparing a clean linear envelope with flat-topped overdriven distortion (3-58H3, 3-58H4, 3-58H6)." >}}

---

## Generating Double-Sideband Full-Carrier AM (High-Level Plate/Collector Modulation)

Contrast SSB (and FM from Key Topic 57) with classic **double-sideband AM** (such as aviation VHF AM communications and AM broadcast). How do you vary the amplitude of an efficient **Class C** RF final amplifier cleanly in step with an audio voice signal?

In **high-level AM modulation**, a high-power audio modulator amplifier connects in series with the DC power supply feeding the collector (or vacuum-tube plate) of the Class C final RF amplifier! As the audio voltage swings up and down, the final amplifier's instantaneous supply voltage swings from $0\text{ V}$ up to $2 \times V_{CC}$, smoothly carving the audio voice envelope onto the RF carrier and producing a full carrier plus both upper and lower sidebands.

Therefore, **a double-sideband phone signal can be produced by modulating the supply voltage to a Class C amplifier** {{< q "3-58H5" >}}. *(Notice how cleanly `3-57H4` and `3-58H5` mirror each other: modulating the **oscillator** produces **FM**; modulating the **Class C supply voltage** produces **AM/DSB**!)*

---

## Common Exam Pitfalls & Concept Contrasts

- **Non-Harmonically Related Tones (`3-58H6`):** Never pick "harmonically related" or "square wave"—a proper SSB two-tone test uses **two non-harmonically related audio sine waves within the modulation bandpass**.
- **Whistling / Single Tone Trap (`3-58H3`):** A single tone or whistling produces a steady constant RF carrier that cannot test envelope linearity—always choose **two-tone audio-frequency sine wave**.
- **FM vs. DSB-AM Generation (`3-57H4` vs. `3-58H5`):**
  - Audio to **oscillator** $\rightarrow$ **FM** (`3-57H4`).
  - Audio modulating **supply voltage to Class C amplifier** $\rightarrow$ **Double-sideband (AM) phone** (`3-58H5`).

{{< pool-quiz >}}
