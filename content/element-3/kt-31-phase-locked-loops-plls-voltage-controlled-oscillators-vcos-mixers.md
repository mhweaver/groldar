---
title: "Phase Locked Loops (PLLs); Voltage Controlled Oscillators (VCOs); Mixers"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 31
weight: 31
status: "ai-reviewed"
summary: "Phase-locked loops (PLLs), varactor-tuned VCOs, direct digital synthesizers (DDS), broadband phase noise vs. spurs, and unfiltered mixer products."
questions:
  - "3-31D1"
  - "3-31D2"
  - "3-31D3"
  - "3-31D4"
  - "3-31D5"
  - "3-31D6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement D, Key Topic 31 — 3-31D1 through 3-31D6)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 9 — Introduction to Wave-Generation and Wave-Shaping Circuits (NAVEDTRA 14181)"

---

Older marine VHF and aircraft transceivers required a separate quartz crystal soldered into the circuit for every operating channel. Modern commercial radios tune across thousands of marine, aviation, and HF channels using a single stable crystal reference paired with a **frequency synthesizer**—either a **Phase-Locked Loop (PLL)** or a **Direct Digital Synthesizer (DDS)**—and translate received signals to a fixed intermediate frequency using an **RF mixer**. This chapter breaks down the building blocks of PLL and DDS synthesizers, contrasts their characteristic spectral impurities, and determines all four frequency products emerging from an unfiltered mixer.

## Phase-Locked Loops (PLLs) and Voltage-Controlled Oscillators (VCOs)

A **Phase-Locked Loop (PLL)** is an electronic closed-loop feedback control system (a servo loop) that locks a tunable RF oscillator precisely onto an exact multiple of a quartz crystal reference frequency.

### Core Three-Block Servo Loop
At its most fundamental level, a **phase-locked loop (PLL)** is a servo loop built from a phase detector, a low-pass filter, and a voltage-controlled oscillator (VCO) {{< q "3-31D6" >}}. (To synthesize multiple channels, a programmable digital [frequency divider]({{< relref "/element-3/kt-40-counters-dividers-converters.md" >}}) $\div N$ is inserted in the feedback path between the VCO output and the phase detector.)

Tracing one cycle around the loop shows how self-correction works:
1. **Phase Detector (Phase Comparator):** Compares the frequency and phase of the VCO output (or divided VCO output) against a crystal **frequency standard** and outputs a pulsating DC **error voltage** proportional to any phase mismatch.
2. **Low-Pass Loop Filter:** Smooths that pulsating error signal into a clean DC tuning voltage, removing high-frequency comparison pulses and stabilizing the servo loop.
3. **Voltage-Controlled Oscillator (VCO):** Applies that smoothed DC error voltage across a reverse-biased **varactor diode** inside the VCO's resonant tank circuit (discussed further with receiver [oscillators]({{< relref "/element-3/kt-43-oscillators.md" >}})), varying the varactor's capacitance to steer the VCO back onto the locked frequency.

In full, a circuit that compares the output of a VCO to a frequency standard and produces an error voltage to adjust the capacitance of a varactor diode controlling that VCO's frequency is called a **phase-locked loop** {{< q "3-31D2" >}}.

### Spectral Impurity of a PLL Synthesizer
No practical VCO or loop filter is completely noiseless. Thermal noise in the VCO tank, power-supply ripple, and tiny phase-detector jitter modulate the VCO across a continuous skirt of frequencies surrounding the desired carrier (phase noise). Those impurities around a phase-locked-loop carrier appear as **broadband noise** {{< q "3-31D4" >}}.

## Direct Digital Synthesizers (DDS)

Instead of steering an analog VCO with a varactor diode, a **Direct Digital Synthesizer (DDS)** constructs a sine wave numerically in real time, sample by sample.

