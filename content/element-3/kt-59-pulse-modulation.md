---
title: "Pulse Modulation"
element: 3
subelement: "H"
subelement_title: "Modulation"
key_topic: 59
weight: 59
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Rather than transmitting a continuous RF wave, **pulse modulation** systems concentrate energy into brief, high-intensity bursts separated by quiet resting intervals. Depending on which pulse parameter carries the message—height, width, timing, or rate—those waveforms adapt naturally to switching power and audio stages, aircraft transponders, marine and aviation radar transmitters, and multi-channel digital telemetry links.

## Four Analog Pulse Modulation Methods

A uniform train of RF pulses has four controllable parameters: amplitude, duration (width), timing position, and repetition rate. Comparing all four side by side makes each method's trade-offs immediate:

| Method | What Varies With Modulation | What Remains Fixed |
| :--- | :--- | :--- |
| **PWM / PDM** (Pulse-Width / Duration) | Pulse duration (width) | Amplitude and repetition rate |
| **PPM** (Pulse-Position) | Time at which each pulse occurs | Amplitude and pulse duration |
| **PAM** (Pulse-Amplitude) | Pulse height (amplitude) | Duration and repetition rate |
| **PFM** (Pulse-Frequency) | Repetition rate (pulses per second) | Amplitude and pulse duration |

### Pulse-Width Modulation (PWM)
Also called **Pulse-Duration Modulation (PDM)**, **PWM** keeps every pulse at constant amplitude and repetition rate while widening pulses on positive voice peaks and narrowing them during quiet or negative troughs. Any modulation scheme in which the modulating signal alters the duration of the transmitted pulse is **pulse-width modulation** {{< q "3-59H3" >}}; in other words, the modulating signal varies the pulse duration {{< q "3-59H2" >}}. When carrying voice via PWM, a standard-amplitude pulse is varied in duration in proportion to the instantaneous audio waveform {{< q "3-59H6" >}}.

### Pulse-Position Modulation (PPM)
Keeping every pulse identical in both amplitude and narrow duration—which holds average transmitter power low and uniform—**pulse-position modulation (PPM)** shifts each pulse slightly earlier or later relative to a reference clock. In a PPM system, the modulating signal varies the time at which each pulse occurs {{< q "3-59H5" >}}, a timing format used by aircraft Mode C transponders to encode altitude and identification replies (see [ADF & Transponders]({{< relref "/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md" >}})).

## From Analog Pulses to Digital Multiplexing: TDM-PCM

While PWM and PPM convey instantaneous voice or telemetry directly through analog pulse shapes, modern multichannel links convert each analog sample into a binary number and transmit the resulting pulse stream as **Pulse-Code Modulation (PCM)**. To carry several independent voice conversations or sensor streams over one RF channel, **Time-Division Multiplexing (TDM)** interleaves sequential time slots (`Ch 1 | Ch 2 | Ch 3 | Ch 4 | Ch 1 | ...`) one after another—complementing the digital coding schemes covered in [Coding and Multiplexing]({{< relref "/element-3/kt-83-coding-and-multiplexing.md" >}}). If the receiver's clock drifts out of step with the transmitter's clock, incoming bits land in the wrong channel slots and corrupt every stream; keeping the system usable therefore requires tight synchronization of transmit and receive clock pulse rates {{< q "3-59H1" >}}.

## Peak Power vs. Average Power in Pulse Systems

Whether a transmitter radiates analog pulses or digital radar bursts, firing a brief pulse separated by a long silent interval dramatically separates instantaneous peak power from average power. A radar magnetron or transponder that transmits for $1\ \mu\text{s}$ and rests for $999\ \mu\text{s}$ ($0.1\%$ duty cycle) can radiate tens of kilowatts at the pulse crest while averaging only tens of watts:

$$P_{\text{avg}} = P_{\text{peak}} \times \text{Duty Cycle} = P_{\text{peak}} \times \frac{\text{Pulse Width}}{\text{Pulse Repetition Period}}$$

Consequently, pulse modulation systems are characterized by **peak transmitter power** that is normally much greater than **average power** {{< q "3-59H4" >}}—a relationship applied quantitatively to shipboard pulse radar in [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}}) and [Power, Pulse Width, PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}).

{{< diagram src="diagrams/e3-kt59/pwm-ppm-pcm-waveforms.svg" caption="Pulse modulation gallery comparing PWM duration, PPM timing position, peak versus average pulse power, and TDM-PCM clock synchronization (3-59H1–3-59H6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| TDM-PCM requirement | Synchronize transmit and receive clock pulse rates | {{< q "3-59H1" >}} |
| PWM parameter varied | Modulating signal varies pulse duration | {{< q "3-59H2" >}}, {{< q "3-59H3" >}} |
| Peak vs. average power | Low duty cycle makes peak power much greater than average | {{< q "3-59H4" >}} |
| PPM parameter varied | Modulating signal varies when each pulse occurs | {{< q "3-59H5" >}} |
| PWM voice encoding | Constant-amplitude pulse varied in duration by audio | {{< q "3-59H6" >}} |

{{< pool-quiz >}}
