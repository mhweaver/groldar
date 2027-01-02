---
title: "Subelement H: Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
weight: 8
status: "fact-checked"
summary: "How intelligence is impressed onto radio carriers via frequency modulation, single-sideband suppression, and pulse techniques—and how technicians verify clean modulation on the bench."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement H: Key Topics 57–59)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"
---

An unmodulated RF carrier conveys no message—only presence. **Modulation** is the process of encoding human speech, navigation cues, or digital bits onto that carrier by deliberately varying one of its physical properties: its frequency, its amplitude envelope, or the width, position, and timing of discrete pulses. Subelement H (**Key Topics 57 through 59**) examines the three modulation families that dominate commercial radio, pairing *how each signal is formed* with *how a technician measures whether it is clean and legal*.

## Three Strategies for Impressing Intelligence on a Carrier

Each of the three Key Topics represents a distinct trade-off among spectrum width, power efficiency, and linearity:

### Continuous-Wave Voice: Constant Envelope vs. Power Concentration (KT 57, KT 58)
Continuous-wave voice systems split between two opposing designs. In **direct FM** ([Frequency Modulation]({{< relref "/element-3/kt-57-frequency-modulation.md" >}})), the modulating audio voltage shifts an oscillator's frequency proportionally to signal amplitude while the carrier's amplitude stays constant—giving marine VHF and land-mobile FM their signature resistance to amplitude-based static and ignition noise. The key quantitative link is separating **modulation index** (the ratio of frequency deviation to any single modulating frequency) from **deviation ratio** (the worst-case ratio of maximum permitted deviation to the highest modulating audio frequency). Those numbers tell you directly how wide an FM signal spreads and whether a transmitter complies with its channel mask.

Long-distance HF maritime and aviation links take the opposite approach because they cannot afford to waste five-sixths of their transmitter power at 100% sinusoidal modulation on an unchanging AM carrier (two-thirds) and a mirror-image duplicate sideband (one-sixth). **Single Sideband (SSB)** ([SSB Modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}})) eliminates the carrier in a balanced modulator and strips away one sideband in a steep crystal filter before heterodyning up to the final operating frequency—summarized in simplified form in official FCC **Figure 3H17** (which omits the separate sideband-filter block and LO arrow). Because speech waveforms fluctuate wildly, checking an SSB transmitter's linearity with live voice is unreliable; instead, technicians inject a clean **two-tone audio test signal** and inspect the RF envelope on an oscilloscope so clipping, carrier leakage, or crossover distortion appears clearly on the screen.

### Discrete-Time Modulation: Pulses and Duty Cycle (KT 59)
Instead of transmitting continuously, many telemetry, digital voice, and surveillance systems chop energy into brief pulses ([Pulse Modulation]({{< relref "/element-3/kt-59-pulse-modulation.md" >}}))—encoding data in pulse width (**PWM**), pulse timing (**PPM**), or time-division multiplexed digital words (**TDM-PCM**), where tight clock synchronization keeps multiple channels from colliding in the same time slot. Because a pulsed transmitter spends most of its cycle idle, **peak pulse power** can be orders of magnitude higher than **average power**—a relationship applied directly in aviation transponders and pulse radar ([Subelement O]({{< relref "/element-3/subelement-o/_index.md" >}}) and [Element 8]({{< relref "/element-8/_index.md" >}})).

## Comparing Bandwidth, Efficiency, and Duty Cycle

Compare these three modulation methods side by side as you read Key Topics 57–59: FM trades wider bandwidth for noise immunity and constant amplitude; SSB maximizes power efficiency and narrows bandwidth at the cost of strict linear amplification; and pulse modulation opens the door to time-division multiplexing and high-peak-power ranging. Every demodulator in [Subelement F]({{< relref "/element-3/subelement-f/_index.md" >}}) and every amplifier class in [Subelement G]({{< relref "/element-3/subelement-g/_index.md" >}}) exists because of the choices made here.
