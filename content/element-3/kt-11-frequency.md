---
title: "Frequency"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 11
weight: 11
status: "fact-checked"
summary: "Frequency counter accuracy in parts per million (MHz × ppm = Hz), period/frequency conversion, and harmonic integer multiples."
questions:
  - "3-11B1"
  - "3-11B2"
  - "3-11B3"
  - "3-11B4"
  - "3-11B5"
  - "3-11B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 11 — 3-11B1 through 3-11B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Frequency & Harmonics"
---

Under FCC Parts 80 (Maritime) and 87 (Aviation), commercial radio technicians verify that transmitters remain within tight frequency tolerances—often just a few parts per million (ppm)—and that unwanted harmonic emissions are suppressed so shipboard MF/HF transmissions do not interfere with adjacent services. This chapter covers two core RF bench calculations: **frequency counter time-base accuracy in parts per million (ppm)** and **integer harmonic frequencies**.

## Frequency Counter Accuracy: Parts Per Million (ppm)

Every digital frequency counter counts cycles of an unknown RF signal during an exact gate window governed by an internal crystal (or TCXO/OCXO/rubidium) reference oscillator called its **time base**. No physical crystal is infinitely accurate; temperature drift and aging introduce a tiny fractional error specified in **parts per million (ppm)**.

One **part per million** literally means $1$ error unit out of every $1{,}000{,}000$ units:

$$1\text{ ppm} = \frac{1}{1{,}000{,}000} = 10^{-6}$$

Because $1\text{ Megahertz (MHz)} = 1{,}000{,}000\text{ Hz}$ ($10^6\text{ Hz}$), the factor of $10^6$ in **MHz** and the $10^{-6}$ in **ppm** cancel out completely:

$$\mathbf{\Delta f\ (\text{in Hz}) = f\ (\text{in MHz}) \times \text{Accuracy (in ppm)}}$$

Applying this rule to representative commercial benchmark frequencies—including $156.520\text{ MHz}$ (in the VHF marine band, $5\text{ kHz}$ below Channel 70 DSC at $156.525\text{ MHz}$) and $462.100\text{ MHz}$ (a UHF commercial/land-mobile frequency)—yields:

1. **UHF $462{,}100{,}000\text{ Hz}$ ($462.1\text{ MHz}$) at $\pm 0.1\text{ ppm}$:**
   $$\Delta f = 462.1\text{ MHz} \times 0.1\text{ ppm} = \mathbf{46.21\text{ Hz}}$$ {{< q "3-11B1" >}}
   *(The actual transmit frequency could be anywhere from $462{,}099{,}953.79\text{ Hz}$ to $462{,}100{,}046.21\text{ Hz}$.)*

2. **UHF $462{,}100{,}000\text{ Hz}$ ($462.1\text{ MHz}$) at $\pm 1.0\text{ ppm}$:**
   $$\Delta f = 462.1\text{ MHz} \times 1.0\text{ ppm} = \mathbf{462.1\text{ Hz}}$$ {{< q "3-11B6" >}}

3. **VHF marine-band $156{,}520{,}000\text{ Hz}$ ($156.52\text{ MHz}$) at $\pm 1.0\text{ ppm}$:**
   $$\Delta f = 156.52\text{ MHz} \times 1.0\text{ ppm} = \mathbf{156.52\text{ Hz}}$$ {{< q "3-11B4" >}}

4. **VHF marine-band $156{,}520{,}000\text{ Hz}$ ($156.52\text{ MHz}$) at $\pm 10\text{ ppm}$:**
   $$\Delta f = 156.52\text{ MHz} \times 10\text{ ppm} = \mathbf{1{,}565.20\text{ Hz}}$$ {{< q "3-11B5" >}}

