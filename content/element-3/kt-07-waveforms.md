---
title: "Waveforms"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 7
weight: 7
status: "draft"
summary: "Generating a 360-degree sine wave from uniform circular motion, square wave symmetry and odd harmonics, and sawtooth rise/fall times with all harmonics."
questions:
  - "3-7A1"
  - "3-7A2"
  - "3-7A3"
  - "3-7A4"
  - "3-7A5"
  - "3-7A6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement A, Key Topic 7 — 3-7A1 through 3-7A6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Sinusoidal Waveforms"
  - "U.S. Navy NEETS Module 16: Introduction to Test Equipment (NAVEDTRA 14188), Waveforms & Harmonic Analysis"
---

## Overview & Commercial Radio Context

Inside a commercial radio or shipboard radar, signals take three classic periodic shapes: **sine waves** (pure RF carriers, local oscillators, AC mains power), **square waves** (digital clocks, microcontroller buses, switching regulators, multivibrators), and **sawtooth waves** (oscilloscope horizontal sweeps and analog radar range sweeps). Thanks to Joseph Fourier's theorem, *any* repetitive non-sinusoidal waveform can be decomposed into—or synthesized from—a sum of pure sine waves at integer multiples of the base (fundamental) frequency called **harmonics**. Knowing how sine, square, and sawtooth waves are defined geometrically and harmonically explains why digital clock lines radiate broadband RF interference and why overdriven RF amplifiers produce harmonic distortion that violates FCC emission limits.

---

## The Sine Wave and Circular Motion

A pure **sine wave** is the cleanest possible periodic signal: it contains energy at *only one* frequency (the fundamental, with zero harmonics). Physically, it is the natural waveform produced when a wire loop rotates at a steady angular speed inside a uniform magnetic field (an ideal AC generator).

