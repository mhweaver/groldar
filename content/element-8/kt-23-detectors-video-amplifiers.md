---
title: "Detectors - Video Amplifiers"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 23
weight: 23
status: "draft"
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

## Overview & Shipboard Context

At the tail end of the 30/60 MHz IF amplifier strip, each returning target echo is still a brief burst of 60 MHz RF sine-wave cycles. A bridge CRT or digital display cannot paint raw 60 MHz RF directly—it needs clean, sharp baseband DC voltage pulses! Extracting those DC video pulses and boosting them up to full display drive without rounding off their sharp nanosecond corners is the job of the **second (video) detector** and the **broadband video amplifier**.

---

## The Second (Video) Detector & Video Amplifier Placement

1. **Second (Video) Detector Circuit (`8-23C6`):**
   Just like an ordinary AM envelope detector, a pulse-modulated radar IF echo carries its target information purely in the **amplitude envelope** of the 60 MHz IF burst! Rectifying the IF burst and filtering out the 60 MHz carrier leaves clean baseband DC video pulses. Therefore, **the video (second) detector in a pulse-modulated RADAR system most likely uses a diode detector** {{< q "8-23C6" >}} *(not an FM discriminator or ratio detector!)*.

2. **Exact Signal-Chain Location (`8-23C1`):**
   Following the superheterodyne path straight left-to-right (`Mixer` $\rightarrow$ `IF Amplifier` $\rightarrow$ `Video Detector` $\rightarrow$ `Video Amplifier` $\rightarrow$ `Display System`), **the correct statement is that the video amplifier is located between the IF amplifier and the display system** {{< q "8-23C1" >}}.

3. **Broad Bandwidth & High-Frequency Peaking Compensation (`8-23C2` & `8-23C3`):**
   Square-topped $0.05\ \mu\text{s}$ radar video pulses contain strong high-frequency harmonics extending from near DC all the way up to 10–20 MHz! If stray transistor and wiring capacitances ($C_{\text{in}}$ and $C_{\text{out}}$) shunt those high frequencies to ground, crisp target pulses smear into blurry, rounded blobs!
   - **Broad Bandwidth Exam Key (`8-23C2`):** Radar video consists of extremely narrow target pulses (not high-frequency sine waves or PRF tones!), so **broad video bandwidth is needed so faint target pulses are amplified faithfully** without rounding off their fast leading and trailing edges {{< q "8-23C2" >}}.
   - **Inductive Peaking Compensation (`8-23C3`):** To neutralize parasitic input and output stage capacitances and flatten high-frequency video response without distorting pulse shapes, engineers use **combination series-shunt inductive peaking**—putting one small peaking coil in **series** with the input coupling path/capacitance and a shunt peaking coil in **parallel** with the output capacitance/load! Memorize the exact Element 8 order: **compensation for input and output stage capacitances in video amplifiers is normally accomplished by connecting an inductor in series with the input capacitance and an inductor in parallel with the output capacitance** {{< q "8-23C3" >}}.

---

## What Signals Enter the Video Amplifier — And What Does NOT! (`8-23C4` & `8-23C5`)

Inside the bridge display unit, the **video amplifier** serves as the master "mixing board" that overlays everything painted visually as brightness onto the screen!
* **Signals That ARE Inputs to the Video Amplifier (`8-23C5`):**
  - Detected radar target video,
  - **Range** markers (fixed & variable range rings),
  - **Brilliance** (overall display brightness/DC level control),
  - **Contrast** (video gain/intensity contrast control).
  - Thus, for `8-23C5`, choose **All of the above (Range, Brilliance, Contrast)** {{< q "8-23C5" >}}.
* **Signal That Is NOT an Input to the Video Amplifier (`8-23C4`):**
  - **The Resolver signal!** A resolver (or synchro) carries the rotating antenna's mechanical **azimuth angle** ($\sin\theta / \cos\theta$) to the **sweep / deflection circuits**—never to the video brightness amplifier!
  - Therefore, **the resolver signal is NOT usually an input to the video amplifier** {{< q "8-23C4" >}}.

{{< diagram src="diagrams/e8-kt23/video-detector-peaking-and-inputs.svg" caption="RADAR diode 2nd detector and broadband video amplifier chain showing valid range/brilliance/contrast inputs (8-23C5), resolver exclusion (8-23C4), and series-in/shunt-out peaking inductors (8-23C3)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Inductive Peaking Exact Order (`8-23C3`):** **Series** inductor on the **INPUT** capacitance, **Parallel** inductor on the **OUTPUT** capacitance (Choice D—don't flip it with Choice C!).
- **Resolver ≠ Video (`8-23C4`, `8-23C5`):** **Range, Brilliance, and Contrast** all feed the video amplifier (`8-23C5`); the **Resolver** feeds azimuth sweep deflection, NOT video (`8-23C4`)!
- **Diode Detector (`8-23C6`):** Pulse radar uses a simple **diode detector** as its video (second) detector (the discriminator belongs strictly to the AFC loop, NOT main video detection!).

{{< pool-quiz >}}