**Bench Calibration Insight:** To legally verify a commercial VHF marine transmitter whose FCC tolerance is $\pm 5\text{ ppm}$ or $\pm 10\text{ ppm}$, a service technician uses a frequency counter whose own time base is at least 5 to 10 times more accurate (such as a $\pm 0.1\text{ ppm}$ OCXO or GPS/rubidium-disciplined reference) so measurement uncertainty never masks an out-of-tolerance transmitter.

Keeping the carrier centered inside its assigned channel is only half the spectrum check; technicians must also confirm that the transmitter is not radiating strong multiples of that carrier onto distant services.

## Harmonics: Exact Integer Multiples of the Fundamental

As introduced in [Waveforms]({{< relref "/element-3/kt-07-waveforms.md" >}}), whenever a signal passes through a nonlinear circuit element (such as a Class C RF amplifier, diode mixer, or saturated transistor), the distorted waveform develops energy at exact integer multiples of the original (fundamental) frequency $f_1$:

$$f_n = n \times f_1 \quad (n = 1, 2, 3, 4, \dots)$$

* **1st harmonic ($n = 1$):** The fundamental frequency itself ($1 \times f$).
* **2nd harmonic ($n = 2$):** Exactly **twice** the fundamental frequency ($2 \times f$).
* **3rd harmonic ($n = 3$):** Exactly **three times** the fundamental frequency ($3 \times f$).

Two marine MF/HF harmonic examples illustrate this rule (harmonic suppression is equally critical before signals reach an antenna, where physical length and resonance follow the inverse frequency-wavelength relation covered in [Frequency and Bandwidth]({{< relref "/element-3/kt-65-frequency-and-bandwidth.md" >}})):

* **MF/LF Beacon Frequency ($380\text{ kHz}$):** The second harmonic of $380\text{ kHz}$ is:
  $$f_2 = 2 \times 380\text{ kHz} = \mathbf{760\text{ kHz}}$$ {{< q "3-11B2" >}}
  *(Because $760\text{ kHz}$ lands squarely inside the AM standard broadcast band, marine MF/LF transmitters require effective harmonic filtering.)*

* **Marine HF SSB Calling/Working Channel ($4{,}146\text{ kHz}$):** The second harmonic of $4{,}146\text{ kHz}$ is:
  $$f_2 = 2 \times 4{,}146\text{ kHz} = \mathbf{8{,}292\text{ kHz}}$$ {{< q "3-11B3" >}}
  *(By comparison, $2{,}073\text{ kHz}$ is half the frequency, while $12{,}438\text{ kHz}$ is the third harmonic, $3 \times 4{,}146\text{ kHz}$.)*

{{< diagram src="diagrams/e3-kt11/ppm-and-harmonics.svg" caption="Frequency counter ppm uncertainty window around 156.520 MHz (±1 ppm = ±156.52 Hz; ±10 ppm = ±1,565.20 Hz) and harmonic integer multiples of 4,146 kHz (3-11B1–3-11B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| 462.1 MHz at ±0.1 ppm | $\text{MHz} \times \text{ppm} = \text{Hz}$ (**46.21 Hz**) | {{< q "3-11B1" >}} |
| 2nd harmonic of 380 kHz | $2 \times f_1 = \mathbf{760\text{ kHz}}$ | {{< q "3-11B2" >}} |
| 2nd harmonic of 4,146 kHz | $2 \times f_1 = \mathbf{8{,}292\text{ kHz}}$ | {{< q "3-11B3" >}} |
| 156.52 MHz at ±1.0 ppm | $156.52 \times 1.0 = \mathbf{156.52\text{ Hz}}$ | {{< q "3-11B4" >}} |
| 156.52 MHz at ±10 ppm | $156.52 \times 10 = \mathbf{1{,}565.20\text{ Hz}}$ | {{< q "3-11B5" >}} |
| 462.1 MHz at ±1.0 ppm | $462.1 \times 1.0 = \mathbf{462.1\text{ Hz}}$ | {{< q "3-11B6" >}} |

{{< pool-quiz >}}