Geometrically, **a sine wave is a wave whose amplitude at any given instant can be represented by the projection of a point on a wheel rotating at a uniform speed** {{< q "3-7A1" >}}. Imagine fixing a glowing peg to the rim of a bicycle wheel spinning steadily counterclockwise and shining a light horizontally from the side so the peg casts a shadow up and down on a vertical wall. As the wheel turns:
- At **$0^\circ$** (3 o'clock): height $= 0$ (rising).
- At **$90^\circ$** (12 o'clock): height $= +\text{Peak}$ ($\sin 90^\circ = +1$).
- At **$180^\circ$** (9 o'clock): height $= 0$ (falling).
- At **$270^\circ$** (6 o'clock): height $= -\text{Peak}$ ($\sin 270^\circ = -1$).
- At **$360^\circ$** (back to 3 o'clock): height $= 0$, completing the cycle.

Because one complete revolution of a circle spans 360 degrees (or $2\pi$ radians), **there are 360 degrees in one complete sine wave cycle** {{< q "3-7A2" >}}. Plotting the vertical height of that rotating point against angle $\theta$ produces the equation $v(\theta) = V_{\text{peak}} \sin(\theta)$.

{{< diagram src="diagrams/e3-kt07/rotating-vector-sine.svg" caption="Figure 1. Uniform circular motion projected horizontally onto a 0°–360° time axis generates a pure sine wave cycle (3-7A1, 3-7A2)." >}}

---

## Square Waves and Odd Harmonics

In digital logic and switching circuits, signals do not glide smoothly like sine waves—they snap sharply between two discrete voltage rails (such as $0\text{ V}$ and $+5\text{ V}$, or $-V$ and $+V$). Formally, **a square wave is a wave that abruptly changes back and forth between two voltage levels and stays at these levels for equal amounts of time** {{< q "3-7A4" >}} (a 50% duty cycle).

Why do fast digital clock lines cause nasty RF interference (EMI) across VHF and UHF receivers? Fourier analysis provides the answer: sharp vertical transitions require high-frequency energy. Specifically, **a square wave is made up of sine waves of the fundamental frequency and all the odd harmonics** {{< q "3-7A3" >}} ($f, 3f, 5f, 7f, 9f, \dots$), with each odd harmonic's amplitude falling off as $\frac{1}{n}$:

$$v_{\text{square}}(t) = \frac{4V}{\pi} \left( \sin(\omega t) + \frac{1}{3}\sin(3\omega t) + \frac{1}{5}\sin(5\omega t) + \frac{1}{7}\sin(7\omega t) + \dots \right)$$

Because a symmetric square wave has identical positive and negative half-cycles (half-wave symmetry), all **even harmonics** ($2f, 4f, 6f, \dots$) completely cancel out! Every added odd harmonic sharpens the vertical rising/falling edges and flattens the horizontal top and bottom plateaus.

*(RF Bench Connection: This is also why clipping an audio or RF sine wave symmetrically on both top and bottom peaks—like overdriving a push-pull amplifier—flattens the wave toward a square shape and generates strong 3rd, 5th, and 7th odd-order harmonics.)*

---

## Sawtooth Waves and All Harmonics (Even + Odd)

Unlike a symmetric square wave, a **sawtooth wave** is distinctly asymmetric in time: **a sawtooth wave is characterized by a rise time significantly faster than the fall time (or vice versa)** {{< q "3-7A6" >}}. For instance, a classic oscilloscope or radar CRT sweep ramp rises slowly and linearly across the screen to move the electron beam at constant velocity from left to right, then snaps abruptly back to zero ("retrace" or "flyback") to start the next sweep—or rises instantaneously and decays linearly in the reverse orientation.

Because a sawtooth wave lacks the mirror symmetry of a square wave, its even harmonics do *not* cancel out. Consequently, **a sawtooth wave is made up of sine waves at the fundamental frequency and all the harmonics** {{< q "3-7A5" >}}—both **even and odd** ($f, 2f, 3f, 4f, 5f, \dots$), with amplitudes decreasing as $\frac{1}{n}$:

$$v_{\text{sawtooth}}(t) \propto \sin(\omega t) - \frac{1}{2}\sin(2\omega t) + \frac{1}{3}\sin(3\omega t) - \frac{1}{4}\sin(4\omega t) + \dots$$

### Waveform Harmonic Cheat Sheet

| Waveform | Time-Domain Shape | Harmonic Composition | Common Radio / Radar Use |
| :--- | :--- | :--- | :--- |
| **Sine Wave** | Smooth projection of uniform circular rotation ($360^\circ$/cycle) | Fundamental ($f$) **only** | Pure RF carriers, VFO/LO signals, AC power |
| **Square Wave** | Abrupt switch between two levels; equal dwell time (50% duty) | Fundamental + **all odd harmonics** ($f, 3f, 5f, \dots$) | Digital clocks, astable multivibrators, logic buses |
| **Sawtooth Wave** | Asymmetric ramp: rise time much faster than fall time (or vice versa) | Fundamental + **all harmonics (even & odd)** ($f, 2f, 3f, 4f, \dots$) | Oscilloscope horizontal sweep, CRT radar time base |

{{< diagram src="diagrams/e3-kt07/waveform-harmonic-gallery.svg" caption="Figure 2. Time-domain waveforms paired with frequency spectra: sine wave (1f only), symmetric square wave (odd harmonics only), and asymmetric sawtooth wave (all even and odd harmonics) (3-7A3 through 3-7A6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Square vs. Sawtooth Harmonics:** **Square** = fundamental + **odd** harmonics {{< q "3-7A3" >}}. **Sawtooth** = fundamental + **all** harmonics (both even and odd {{< q "3-7A5" >}}). Easy memory hook: **S**quare has **S**ymmetry (cancels evens, leaves odds); **Saw**tooth is asymmetric (needs **all** teeth—even and odd!).
- **Sawtooth Rise/Fall Description:** Don't worry whether the rise or fall is the fast edge—either way ("rise time significantly faster than the fall time, or vice versa") defines a **sawtooth wave** {{< q "3-7A6" >}}.
- **Square Wave Symmetry:** A true square wave stays at its two voltage levels for **equal amounts of time** {{< q "3-7A4" >}}. (If the dwell times are unequal, it is called a rectangular or pulse wave, not a square wave.)

{{< pool-quiz >}}
