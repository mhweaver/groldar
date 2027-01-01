---
title: "Subelement C: Receiving Systems"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
weight: 3
status: "draft"
summary: "Following faint returning radar echoes from the duplexer to the video output—linking crystal mixers, AFC-locked local oscillators, logarithmic IF strips, Sea Clutter (STC), clean power, and clutter rejection."
sources:
  - "2009 FCC Commercial Element 8 Question Pool (updated 6 March 2024; Subelement C: Key Topics 19–28)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"
---

Microseconds after the transmitter sends a high-power microwave pulse out to sea, the **receiving system** must detect echoes measuring billionths of a watt returning from buoys, small boats, and distant coastlines—while refusing to saturate on nearby cliffs or drown in breaking ocean waves. Subelement C (**Key Topics 19 through 28**) traces that superheterodyne microwave signal chain from the duplexer port straight to the display video bus.

## How the Pieces Connect

Walk through the receiver block by block to see how every stage compensates for the harsh realities of microwave radar:

### 1. Immediate Down-Conversion and Frequency Lock (KT 19, KT 20, KT 21, KT 24)
Unlike HF or VHF communications receivers, classic shipboard marine radars omit a high-power RF front-end amplifier and route weak microwave echoes straight from the duplexer into a low-noise **first-detector mixer** built from silicon crystal or PIN diodes ([Receiving Systems]({{< relref "/element-8/kt-19-receiving-systems.md" >}}), [Mixers]({{< relref "/element-8/kt-20-mixers.md" >}}); Figure 8A1 Block 49 and Figure 8C9). That mixer beats the echo against a microwave **local oscillator**—either a cavity-tuned **reflex klystron** (Figure 8A1 Block 48) or a solid-state **Gunn diode** ([Local Oscillators]({{< relref "/element-8/kt-21-local-oscillators.md" >}})).

Because a high-power cavity magnetron drifts in frequency as it warms up or ages, a fixed local oscillator would quickly drift outside the IF passband and blind the radar. **Automatic Frequency Control (AFC)** ([Automatic Frequency Control - AFC]({{< relref "/element-8/kt-24-automatic-frequency-control-afc.md" >}}); Block 50) closes that loop: a discriminator compares a tiny sample of the magnetron pulse against the local oscillator and continuously steers the LO's repeller or tuning voltage so the difference stays locked on the exact IF center frequency.

### 2. Gain Without Saturation — IF Strip, STC, and Video Detection (KT 22, KT 23, KT 25)
Once down-converted to a **30 MHz or 60 MHz Intermediate Frequency**, the **IF amplifier strip** ([Amplifiers]({{< relref "/element-8/kt-22-amplifiers.md" >}})) supplies roughly **120 dB of voltage gain** while adapting its bandwidth to the operator's range scale—wider to pass crisp short-range pulses cleanly, narrower to reject noise on long-range pulses. Because a steel container ship half a mile away returns millions of times more power than a wooden skiff nearby, marine radar IF strips rely on **logarithmic amplification** and AGC/IAGC so gigantic targets do not saturate the receiver and wipe out small echoes right beside them.

Even with logarithmic gain, wave tops surrounding the ship create a bright patch in the center of the scope. **Sensitivity Time Control (STC)** ([Sea Clutter - STC]({{< relref "/element-8/kt-25-sea-clutter-stc.md" >}})) solves that geometric problem in time: synchronized to the transmit pulse, it suppresses receiver gain right at zero range and smoothly restores full sensitivity as range increases, clearing close-in **sea clutter** without erasing distant ships. Finally, the **second (diode) detector** recovers the pulse envelope and drives a **broadband video amplifier** using inductive peaking to keep pulse edges sharp ([Detectors - Video Amplifiers]({{< relref "/element-8/kt-23-detectors-video-amplifiers.md" >}})), where target video combines with range markers, brilliance, and contrast—while keeping azimuth resolver signals on a completely separate path.

### 3. Power Integrity, Noise Diagnostics, and Clutter Defenses (KT 26, KT 27, KT 28)
A high-gain microwave receiver is unforgiving of dirty power or external interference. [Power Supplies]({{< relref "/element-8/kt-26-power-supplies.md" >}}) examines receiver **switching power supplies**—line isolation safety, buck-converter regulation, MOSFET gate drive, and waveform/comparator checks (official **Figures 8C10 and 8C11**). [Interference Issues]({{< relref "/element-8/kt-27-interference-issues.md" >}}) connects internal **thermal noise**, external weather/sea return, erratic LCD intensity, and cross-coupled shipboard radio interference to systematic isolation fixes. [Miscellaneous]({{< relref "/element-8/kt-28-miscellaneous.md" >}}) rounds out the receiver with specialized protections and processing—ion-discharge TR protection, RF attenuator placement, glint faults, and **Moving Target Indication (MTI)** Doppler cancellation that filters out stationary echoes.

## What to Keep in Mind While Studying

Compare Subelement C directly with the communications receivers in [Element 3 Subelement F]({{< relref "/element-3/subelement-f/_index.md" >}}): the superheterodyne backbone is identical, yet every difference—no RF preamplifier, magnetron-tracking AFC, logarithmic IF strips, and range-ramped STC—exists specifically because radar handles pulsed microwave echoes across extreme dynamic ranges. Clean video leaving Key Topic 23 feeds straight into [Subelement D]({{< relref "/element-8/subelement-d/_index.md" >}}).
