---
title: "Receiving Systems"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 19
weight: 19
status: "fact-checked"
summary: "Shipboard microwave radar receiver architecture: no front-end RF power amp, logarithmic non-saturating IF, video amp to display, and digital decision thresholds."
questions:
  - "8-19C1"
  - "8-19C2"
  - "8-19C3"
  - "8-19C4"
  - "8-19C5"
  - "8-19C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

Operating in the 3 GHz or 9.4 GHz SHF spectrum makes **RADAR receivers structurally similar to microwave receivers** {{< q "8-19C3" >}}. Within microseconds of a multi-kilowatt transmit burst, a marine radar receiver must detect a picowatt echo off a small wooden boat 20 miles away without overloading on a reflection from a steel vessel a few hundred yards off the beam. That extreme dynamic range and microwave operating band dictate a distinct superheterodyne architecture: no RF front-end amplifier, a diode mixer coupled straight to the duplexer, a logarithmic IF strip that resists saturation, a video amplifier feeding the display, and—in digital receivers—binary decision circuitry.

## Microwave Front End Without an RF Amplifier

In a standard VHF or HF communications receiver ([Element 3 Subelement F]({{< relref "/element-3/subelement-f/_index.md" >}})), a low-noise RF preamplifier sits ahead of the first mixer to establish the system noise figure. Classic shipboard microwave radar receivers, however, omit a front-end RF amplifier altogether: early microwave amplifier tubes introduced more noise than a passive silicon point-contact crystal diode, and any active front-end stage sat directly exposed to magnetron leakage spikes passing the TR tube.

Instead, incoming microwave echoes leave the TR duplexer and enter the passive crystal [mixer]({{< relref "/element-8/kt-20-mixers.md" >}}) directly, which adds a few decibels of *conversion loss* rather than gain:

* **No front-end amplification:** Because there is no preamplifier ahead of the mixer, **the front end of the RADAR receiver does not provide any amplification to the RADAR signal** {{< q "8-19C1" >}}. Downstream [IF amplification]({{< relref "/element-8/kt-22-amplifiers.md" >}}) provides the receiver's gain over a *wide* bandwidth (often 10–20 MHz) to preserve fast microsecond pulse edges rather than a narrow voice passband.
* **No RF power amplifier:** A shipboard radar receiver handles microvolt echoes rather than transmitter output power, so an **RF power amplifier does not exist** inside a RADAR receiver {{< q "8-19C6" >}}.

## Logarithmic Receivers, Video Amplifiers, and Digital Decision Circuitry

### Logarithmic Receivers and Dynamic Range
A nearby steel breakwater or heavy rain squall can reflect an echo $1{,}000{,}000$ times stronger in power ($60\text{ dB}$)—with total scene dynamic ranges often reaching $60\text{–}100\text{ dB}$—than a small harbor buoy. In an ordinary *linear* amplifier, that strong close-in return drives the stage into saturation and clips the waveform flat, masking weaker targets embedded in rain or sea clutter.

A **logarithmic receiver**—built from cascaded log-IF detector/amplifier stages—applies high gain to weak distant echoes while compressing massive close-in returns logarithmically. Across their wide operating range, **logarithmic receivers cannot be saturated** {{< q "8-19C2" >}} (though a direct magnetron blast can still physically damage front-end components if the TR tube fails).

### Video Amplifier to the Display
Once the IF strip amplifies the 30 MHz or 60 MHz echoes and the second (video) detector strips off the IF carrier to recover baseband DC target pulses ("video"), a broadband output stage boosts those pulses and combines them with range rings and brightness controls before driving the CRT cathode or display digitizer. Accordingly, **the video amplifier is the section of the receiving system that sends signals to the display system** {{< q "8-19C4" >}}, rather than the IF strip or an audio stage.

### Analog vs. Digital Receivers
An analog radar receiver passes a continuous range of target echo voltages to the CRT electron gun, leaving the operator to distinguish weak returns from background receiver noise by eye. A **digital radar receiver** samples the video and evaluates it against threshold comparators to classify targets cleanly into binary states: **the main difference between an analog and a digital receiver is the presence of decision circuitry to distinguish between "on" and "off" signal levels** {{< q "8-19C5" >}}.

{{< diagram src="diagrams/e8-kt19/radar-receiver-architecture.svg" caption="Shipboard microwave RADAR receiver architecture showing superheterodyne chain, no front-end RF power amp (8-19C1, C6), logarithmic non-saturating IF (8-19C2), video amp to display (8-19C4), and digital decision circuitry (8-19C5)." >}}

## Quick Exam Checkpoints

- **Microwave front end:** RADAR receivers resemble **microwave receivers** {{< q "8-19C3" >}}, **provide no front-end amplification** ahead of the mixer {{< q "8-19C1" >}}, and **contain no RF power amplifier** {{< q "8-19C6" >}}.
- **IF bandwidth vs. communications:** Radar IF strips use high gain and **wide** bandwidth (up to 10–20 MHz) to pass sharp microsecond pulses without distortion, not narrow bandwidth.
- **Logarithmic compression:** Logarithmic receivers **cannot be saturated** across normal target dynamic range {{< q "8-19C2" >}} (distinct from physical damage if TR protection fails).
- **Display feed and digitization:** The **video amplifier** drives the display system {{< q "8-19C4" >}}, and a digital receiver adds **decision circuitry** to separate "on" and "off" signal levels {{< q "8-19C5" >}}.

{{< pool-quiz >}}
