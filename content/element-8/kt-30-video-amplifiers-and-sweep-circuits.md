---
title: "Video Amplifiers and Sweep Circuits"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 30
weight: 30
status: "fact-checked"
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

Painting a target echo at the correct range and bearing on a [CRT display]({{< relref "/element-8/kt-29-displays.md" >}}) requires two separate, parallel signal paths that meet only at the tube itself. The **video amplifier** path—continuing from the receiver's second detector in [Detectors - Video Amplifiers]({{< relref "/element-8/kt-23-detectors-video-amplifiers.md" >}})—controls electron-beam *brightness* at the cathode, while the **sweep generator and sweep amplifier** path controls beam *position* through the magnetic deflection coils around the CRT neck.

## The Video Amplifier Path (Beam Intensity)

Before modulating CRT beam brightness, the video amplifier sums every signal that appears visually on the screen: low-level video (detected target echoes from the receiver), fixed range rings, and variable range rings {{< q "8-30D1" >}}. As established in [Detectors - Video Amplifiers]({{< relref "/element-8/kt-23-detectors-video-amplifiers.md" >}}), antenna azimuth belongs strictly to the sweep deflection side, so the **resolver signal** is excluded from the video amplifier inputs {{< q "8-30D2" >}}. After combining echoes, range rings, and heading markers into a single composite video waveform, the video amplifier feeds that signal directly to the **CRT cathode** {{< q "8-30D6" >}} to modulate beam current and vary screen brightness *(negative-going video drives the cathode more negative relative to the control grid to brighten echoes, while a positive-going blanking pulse—often applied to control grid 1 or cathode—cuts the beam off during flyback retrace)*.

## The Sweep Generator and Sweep Amplifier Path (Beam Position)

Pulling the CRT electron beam smoothly outward from screen center to the edge at a uniform rate—maintaining a linear range scale while rotating the spoke in step with the scanner—takes a two-stage magnetic deflection chain. Initiated at $t = 0$ by the [timing circuit]({{< relref "/element-8/kt-31-timing-circuits.md" >}}), the **sweep generator** produces a linear sawtooth ramp (modulated by the antenna resolver's $\sin\theta / \cos\theta$ azimuth voltages on fixed-coil PPIs) to drive the sweep amplifier {{< q "8-30D5" >}}. Because the magnetic deflection yoke around the CRT neck is a low-impedance inductive load requiring linear sawtooth current rather than small-signal voltage, the **sweep amplifier** supplies the power stage that drives the CRT deflection coils {{< q "8-30D3" >}}. On fixed-yoke PPI and raster CRTs, orthogonal horizontal ($X$) and vertical ($Y$) channels form **2 deflection coils** {{< q "8-30D4" >}} *(physically wired as two orthogonal coil **pairs**—four saddle windings around the neck—controlling X and Y beam position)*.

{{< diagram src="diagrams/e8-kt30/video-vs-sweep-crt-paths.svg" caption="Parallel CRT drive architecture separating the video amplifier brightness path (low-level video, fixed rings, variable rings — no resolver — to CRT cathode) from the sweep generator and amplifier driving 2 deflection coils (8-30D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Video amplifier inputs | Low-level video, fixed range rings, and variable range rings | {{< q "8-30D1" >}} |
| Excluded video input | Resolver signal belongs to sweep deflection, not video | {{< q "8-30D2" >}} |
| Sweep amplifier load | Drives the CRT magnetic deflection coils | {{< q "8-30D3" >}} |
| Deflection coil count | Sweep amplifier drives 2 deflection coils | {{< q "8-30D4" >}} |
| Sweep generator role | Supplies the drive signal to the sweep amplifier | {{< q "8-30D5" >}} |
| Composite video output | Delivered directly to the CRT cathode | {{< q "8-30D6" >}} |

{{< pool-quiz >}}
