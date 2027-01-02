---
title: "Fixed Range Markers"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 32
weight: 32
status: "fact-checked"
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

Concentric **fixed range rings** spaced at regular intervals (such as 0.25 NM, 1 NM, 3 NM, or 10 NM) give the bridge watch officer a calibrated on-screen distance scale. Because both the target echoes and the range rings share the same sweep timebase, modest sweep-linearity drift affects both equally, while any drift in the range-ring oscillator itself shifts measured target distances—such as an erroneous distance reading to a charted lighthouse, a fault diagnosed in [Equipment Faults-2]({{< relref "/element-8/kt-45-equipment-faults-2.md" >}}). Fixed rings also serve as the calibration reference for [Variable Range Markers]({{< relref "/element-8/kt-33-variable-range-markers.md" >}}).

## Circuit Architecture: Timer Control & Blocking Oscillator Shaping

1. **Master timing source:** Because the first range ring must begin counting at the exact microsecond the magnetron fires ($R = 0\text{ NM}$), the **timer** (synchronizer) determines the spacing of each range marker {{< q "8-32D2" >}}, gating the range-ring oscillator on during the outward sweep and clamping it off during retrace.
2. **Shaping narrow range-ring pulses:** A raw sine wave from a gated LC oscillator would paint wide, blurry concentric bands instead of sharp hairlines. Feeding each cycle into a **blocking oscillator** generates the very narrow, high-quality range marker pulses applied to the CRT {{< q "8-32D1" >}}.

## Range-Ring Frequency Formula

Using the international nautical mile ($1{,}852\text{ m}$), one radar nautical mile takes $2 \times 1{,}852 / c = 12.355\ \mu\text{s} \approx 12.36\ \mu\text{s}$ round trip (giving $1 / 12.355\ \mu\text{s} = 80.94\text{ kHz}\cdot\text{NM}$), or $12.346\ \mu\text{s}$ when approximating $c \approx 3 \times 10^8\text{ m/s}$ as in [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}), which gives $81\text{ kHz}\cdot\text{NM}$ (using the coarser $12.4\ \mu\text{s/NM}$ rule yields $80.65\text{ kHz}\cdot\text{NM}$). Because one complete cycle of the range-marker oscillator corresponds to one range-ring spacing interval ($R_{\text{ring}}$ in nautical miles), frequency and ring spacing follow the same inverse relationship:

$$f_{\text{ring}}\ (\text{in kHz}) \approx \frac{81}{R_{\text{ring}}\ (\text{in NM})} \qquad \Longleftrightarrow \qquad R_{\text{ring}}\ (\text{in NM}) \approx \frac{81}{f_{\text{ring}}\ (\text{in kHz})}$$

### Worked Range-Marker Calculations

1. **Gated LC oscillator at $27\text{ kHz}$ — find range between markers:**
   $$R_{\text{ring}} = \frac{81\text{ kHz}}{27\text{ kHz}} = \mathbf{3\text{ nautical miles}}$$ {{< q "8-32D3" >}}

2. **Range rings at $10\text{ nautical mile}$ intervals — find oscillator frequency:**
   $$f_{\text{ring}} = \frac{81\text{ kHz}}{10\text{ NM}} = 8.1\text{ kHz} \approx \mathbf{8\text{ kHz}}$$ {{< q "8-32D4" >}}

3. **Controlling oscillator at $20\text{ kHz}$ — find distance between range markers:**
   $$R_{\text{ring}} = \frac{81\text{ kHz}}{20\text{ kHz}} = 4.05\text{ NM} \approx \mathbf{4\text{ nautical miles}}$$ {{< q "8-32D5" >}}

4. **Range rings at $0.25\text{ nautical mile}$ intervals — find oscillator frequency:**
   $$f_{\text{ring}} = \frac{81\text{ kHz}}{0.25\text{ NM}} = 324\text{ kHz} \quad \text{(exact: } \frac{80.94}{0.25} = 323.75\text{ kHz; using } 12.4\ \mu\text{s/NM: } \frac{1}{0.25 \times 12.4\ \mu\text{s}} = \mathbf{322.6\text{ kHz}})$$
   Closest standard value: **`322 kHz`** {{< q "8-32D6" >}} (compared against the other pool values of 161, 644, and 1,288 kHz).

{{< diagram src="diagrams/e8-kt32/fixed-range-ring-oscillator.svg" caption="Fixed range ring generator chain (Timer, gated LC oscillator, blocking oscillator, video amp) and worked spacing examples using f(kHz) ≈ 81 ÷ NM (8-32D1–D6)." >}}

## Quick Exam Checkpoints

- **Frequency–spacing relationship:** Using $f_{\text{ring}}\ (\text{kHz}) \approx 81 / R_{\text{ring}}\ (\text{NM})$ (exact $80.94 / R_{\text{ring}}$): $27\text{ kHz} \leftrightarrow \mathbf{3\text{ NM}}$ {{< q "8-32D3" >}}; $8\text{ kHz} \leftrightarrow \mathbf{10\text{ NM}}$ {{< q "8-32D4" >}}; $20\text{ kHz} \leftrightarrow \mathbf{4\text{ NM}}$ {{< q "8-32D5" >}}; and $322\text{ kHz} \leftrightarrow \mathbf{0.25\text{ NM}}$ {{< q "8-32D6" >}}.
- **Timer and blocking oscillator:** The **timer** determines range-marker spacing {{< q "8-32D2" >}}, while a **blocking oscillator** (not a ringing oscillator) provides the very narrow, high-quality range-marker pulses {{< q "8-32D1" >}}.

{{< pool-quiz >}}
