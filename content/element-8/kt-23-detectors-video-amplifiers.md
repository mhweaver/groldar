---
title: "Detectors - Video Amplifiers"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 23
weight: 23
status: "fact-checked"
summary: "RADAR second (diode) detector, broadband video amplifier location and inputs (range, brilliance, contrast — not resolver), and inductive peaking compensation."
questions:
  - "8-23C1"
  - "8-23C2"
  - "8-23C3"
  - "8-23C4"
  - "8-23C5"
  - "8-23C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

At the output of the 30 MHz or 60 MHz IF strip, each returning echo is still a brief burst of high-frequency IF cycles. Because a bridge CRT or digital display requires baseband DC voltage pulses rather than raw IF carrier, the **second (video) detector** extracts the pulse envelope and hands it off to the **broadband video amplifier** to build the final brightness drive for the indicator.

## The Second (Video) Detector & Video Amplifier Placement

1. **Second (video) detector circuit:** Like an AM envelope demodulator ([Detectors]({{< relref "/element-3/kt-48-detectors.md" >}})), a pulse-modulated radar IF echo carries target amplitude in its **envelope**. Rectifying the IF burst and filtering away the 30 MHz or 60 MHz carrier leaves clean baseband video pulses, which is why pulse radar uses a **diode detector** as its video (second) detector {{< q "8-23C6" >}} rather than an FM discriminator or ratio detector.
2. **Signal-chain location:** Following the superheterodyne path from front end to indicator (`Mixer` $\rightarrow$ `IF Amplifier` $\rightarrow$ `Video Detector` $\rightarrow$ `Video Amplifier` $\rightarrow$ `Display System`), the **video amplifier** sits between the **IF amplifier** and the **display system** {{< q "8-23C1" >}}.
3. **Broad bandwidth and inductive peaking compensation:**
   Narrow $0.05\ \mu\text{s}$ radar video pulses contain harmonic energy spanning from near DC up to $10\text{–}20\text{ MHz}$. If stray input and output capacitances ($C_{\text{in}}$ and $C_{\text{out}}$) shunt those high frequencies to ground, fast target edges round off and weak pulses blur.
   - **Broad bandwidth:** Video amplifiers keep a wide passband so **weak pulses** are amplified faithfully without distorting their rapid rise and fall times {{< q "8-23C2" >}}.
   - **Inductive peaking:** Legacy pool text describes compensating parasitic stage capacitances by connecting one inductor in **series** with the **input capacitance** and another in **parallel** with the **output capacitance** {{< q "8-23C3" >}} *(in textbook video-amplifier design, **series peaking** sits between $C_{\text{out}}$ and $C_{\text{in}}$ while **shunt peaking** sits in series with load resistor $R_L$ to resonant-extend bandwidth across $C_{\text{out}}$)*.

## Video Amplifier Inputs and the Resolver Exclusion

As detailed alongside the sweep deflection chain in [Video Amplifiers and Sweep Circuits]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}}), the **video amplifier** combines every signal that modulates electron-beam brightness on the display:

* **Included (brightness path):** Detected target echoes sum with **range** markers (fixed and variable range rings), **brilliance** (overall brightness), and **contrast** (video intensity) {{< q "8-23C5" >}}.
* **Excluded (deflection path):** A **resolver** (or synchro) sends the rotating antenna's mechanical **azimuth angle** ($\sin\theta / \cos\theta$) strictly to the sweep deflection circuits—never into the video amplifier {{< q "8-23C4" >}}.

{{< diagram src="diagrams/e8-kt23/video-detector-peaking-and-inputs.svg" caption="RADAR diode 2nd detector and broadband video amplifier chain showing valid range/brilliance/contrast inputs (8-23C5), resolver exclusion (8-23C4), and series-in/shunt-out peaking inductors (8-23C3)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Video amplifier location | Between **IF amplifier** and **display system** | {{< q "8-23C1" >}} |
| Why broad bandwidth | Needed to amplify **weak pulses** cleanly | {{< q "8-23C2" >}} |
| Inductive peaking placement | Inductor in **series** with input C, **parallel** with output C | {{< q "8-23C3" >}} |
| Excluded video input | **Resolver** drives sweep deflection, not video | {{< q "8-23C4" >}} |
| Included video inputs | **Range, brilliance, and contrast** enter video amp | {{< q "8-23C5" >}} |
| Second (video) detector | **Diode detector** recovers pulse envelope | {{< q "8-23C6" >}} |

{{< pool-quiz >}}
