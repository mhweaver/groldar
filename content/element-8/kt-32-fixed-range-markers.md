---
title: "Fixed Range Markers"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 32
weight: 32
status: "draft"
summary: "Timer-gated LC oscillator and blocking oscillator shaping narrow fixed range-ring pulses using f(kHz) ≈ 81 ÷ NM."
questions:
  - "8-32D1"
  - "8-32D2"
  - "8-32D3"
  - "8-32D4"
  - "8-32D5"
  - "8-32D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

## Overview & Shipboard Context

Concentric **Fixed Range Rings** painted across a marine radar screen (like crisp circular bullseyes spaced every 0.25 NM, 1 NM, 3 NM, or 10 NM) give the bridge watch officer an instant visual ruler for judging how far away approaching ships and coastlines sit—even if the analog CRT sweep linearity drifts slightly, because both the echoes AND the range rings ride the exact same timebase! How does a radar paint razor-thin circular rings at exact nautical-mile intervals? By gating a precision oscillator at exact multiples of the **$12.346\ \mu\text{s}$ RADAR mile** and shaping every cycle into a needle-sharp spike!

---

## Circuit Architecture: Timer Control & Blocking Oscillator Shaping

1. **Master Timing Source (`8-32D2`):** Because the very first range ring must start counting time at the exact microsecond the magnetron fires ($R = 0\text{ NM}$), **the timer sets the spacing of every range marker** {{< q "8-32D2" >}} (synchronizer, which gates the range-ring oscillator ON during the sweep and clamps it OFF during retrace!).
2. **Shaping Razor-Thin Range Ring Spikes (`8-32D1`):** A raw sine wave from a gated LC oscillator would paint thick, blurry concentric bands across the screen instead of razor-thin hairlines! Feeding each cycle into a **blocking oscillator** (or sharp pulse-forming stage) produces ultra-narrow, steep-edged intensifying pulses! Formally, **a blocking oscillator is the circuit used to provide very narrow, high-quality range marker pulses for the CRT** {{< q "8-32D1" >}}.

---

## The Universal Range-Ring Frequency Formula: `81 kHz ÷ NM`!

Remember the exact magic constant you derived in Key Topic 5 (`1 / 12.346 µs = 81 kHz·NM`, or ~80.6–81.0 kHz·NM depending on rounding of $12.34\text{–}12.4\ \mu\text{s}$)! Because **one complete cycle** of the range-marker oscillator corresponds to **one range-ring spacing interval ($R_{\text{ring}}$ in nautical miles)**, the relationship between oscillator frequency $f_{\text{ring}}$ and range-ring interval $R_{\text{ring}}$ is the exact same effortless inverse formula:

$$f_{\text{ring}}\ (\text{in kHz}) \approx \frac{81}{R_{\text{ring}}\ (\text{in NM})} \qquad \Longleftrightarrow \qquad R_{\text{ring}}\ (\text{in NM}) \approx \frac{81}{f_{\text{ring}}\ (\text{in kHz})}$$

### All Four Worked Fixed Range-Marker Exam Calculations

1. **Gated LC oscillator at $27\text{ kHz}$ → Find range between markers (`8-32D3`):**
   $$R_{\text{ring}} = \frac{81\text{ kHz}}{27\text{ kHz}} = \mathbf{3\text{ nautical miles}}$$ {{< q "8-32D3" >}}

2. **Range rings at $10\text{ nautical mile}$ intervals → Find oscillator frequency (`8-32D4`):**
   $$f_{\text{ring}} = \frac{81\text{ kHz}}{10\text{ NM}} = 8.1\text{ kHz} \approx \mathbf{8\text{ kHz}}$$ {{< q "8-32D4" >}}

3. **Controlling oscillator at $20\text{ kHz}$ → Find distance between range markers (`8-32D5`):**
   $$R_{\text{ring}} = \frac{81\text{ kHz}}{20\text{ kHz}} = 4.05\text{ NM} \approx \mathbf{4\text{ nautical miles}}$$ {{< q "8-32D5" >}}

4. **Range rings at $0.25\text{ nautical mile}$ intervals → Find oscillator frequency (`8-32D6`):**
   $$f_{\text{ring}} = \frac{81\text{ kHz}}{0.25\text{ NM}} = 324\text{ kHz} \quad \text{(or using } 12.4\ \mu\text{s/NM: } \frac{1}{0.25 \times 12.4\ \mu\text{s}} = \mathbf{322.6\text{ kHz}})$$
   Closest official exam choice (among `161`, `322`, `644`, `1288 kHz`): **`322 kHz`** {{< q "8-32D6" >}}!

*(Memory Sanity Check: Notice `1 NM` $\approx 80.5\text{–}81\text{ kHz}$! Multiply $80.5\text{ kHz} \times 4$ [for $1/4\text{ NM}$ rings] $= \mathbf{322\text{ kHz}}$ exact!)*

{{< diagram src="diagrams/e8-kt32/fixed-range-ring-oscillator.svg" caption="Fixed range ring generator chain (Timer, gated LC oscillator, blocking oscillator, video amp) and worked spacing examples using f(kHz) ≈ 81 ÷ NM (8-32D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **One Formula Solves ALL Four Math Problems (`8-32D3`–`D6`):** Just keep **$81\text{ kHz}\cdot\text{NM}$** (or $80.5\text{ kHz}\cdot\text{NM}$) in your head! Multiply or divide cleanly:
  - $27\text{ kHz} \leftrightarrow \mathbf{3\text{ NM}}$
  - $8\text{ kHz} \leftrightarrow \mathbf{10\text{ NM}}$
  - $20\text{ kHz} \leftrightarrow \mathbf{4\text{ NM}}$
  - $322\text{ kHz} \leftrightarrow \mathbf{0.25\text{ NM}}$
- **Blocking Oscillator for Narrow Range Pulses (`8-32D1`):** Don't pick "ringing oscillator" (even though they're called range *rings*!)—a **blocking oscillator** develops the **very narrow, high-quality pulses**!

{{< pool-quiz >}}
