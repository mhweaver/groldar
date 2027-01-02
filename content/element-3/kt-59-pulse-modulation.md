---
title: "Pulse Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 59
weight: 59
status: "fact-checked"
summary: "Pulse-width (PWM), pulse-position (PPM), TDM-PCM clock synchronization, and peak versus average pulse power."
questions:
  - "3-59H1"
  - "3-59H2"
  - "3-59H3"
  - "3-59H4"
  - "3-59H5"
  - "3-59H6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

Rather than transmitting a continuous RF wave, **pulse modulation** systems concentrate energy into brief, high-intensity bursts separated by quiet resting intervals. Pulse techniques serve aircraft transponders (**pulse-position modulation**), switching audio and power-control stages (**pulse-width modulation**), marine and aviation radar transmitters, and multi-channel digital telemetry links (**pulse-code modulation with time-division multiplexing**).

## Peak Power vs. Average Power in Pulse Systems

Because a pulsed RF transmitter (such as a radar magnetron or aircraft transponder) fires a short burst of RF energy for only a tiny fraction of each cycle—for example, $1\ \mu\text{s}$ active followed by $999\ \mu\text{s}$ idle (a $0.1\%$ duty cycle)—its output tube or solid-state amplifier can radiate tens of kilowatts of instantaneous **peak power** while cooling during the long off-interval so that its **average power** stays on the order of tens of watts:

$$P_{\text{avg}} = P_{\text{peak}} \times \text{Duty Cycle} = P_{\text{peak}} \times \frac{\text{Pulse Width}}{\text{Pulse Repetition Period}}$$

Consequently, a pulse modulation system is characterized by **peak transmitter power** that is normally much greater than **average power** {{< q "3-59H4" >}}—a relationship applied quantitatively to shipboard pulse radar in [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}}) and [Power, Pulse Width, PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}).

## Three Core Pulse Modulation Methods: PWM, PPM, and TDM-PCM

### 1. Pulse-Width Modulation (PWM — Varying Pulse Duration)
Also called **Pulse-Duration Modulation (PDM)**, **PWM** holds every pulse at constant amplitude and constant repetition rate while widening or narrowing each pulse in direct proportion to the instantaneous amplitude of the modulating waveform:
- Positive voice peak $\rightarrow$ wide (long-duration) pulse.
- Quiet or negative voice trough $\rightarrow$ narrow (short-duration) pulse.

Three key exam points reinforce how PWM is defined:
- **Modulated parameter:** In a **pulse-width modulation** system, the modulating signal varies the **pulse duration** {{< q "3-59H2" >}}.
- **Term identification:** Any modulation scheme in which the modulating signal alters the duration of the transmitted pulse is **pulse-width modulation** {{< q "3-59H3" >}}.
- **Voice application:** When voice is transmitted via PWM, a standard-amplitude pulse is varied in **duration** by an amount proportional to the instantaneous voice waveform {{< q "3-59H6" >}}.

### 2. Pulse-Position Modulation (PPM — Varying Pulse Time of Occurrence)
**Pulse-position modulation (PPM)** keeps every pulse identical in both amplitude and fixed narrow duration—keeping average transmitter power low and uniform—and instead shifts the exact moment each pulse occurs slightly earlier or later relative to a reference clock. In a PPM system, the modulating signal varies **the time at which each pulse occurs** {{< q "3-59H5" >}}. This timing method is used in aircraft Mode C transponders to encode altitude and identification replies, as detailed in [ADF & Transponders]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}}).

| Method | What Varies With Modulation | What Remains Fixed |
| :--- | :--- | :--- |
| **PWM / PDM** (Pulse-Width / Duration) | **Pulse duration (width)** | Amplitude and repetition rate |
| **PPM** (Pulse-Position) | **Time at which each pulse occurs** | Amplitude and pulse duration |
| **PAM** (Pulse-Amplitude) | Pulse height (amplitude) | Duration and repetition rate |
| **PFM** (Pulse-Frequency) | Repetition rate (pulses per second) | Amplitude and pulse duration |

### 3. Pulse-Code Modulation (PCM) With Time-Division Multiplex (TDM)
In **Pulse-Code Modulation (PCM)**, an analog voice or sensor signal is sampled periodically (at least twice the highest audio frequency per the Nyquist criterion), quantized into binary numbers, and transmitted as digital pulses. To carry multiple separate voice conversations or telemetry streams over one RF channel, **Time-Division Multiplexing (TDM)** interleaves sequential time slots (`Ch 1 | Ch 2 | Ch 3 | Ch 4 | Ch 1 | ...`) one after another—complementing the digital coding schemes covered in [Coding and Multiplexing]({{< relref "/element-3/kt-83-coding-and-multiplexing.md" >}}).

If the receiver's clock drifts out of step with the transmitter's clock, incoming bits fall into the wrong channel slots and corrupt every stream. Accordingly, an essential factor in pulse-code modulation using time-division multiplex is **synchronization of transmit and receive clock pulse rates** {{< q "3-59H1" >}}.

{{< diagram src="diagrams/e3-kt59/pwm-ppm-pcm-waveforms.svg" caption="Pulse modulation gallery comparing PWM duration, PPM timing position, peak versus average pulse power, and TDM-PCM clock synchronization (3-59H1–3-59H6)." >}}

## Quick Exam Checkpoints

- **PWM vs. PPM:** **Pulse-width modulation (PWM)** varies **pulse duration**; **pulse-position modulation (PPM)** varies **the time at which each pulse occurs** (not repetition rate or amplitude).
- **Peak vs. Average Pulse Power:** Because pulsed transmitters operate at low duty cycles, **peak transmitter power** is normally much greater than **average power**.
- **TDM-PCM Requirement:** Reliable time-division multiplexed PCM depends on tight **synchronization of transmit and receive clock pulse rates**.

{{< pool-quiz >}}
