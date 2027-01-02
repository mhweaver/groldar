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

- **Usual video amplifier inputs:** Before modulating CRT beam brightness, the video amplifier sums every signal that appears visually on the screen: **low-level video** (detected target echoes from the receiver), **fixed range rings**, and **variable range rings** {{< q "8-30D1" >}}.
- **Signals excluded from the video amplifier:** As established in [Detectors - Video Amplifiers]({{< relref "/element-8/kt-23-detectors-video-amplifiers.md" >}}), antenna azimuth belongs strictly to the sweep deflection side; therefore, the **resolver signal** is *not* normally an input to the video amplifier {{< q "8-30D2" >}}.
- **Composite video output:** After combining target echoes, range rings, and heading markers into one composite video waveform, the video amplifier delivers composite video directly to the **CRT cathode** {{< q "8-30D6" >}} to modulate beam current and vary screen brightness.

## The Sweep Generator and Sweep Amplifier Path (Beam Position)

To pull the CRT electron beam smoothly outward from screen center to the edge at a uniform rate—maintaining a linear range scale—while rotating the spoke in step with the scanner, marine radars use a two-stage magnetic deflection chain:

1. **Sweep generator:** Initiated at $t = 0$ by the [timing circuit]({{< relref "/element-8/kt-31-timing-circuits.md" >}}), the **sweep generator** produces a linear sawtooth ramp (modulated by the antenna resolver's $\sin\theta / \cos\theta$ azimuth voltages on fixed-coil PPIs) and supplies the **drive signal to the sweep amplifier** {{< q "8-30D5" >}}.
2. **Sweep amplifier:** Because the magnetic deflection yoke around the CRT neck is a low-impedance inductive load requiring linear sawtooth *current* rather than small-signal voltage, the **sweep amplifier** acts as the power stage that **drives the CRT deflection coils** {{< q "8-30D3" >}}.
3. **Number of deflection coils driven:** Whether driving orthogonal horizontal ($X$) and vertical ($Y$) coils on fixed-yoke PPI and raster CRTs or a push-pull coil pair, the sweep amplifier drives **2** deflection coils {{< q "8-30D4" >}}.

{{< diagram src="diagrams/e8-kt30/video-vs-sweep-crt-paths.svg" caption="Parallel CRT drive architecture separating the video amplifier brightness path (low-level video, fixed rings, variable rings — no resolver — to CRT cathode) from the sweep generator and amplifier driving 2 deflection coils (8-30D1–D6)." >}}

## Quick Exam Checkpoints

- **Sweep generator vs. sweep amplifier:** The **sweep generator** provides the drive signal to the sweep amplifier {{< q "8-30D5" >}}, while the **sweep amplifier** drives the **2** CRT deflection coils {{< q "8-30D3" >}} {{< q "8-30D4" >}}.
- **Video amplifier inputs and destination:** The video amplifier sums low-level video, fixed range rings, and variable range rings {{< q "8-30D1" >}}—excluding the **resolver** signal {{< q "8-30D2" >}}—and sends composite video to the **CRT cathode** {{< q "8-30D6" >}}.

{{< pool-quiz >}}
