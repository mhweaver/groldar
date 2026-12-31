---
title: "Pulse Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 59
weight: 59
status: "draft"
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

## Overview & Commercial Radio Context

Instead of transmitting a continuous sine-wave RF carrier, **pulse modulation** systems chop transmission into brief, high-energy bursts separated by quiet resting intervals. Pulse techniques power everything from aircraft ATCRBS/Mode C transponders (**Pulse-Position Modulation**), high-efficiency Class D audio and switching regulators (**Pulse-Width Modulation**), marine/aviation radar transmitters, and multi-channel digital telephone/telemetry links (**Pulse-Code Modulation with Time-Division Multiplexing**). This Key Topic distinguishes **PWM**, **PPM**, and **TDM-PCM** cleanly and explains the dramatic ratio between **peak power** and **average power** in pulsed transmitters.

---

## Peak Power vs. Average Power in Pulse Systems

Because a pulsed RF transmitter (such as a radar magnetron or aircraft DME/transponder) fires an intense burst of RF energy for only a tiny fraction of each cycle—say $1\ \mu\text{s}$ ON followed by $999\ \mu\text{s}$ OFF (a $0.1\%$ duty cycle)—its transmitter tube or transistor can emit massive instantaneous **peak power** (tens of kilowatts!) while cooling off during the long resting interval so its **average power** stays tiny (just tens of watts!).

$$P_{\text{avg}} = P_{\text{peak}} \times \text{Duty Cycle} = P_{\text{peak}} \times \frac{\text{Pulse Width}}{\text{Pulse Repetition Period}}$$

Accordingly, **the best description of a pulse modulation system is that the peak transmitter power is normally much greater than the average power** {{< q "3-59H4" >}}.

---

## Three Core Pulse Modulation Methods: PWM, PPM, and TDM-PCM

### 1. Pulse-Width Modulation (PWM — Varying Pulse *Duration*)
Also called **Pulse-Duration Modulation (PDM)**, **PWM** holds every pulse at the exact same constant height (amplitude) and constant start rate, while stretching or shrinking how long each pulse stays ON in direct proportion to the instantaneous voltage of the voice or control waveform:
- Loud positive voice peak $\rightarrow$ **wide (long-duration)** pulse.
- Quiet / negative voice trough $\rightarrow$ **narrow (short-duration)** pulse.

Three Element 3 questions reinforce this single crystal-clear concept:
- **In a pulse-width modulation system, the modulating signal varies the pulse duration** {{< q "3-59H2" >}}.
- **Pulse-width modulation is the type of modulation in which the modulating signal varies the duration of the transmitted pulse** {{< q "3-59H3" >}}.
- **One way voice is transmitted in a pulse-width modulation system is that a standard pulse is varied in duration by an amount depending on the voice waveform at that instant** {{< q "3-59H6" >}}.

### 2. Pulse-Position Modulation (PPM — Varying Pulse *Time of Occurrence*)
Now keep every pulse identical in *both* amplitude AND narrow duration—so transmitter power stays super lean and uniform—and instead slide the exact **timing moment** when each pulse fires slightly earlier or later relative to a reference clock tick!
- Formally, **in a pulse-position modulation system, the modulating signal varies the time at which each pulse occurs** {{< q "3-59H5" >}}.
- *(Aviation Link: You will see PPM again in Subelement K, Key Topic 71 `3-71K5`, where Mode C aircraft transponders encode altitude and squawk codes using pulse-position timing!)*

### 3. Pulse-Code Modulation (PCM) With Time-Division Multiplex (TDM)
In **Pulse-Code Modulation (PCM)**, an analog voice or sensor signal is sampled periodically (at least $2\times$ the highest audio frequency per Nyquist), quantized into binary numbers, and transmitted as crisp digital `1`/`0` pulse words. To pack dozens of separate voice conversations or telemetry streams onto one single radio channel or microwave link, **Time-Division Multiplexing (TDM)** interleaves tiny sequential time slots (`Ch 1 | Ch 2 | Ch 3 | Ch 4 | Ch 1 | ...`) one after another in rapid succession.

What happens if the receiver's clock drifts even slightly out of step with the transmitter's clock? Every channel's bits spill into the wrong time slot, turning every conversation into total gibberish! Therefore, **an important factor in pulse-code modulation using time-division multiplex is synchronization of transmit and receive clock pulse rates** {{< q "3-59H1" >}}.

{{< diagram src="diagrams/e3-kt59/pwm-ppm-pcm-waveforms.svg" caption="Pulse modulation gallery comparing PWM duration, PPM timing position, peak versus average pulse power, and TDM-PCM clock synchronization (3-59H1–3-59H6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Width = Duration; Position = Time of Occurrence:**
  - **PWM (`3-59H2`, `3-59H3`, `3-59H6`):** Varies pulse **duration** (not amplitude or frequency!).
  - **PPM (`3-59H5`):** Varies **the time at which each pulse occurs** (not duration or pulses per second!).
- **Peak vs. Average Pulse Power (`3-59H4`):** Because pulses have low duty cycles, **peak power is normally MUCH GREATER than average power** (never just "twice as high" or "slightly above"!).

{{< pool-quiz >}}
