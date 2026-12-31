---
title: "Frequency"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 11
weight: 11
status: "draft"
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

## Overview & Commercial Radio Context

Under FCC Parts 80 (Maritime) and 87 (Aviation), commercial radio technicians are legally responsible for verifying that transmitters stay strictly within tight frequency tolerances—often just a few parts per million (ppm)—and that unwanted harmonic emissions are properly suppressed so a shipboard MF/HF radio does not interfere with distant aviation or broadcast channels. This Key Topic builds effortless fluency in two essential RF bench calculations: **frequency counter time-base accuracy in parts per million (ppm)** and **integer harmonic frequencies**.

---

## Frequency Counter Accuracy: Parts Per Million (ppm)

Every digital frequency counter counts cycles of an unknown RF signal during an exact gate window governed by an internal crystal (or TCXO/OCXO/rubidium) reference oscillator called its **time base**. No physical crystal is infinitely accurate; temperature drift and aging introduce a tiny fractional error specified in **parts per million (ppm)**.

One **part per million** literally means $1$ error unit out of every $1{,}000{,}000$ units:

$$1\text{ ppm} = \frac{1}{1{,}000{,}000} = 10^{-6}$$

Here is the best mental-math shortcut in all of RF engineering: because $1\text{ Megahertz (MHz)} = 1{,}000{,}000\text{ Hz}$ ($10^6\text{ Hz}$), the million in **MHz** and the million in **ppm** cancel out completely!

$$\mathbf{\Delta f\ (\text{in Hz}) = f\ (\text{in MHz}) \times \text{Accuracy (in ppm)}}$$

Let's apply this one-line rule to every single benchmark frequency in the Element 3 pool (notice that $156.520\text{ MHz}$ is VHF Marine Channel 70 DSC, and $462.100\text{ MHz}$ is a classic UHF commercial/land-mobile frequency!):

1. **UHF $462{,}100{,}000\text{ Hz}$ ($462.1\text{ MHz}$) at $\pm 0.1\text{ ppm}$:**
   $$\Delta f = 462.1\text{ MHz} \times 0.1\text{ ppm} = \mathbf{46.21\text{ Hz}}$$ {{< q "3-11B1" >}}
   *(The actual transmit frequency could be anywhere from $462{,}099{,}953.79\text{ Hz}$ to $462{,}100{,}046.21\text{ Hz}$.)*

2. **UHF $462{,}100{,}000\text{ Hz}$ ($462.1\text{ MHz}$) at $\pm 1.0\text{ ppm}$:**
   $$\Delta f = 462.1\text{ MHz} \times 1.0\text{ ppm} = \mathbf{462.1\text{ Hz}}$$ {{< q "3-11B6" >}}

3. **VHF Marine Ch. 70 ($156{,}520{,}000\text{ Hz} = 156.52\text{ MHz}$) at $\pm 1.0\text{ ppm}$:**
   $$\Delta f = 156.52\text{ MHz} \times 1.0\text{ ppm} = \mathbf{156.52\text{ Hz}}$$ {{< q "3-11B4" >}}

4. **VHF Marine Ch. 70 ($156{,}520{,}000\text{ Hz} = 156.52\text{ MHz}$) at $\pm 10\text{ ppm}$:**
   $$\Delta f = 156.52\text{ MHz} \times 10\text{ ppm} = \mathbf{1{,}565.20\text{ Hz}}$$ {{< q "3-11B5" >}}

**Bench Calibration Insight:** To legally verify a commercial VHF marine transmitter whose FCC tolerance is $\pm 5\text{ ppm}$ or $\pm 10\text{ ppm}$, a service technician uses a frequency counter whose own time base is at least 5 to 10 times more accurate (such as a $\pm 0.1\text{ ppm}$ OCXO or GPS/rubidium-disciplined reference) so measurement uncertainty never masks an out-of-tolerance transmitter.

---

## Harmonics: Exact Integer Multiples of the Fundamental

Whenever a signal passes through a nonlinear circuit element (such as a Class C RF amplifier, diode mixer, or saturated transistor), the distorted waveform develops energy at exact integer multiples of the original (fundamental) frequency $f_1$:

$$f_n = n \times f_1 \quad (n = 1, 2, 3, 4, \dots)$$

* **1st harmonic ($n = 1$):** The fundamental frequency itself ($1 \times f$).
* **2nd harmonic ($n = 2$):** Exactly **twice** the fundamental frequency ($2 \times f$).
* **3rd harmonic ($n = 3$):** Exactly **three times** the fundamental frequency ($3 \times f$).

Let's check the two classic marine/MF-HF harmonic calculations from the exam:

* **MF/LF Beacon Frequency ($380\text{ kHz}$):** The second harmonic of $380\text{ kHz}$ is:
  $$f_2 = 2 \times 380\text{ kHz} = \mathbf{760\text{ kHz}}$$ {{< q "3-11B2" >}}
  *(Notice that $760\text{ kHz}$ lands squarely inside the AM standard broadcast band—showing why harmonic filtering on marine MF/LF transmitters matters!)*

* **Marine HF SSB Calling/Working Channel ($4{,}146\text{ kHz}$):** The second harmonic of $4{,}146\text{ kHz}$ is:
  $$f_2 = 2 \times 4{,}146\text{ kHz} = \mathbf{8{,}292\text{ kHz}}$$ {{< q "3-11B3" >}}
  *(And notice the distractors: $2{,}073\text{ kHz}$ is half the frequency, while $12{,}438\text{ kHz}$ is the third harmonic, $3 \times 4{,}146\text{ kHz}$.)*

{{< diagram src="diagrams/e3-kt11/ppm-and-harmonics.svg" caption="Frequency counter ppm uncertainty window around 156.520 MHz (±1 ppm = ±156.52 Hz; ±10 ppm = ±1,565.20 Hz) and harmonic integer multiples of 4,146 kHz (3-11B1–3-11B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Decimal & Unit Shifts on PPM:** Always convert the frequency reading to **MHz** first (move the decimal 6 places left: $462{,}100{,}000\text{ Hz} \rightarrow 462.1\text{ MHz}$), then multiply by ppm to get **Hz**. Watch out for look-alike distractors like `46.21 MHz` vs. `46.21 Hz`, or transposed digits like `165.2 Hz` / `146.52 Hz` instead of `156.52 Hz` / `1565.20 Hz`!
- **"Second Harmonic" Means $\times 2$, Not $\times 3$:** In RF and acoustics, the fundamental is the 1st harmonic, so the **2nd harmonic** is always **$2 \times f$** (`3-11B2`, `3-11B3`), not $3 \times f$ (which would be the 3rd harmonic, or "second overtone" in music).

{{< pool-quiz >}}
