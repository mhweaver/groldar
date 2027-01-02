---
title: "Subelement G: Transmitters"
element: 3
subelement: "G"
subelement_title: "Transmitters"
weight: 7
status: "fact-checked"
summary: "How commercial transmitters balance efficiency against spectral cleanliness—connecting amplifier conduction classes, modulation stages, resonant output matching, and stability controls."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement G: Key Topics 51–56)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"
---

If a receiver fails, only one operator loses the signal; if a **transmitter** misbehaves, tens or thousands of watts of distorted RF can wipe out neighboring maritime, aviation, or public-safety channels. Subelement G (**Key Topics 51 through 56**) explores how commercial transmitters build power cleanly from a low-level oscillator up to the antenna connector—centered on the constant engineering trade-off between **power efficiency** and **spectral purity**.

## From Exciter to Antenna Jack

Follow the transmitter from its exciter to its output jack to see why these six Key Topics belong together:

### 1. Conduction Angle: Trading Heat for Linearity (KT 51, KT 52)
Every RF power amplifier is classified—**Class A, AB, B, or C**—by where its bias point sits relative to cutoff and how much of the 360° input cycle it conducts ([Amplifiers-1]({{< relref "/element-3/kt-51-amplifiers-1.md" >}})). Conducting all the time (Class A) reproduces an input waveform faithfully but wastes power continuously as heat; conducting for less than half a cycle (Class C) achieves high efficiency but slices the waveform into pulses that rely on a resonant tank to restore a clean sine wave. [Amplifiers-2]({{< relref "/element-3/kt-52-amplifiers-2.md" >}}) puts numbers on those trade-offs, connecting Class A peak-voltage headroom, Class AB ~50% efficiency power budgets, and exact conduction intervals so you can predict both RF output and heat dissipation.

### 2. Matching the Amplifier to the Modulation (KT 53, KT 55)
That linearity-versus-efficiency split directly dictates transmitter architecture. Constant-amplitude emissions like **FM and PM**—whose occupied bandwidth is governed by modulation index and Carson's rule ([Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}}))—carry their intelligence in frequency or phase rather than envelope height, so they can drive high-efficiency Class C stages cleanly. **Single Sideband (SSB)** ([SSB Transmitters]({{< relref "/element-3/kt-55-ssb-transmitters.md" >}})) is the opposite: after canceling the carrier and filtering away one sideband, the remaining signal varies constantly in amplitude. Amplifying SSB demands a **linear** amplifier (Class A or AB) so voice peaks—characterized by their peak-envelope-power (PEP) to average-power ratio into a 50 Ω load—do not clip and splatter across adjacent channels.

### 3. Transforming Impedance and Suppressing Unwanted Products (KT 54, KT 56)
An amplifier's collector, drain, or plate rarely matches a 50 Ω coaxial feedline directly. Resonant **L, Pi, and Pi-L output networks** ([Resonance - Tuning Networks]({{< relref "/element-3/kt-54-resonance-tuning-networks.md" >}})) solve two problems simultaneously: they transform impedance for maximum power transfer at resonance ($X_C = X_L$) while acting as low-pass filters that attenuate harmonics before they reach the antenna. [Technology]({{< relref "/element-3/kt-56-technology.md" >}}) adds the remaining real-world defenses that keep commercial sites clean. **Neutralization** cancels internal feedback that would turn an amplifier into an oscillator, and **push-pull** stages cancel even harmonics. On crowded repeater towers, **ferrite isolators** stop strong outside signals from backing into a PA to create intermodulation distortion, while **spread-spectrum** techniques distribute RF energy across wider bandwidths.

## Two Questions for Every Transmitter Stage

Whenever you meet a transmitter stage in Key Topics 51–56, ask two questions: *Does this emission carry information in its amplitude?* (which tells you immediately whether linearity is mandatory), and *Where do the harmonics and unwanted mixing products go?* Notice how Subelement G directly applies the transistor bias states of [Subelement C]({{< relref "/element-3/subelement-c/_index.md" >}}) and the resonant networks of [Subelement D]({{< relref "/element-3/subelement-d/_index.md" >}})—and sets the stage for the modulation analysis in [Subelement H]({{< relref "/element-3/subelement-h/_index.md" >}}).