Inside a DDS integrated circuit:
1. A high-speed reference clock drives a digital **phase accumulator** (a counter/phase register that steps through $0^\circ$ to $360^\circ$ by a programmable frequency tuning word on each clock cycle). *(Note: Some block-diagram summaries label this front-end block a "phase comparator.")*
2. A **sine look-up table (ROM)** translates each digital phase angle into its corresponding binary sine amplitude.
3. A **Digital-to-Analog Converter (DAC)** turns those binary words into a stair-stepped analog voltage waveform.
4. A **low-pass antialias filter** smooths away the high-frequency digital steps and clock-sampling aliases, leaving a clean analog sine wave capable of rapid frequency hopping.

Together, a phase comparator (accumulator), look-up table, DAC, and low-pass antialias filter form a **direct digital synthesizer** {{< q "3-31D1" >}}.

### Spectral Impurity of a DDS
Because a DDS builds its waveform from finite-bit quantized digital samples (phase truncation and DAC quantization errors repeating periodically), its unwanted spectral artifacts do *not* appear as smooth broadband noise—instead, they appear as sharp, distinct unwanted frequency spikes called **spurs at discrete frequencies** {{< q "3-31D5" >}}.

### PLL vs. DDS Quick Contrast

| Feature | Phase-Locked Loop (PLL) | Direct Digital Synthesizer (DDS) |
| :--- | :--- | :--- |
| **Core Building Blocks** | Phase detector + Low-pass filter + VCO (with varactor) | Phase comparator/accumulator + Look-up table + DAC + Low-pass antialias filter |
| **Tuning Mechanism** | Analog DC error voltage shifts VCO varactor capacitance | Digital tuning word changes numerical phase step size |
| **Signature Spectral Impurity** | **Broadband noise** (phase-noise skirt) | **Spurs at discrete frequencies** (truncation/DAC spurs) |

## From Synthesizer LO to RF Mixer: The Unfiltered Snapshot

Once a PLL or DDS produces a clean, channel-accurate **local oscillator (LO)** signal ($f_{\text{LO}}$), that signal feeds directly into the receiver's **RF mixer** alongside the incoming antenna signal ($f_{\text{RF}}$). Full heterodyning mechanics, overdrive distortion, and image-frequency math are covered in [Mixers]({{< relref "/element-3/kt-44-mixers.md" >}}); what matters here is the raw **unfiltered output snapshot** right at the mixer port before an IF bandpass filter cleans it up.

**Prior to any IF filtering**, four primary frequencies appear together: the **difference** ($|f_{\text{RF}} - f_{\text{LO}}|$), the original **LO** ($f_{\text{LO}}$), the original **RF** ($f_{\text{RF}}$), and the **sum** ($f_{\text{RF}} + f_{\text{LO}}$). *(Real balanced mixers suppress feedthrough, but the unfiltered nonlinear spectrum still includes all four terms.)*

For example, mixing $f_{\text{RF}} = 200\text{ MHz}$ with $f_{\text{LO}} = 150\text{ MHz}$ produces all four components at the unfiltered IF output—**50, 150, 200, and 350 MHz** {{< q "3-31D3" >}} ($200 - 150$, $150$, $200$, and $200 + 150$). Downstream, the IF bandpass filter selects the desired intermediate frequency (typically $50\text{ MHz}$) and strips away the other three.

{{< diagram src="diagrams/e3-kt31/pll-vs-dds-and-mixer.svg" caption="Block diagrams comparing a varactor-tuned PLL (broadband phase noise) and a DDS synthesizer (discrete spurs), alongside the four unfiltered RF mixer output products (3-31D1–3-31D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| PLL core blocks | Phase detector, low-pass filter, and VCO | {{< q "3-31D6" >}} |
| PLL error-voltage tuning | Compares VCO to standard; error voltage adjusts varactor | {{< q "3-31D2" >}} |
| PLL spectral impurity | Appears as broadband noise (phase noise) | {{< q "3-31D4" >}} |
| DDS block chain | Phase comparator, look-up table, DAC, low-pass filter | {{< q "3-31D1" >}} |
| DDS spectral impurity | Appears as spurs at discrete frequencies | {{< q "3-31D5" >}} |
| Unfiltered mixer output | Difference, LO, RF, and sum (50, 150, 200, 350 MHz) | {{< q "3-31D3" >}} |

{{< pool-quiz >}}
