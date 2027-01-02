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

Because the first range ring must begin counting at the exact microsecond the magnetron fires ($R = 0\text{ NM}$), the **timer** (synchronizer) determines the spacing of each range marker {{< q "8-32D2" >}}, gating the range-ring oscillator on during the outward sweep and clamping it off during retrace. A raw sine wave from a gated LC oscillator would paint wide, blurry concentric bands instead of sharp hairlines, so each cycle feeds a **blocking oscillator** to produce the very narrow, high-quality range marker pulses applied to the CRT {{< q "8-32D1" >}}.

## Range-Ring Frequency Formula

This guide uses **`12.34 µs/NM`** as its standard round-trip radar mile constant (matching [Distance and Time]({{< relref "/element-8/kt-02-distance-and-time.md" >}})), which gives a range-marker oscillator constant of roughly **$81\text{ kHz}\cdot\text{NM}$** ($1 / 12.34\ \mu\text{s} = 81.04\text{ kHz}\cdot\text{NM}$). *(Note: Using $c \approx 3 \times 10^8\text{ m/s}$ yields $2 \times 1{,}852 / 300 = 12.347\ \mu\text{s/NM}$ and $81.0\text{ kHz}\cdot\text{NM}$; the exact SI speed of light yields $12.355\ \mu\text{s/NM}$ and $80.94\text{ kHz}\cdot\text{NM}$; and rounding up to $12.4\ \mu\text{s/NM}$ yields $80.65\text{ kHz}\cdot\text{NM}$.)*

| Approximation Basis | Round-Trip Time per NM | Oscillator Constant |
| --- | --- | --- |
| Guide standard (matching KT 02) | `12.34 µs/NM` | `81.0 kHz·NM` |
| Using $c \approx 3 \times 10^8\text{ m/s}$ | `12.347 µs/NM` | `81.0 kHz·NM` |
| Exact SI speed of light | `12.355 µs/NM` | `80.9 kHz·NM` |
| Rounded field estimate | `12.4 µs/NM` | `80.65 kHz·NM` |

Because one complete cycle of the range-marker oscillator corresponds to one range-ring spacing interval ($R_{\text{ring}}$ in nautical miles), frequency and ring spacing follow a simple inverse relationship:

$$f_{\text{ring}}\ (\text{in kHz}) \approx \frac{81\text{ kHz}\cdot\text{NM}}{R_{\text{ring}}\ (\text{in NM})} \qquad \Longleftrightarrow \qquad R_{\text{ring}}\ (\text{in NM}) \approx \frac{81\text{ kHz}\cdot\text{NM}}{f_{\text{ring}}\ (\text{in kHz})}$$

### Worked Range-Marker Calculations

1. **Gated LC oscillator at $27\text{ kHz}$ — find range between markers:**
   $$R_{\text{ring}} = \frac{81\text{ kHz}\cdot\text{NM}}{27\text{ kHz}} = \mathbf{3\text{ nautical miles}}$$ {{< q "8-32D3" >}}

2. **Range rings at $10\text{ nautical mile}$ intervals — find oscillator frequency:**
   $$f_{\text{ring}} = \frac{81\text{ kHz}\cdot\text{NM}}{10\text{ NM}} = 8.1\text{ kHz} \approx \mathbf{8\text{ kHz}}$$ {{< q "8-32D4" >}}

3. **Controlling oscillator at $20\text{ kHz}$ — find distance between range markers:**
   $$R_{\text{ring}} = \frac{81\text{ kHz}\cdot\text{NM}}{20\text{ kHz}} = 4.05\text{ NM} \approx \mathbf{4\text{ nautical miles}}$$ {{< q "8-32D5" >}}

4. **Range rings at $0.25\text{ nautical mile}$ intervals — find oscillator frequency:**
   $$f_{\text{ring}} = \frac{81\text{ kHz}\cdot\text{NM}}{0.25\text{ NM}} = 324\text{ kHz} \quad \left(\text{using } 12.4\ \mu\text{s/NM: } \frac{1}{0.25 \times 12.4\ \mu\text{s}} = \mathbf{322.6\text{ kHz}}\right)$$
   Truncating the $12.4\ \mu\text{s/NM}$ result to a whole kilohertz matches the pool value of **`322 kHz`** {{< q "8-32D6" >}}.

{{< diagram src="diagrams/e8-kt32/fixed-range-ring-oscillator.svg" caption="Fixed range ring generator chain (Timer, gated LC oscillator, blocking oscillator, video amp) and worked spacing examples using f(kHz) ≈ 81 ÷ NM (8-32D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Pulse-shaping circuit | Blocking oscillator forms very narrow, sharp range-ring pulses | {{< q "8-32D1" >}} |
| Spacing control | Timer (synchronizer) sets marker start and spacing | {{< q "8-32D2" >}} |
| 27 kHz oscillator | $81 / 27 = 3\text{ NM}$ spacing | {{< q "8-32D3" >}} |
| 10 NM ring interval | $81 / 10 = 8.1\text{ kHz} \approx 8\text{ kHz}$ | {{< q "8-32D4" >}} |
| 20 kHz oscillator | $81 / 20 = 4.05\text{ NM} \approx 4\text{ NM}$ spacing | {{< q "8-32D5" >}} |
| 0.25 NM ring interval | $81 / 0.25 = 324\text{ kHz}$ (truncated from $12.4\ \mu\text{s/NM}$: `322 kHz`) | {{< q "8-32D6" >}} |

{{< pool-quiz >}}
