---
title: "Video Amplifiers and Sweep Circuits"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 30
weight: 30
status: "draft"
summary: "Parallel CRT display drive paths: composite video amplifier feeding the cathode versus sweep generator/amplifier driving 2 deflection coils."
questions:
  - "8-30D1"
  - "8-30D2"
  - "8-30D3"
  - "8-30D4"
  - "8-30D5"
  - "8-30D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

## Overview & Shipboard Context

Painting a crisp target echo at the exact right range and bearing on a radar CRT requires **two completely separate, parallel signal chains** meeting only at the CRT tube itself:
1. **The Video Chain (`Video Amplifier`):** Controls *how bright* the electron beam shines at each microsecond (target echoes + fixed range rings + variable range ring), driving the **CRT cathode** (or control grid).
2. **The Sweep Chain (`Sweep Generator` $\rightarrow$ `Sweep Amplifier`):** Controls *where* the electron beam points across the glass face, driving the **magnetic deflection coils** wrapped around the CRT neck!

Keep those two parallel tracks mentally separated and all six questions in Key Topic 30 become effortless!

---

## Track 1: The Video Amplifier Chain (Intensity / Brightness)

* **Usual Video Amplifier Inputs (`8-30D1`):** Before modulating the CRT electron beam brightness, the video amplifier sums together every signal that should appear visually as a bright mark on the screen:
  - **Low-level video** (detected target echoes from the receiver's second detector);
  - **Fixed range rings** (precision concentric nautical-mile circles);
  - **Variable range rings** (operator-adjustable VRM distance circle).
  - Accordingly, for `8-30D1`, choose **All of the above** {{< q "8-30D1" >}}.
* **What Does NOT Enter the Video Amplifier (`8-30D2`):** Reinforcing Key Topic 23 (`8-23C4`), azimuth position from the antenna belongs strictly to the *sweep/deflection* side—therefore, **the resolver signal would NOT normally be an input to the video amplifier** {{< q "8-30D2" >}}.
* **Main Output Destination (`8-30D6`):** After combining and amplifying target echoes, range rings, and heading markers into one unified "composite video" waveform, **this stage delivers composite video straight to the CRT cathode** {{< q "8-30D6" >}} *(modulating beam current directly to vary screen brightness!)*

---

## Track 2: The Sweep Generator & Sweep Amplifier Chain (Beam Position)

To pull the CRT electron beam smoothly outward from the center to the rim at a constant speed (linear range scale!) and rotate that spoke in exact lockstep with the masthead scanner, marine radars use magnetic deflection driven by a two-stage sweep circuit:

1. **Sweep Generator (`8-30D5`):** Triggered cleanly by the synchronizer at $t = 0$, the **sweep generator** creates a precise linear sawtooth ramp waveform (modulated by the antenna resolver's $\sin\theta / \cos\theta$ azimuth voltages on fixed-coil PPIs). Formally, **this circuit supplies the ramp drive signal feeding the sweep amplifier** {{< q "8-30D5" >}}.
2. **Sweep Amplifier (`8-30D3`):** Because a magnetic deflection yoke wrapped around the CRT neck is a low-impedance inductive coil needing heavy, linear sawtooth *current* (not just small ramp voltage!), a high-current power stage steps in: **this power stage energizes the CRT deflection coils** {{< q "8-30D3" >}}.
3. **Number of Deflection Coils Driven (`8-30D4`):** Whether sweeping a fixed orthogonal **X (horizontal) and Y (vertical)** magnetic deflection yoke (on both fixed-yoke PPI and raster CRTs!) or a push-pull coil pair, **2 deflection coils (horizontal/X and vertical/Y) are driven by the sweep amplifier** {{< q "8-30D4" >}}.

{{< diagram src="diagrams/e8-kt30/video-vs-sweep-crt-paths.svg" caption="Parallel CRT drive architecture separating the video amplifier brightness path (low-level video, fixed rings, variable rings — no resolver — to CRT cathode) from the sweep generator and amplifier driving 2 deflection coils (8-30D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Sweep Generator vs. Sweep Amplifier (`8-30D3` vs. `8-30D5`):**
  - **Sweep generator** provides the **drive signal to the sweep amplifier** (`8-30D5`).
  - **Sweep amplifier** **drives the CRT deflection coils** (`8-30D3` — **2** coils, `8-30D4`!).
- **Video Amplifier Output (`8-30D6`):** Sends **composite video to the cathode of the CRT** (and NEVER takes a **resolver signal** as an input, `8-30D2`!).

{{< pool-quiz >}}
