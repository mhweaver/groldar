---
title: "Amplifiers"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 22
weight: 22
status: "fact-checked"
summary: "Marine radar 30/60 MHz IF amplifier strip: adaptive short/long range bandwidth, 120 dB voltage gain math, logarithmic dynamic range, AGC/IAGC span, and overcoupling."
questions:
  - "8-22C1"
  - "8-22C2"
  - "8-22C3"
  - "8-22C4"
  - "8-22C5"
  - "8-22C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

Because a classic marine radar omits RF amplification ahead of the crystal mixer, nearly all of the receiver's signal gain—boosting microvolt target echoes roughly a million times to volt-level pulses—takes place inside the multi-stage **Intermediate Frequency (IF) amplifier strip**. Here we examine standard radar IF frequencies, automatic range-linked bandwidth switching, logarithmic dynamic range, the $120\text{ dB}$ voltage gain calculation, typical AGC/IAGC control spans, and the instability caused by overcoupling.

## Standard Marine RADAR IF Frequency & Bandwidth Switching

### Standard Marine RADAR Intermediate Frequency
Voice AM and FM communications receivers commonly use IFs of $455\text{ kHz}$ or $10.7\text{ MHz}$ ([IF Amplifiers]({{< relref "/element-3/kt-45-if-amplifiers.md" >}})). Passing a $0.05\ \mu\text{s}$ harbor radar pulse without rounding its leading edge, however, requires a passband up to $10\text{–}20\text{ MHz}$ wide—far too broad to fit around $455\text{ kHz}$ or $10.7\text{ MHz}$. Shipboard radar IF strips therefore operate at **30 or 60 MHz** {{< q "8-22C2" >}}, with $60\text{ MHz}$ serving as the standard in most modern marine units.

### Automatic IF Bandwidth vs. Range Scale
By Fourier's pulse-bandwidth relationship ($\text{BW} \approx 1 / \text{PW}$ to $1.2 / \text{PW}$), narrower pulses demand wider passbands:
- On **short ranges** (such as a 1.5 NM harbor scale), the transmitter emits narrow $0.05\ \mu\text{s}$ pulses, requiring a *wide* IF bandwidth (20–24 MHz, or roughly 15–20 MHz in practical marine units) to preserve steep pulse edges and fine close-range resolution.
- On **long ranges** (such as 24–48 NM ocean scales), the transmitter switches to wider $1.0\ \mu\text{s}$ pulses, allowing the receiver to switch to a *narrow* IF bandwidth (1–3 MHz) that reduces thermal noise and improves detection of weak, distant targets.

Accordingly, IF bandwidth is **wide** for **short ranges** and **narrow** for **long ranges** {{< q "8-22C3" >}}.

## Logarithmic Dynamic Range, Gain, Control Span, and Instability

### Logarithmic vs. Linear IF Amplifiers
As introduced in [Receiving Systems]({{< relref "/element-8/kt-19-receiving-systems.md" >}}), a logarithmic IF strip provides full gain to microvolt distant echoes while progressively compressing massive close-in breakwater or clutter returns without clipping. A **logarithmic IF amplifier** is therefore preferable to a linear design for its **greater dynamic range** {{< q "8-22C4" >}}.

### Calculating Voltage Gain in Decibels
Converting a **voltage** ratio to decibels uses a factor of **20** (whereas power ratios use 10):

$$\text{Voltage Gain (dB)} = 20 \log_{10}\!\left(\frac{V_{\text{out}}}{V_{\text{in}}}\right)$$

For a RADAR IF amplifier that boosts a **$2\text{-microvolt}$** ($2 \times 10^{-6}\text{ V}$) input signal to **$2\text{ volts}$**:
1. Voltage ratio:
   $$\frac{V_{\text{out}}}{V_{\text{in}}} = \frac{2\text{ V}}{2 \times 10^{-6}\text{ V}} = 1{,}000{,}000 = 10^6$$
2. Voltage gain in decibels:
   $$\text{Gain} = 20 \log_{10}(10^6) = 20 \times 6 = \mathbf{120\text{ dB}}$$ {{< q "8-22C5" >}}

Applying $10 \log_{10}$ by mistake yields $60\text{ dB}$, which applies only to power ratios, not voltage or current ratios.

### AGC and IAGC Gain-Control Span
**Automatic Gain Control (AGC)** regulates overall receiver gain across gradual signal changes, while **Instantaneous Automatic Gain Control (IAGC)** reacts within microseconds on a pulse-by-pulse basis inside the IF stages to suppress extended patches of rain or land clutter without erasing real ships inside them (working alongside the range-timed suppression of [Sensitivity Time Control (STC)]({{< relref "/element-8/kt-25-sea-clutter-stc.md" >}})). AGC and IAGC typically vary IF gain between **20 and 40 dB** {{< q "8-22C6" >}}.

### Overcoupling and Instability in High-Gain IF Strips
Packing roughly **$120\text{ dB}$** of voltage gain into a compact chassis leaves virtually zero margin for unintended feedback. Even tiny parasitic paths from output back to input push the strip into self-sustained **oscillations** that blank target echoes across the display—which the legacy question describes as **excessive inter-stage coupling** triggering unwanted oscillation {{< q "8-22C1" >}} *(technically, overcoupling a tuned transformer widens into a double-humped passband, while true oscillation stems from positive/parasitic feedback)*. That is why radar IF strips rely on compartmentalized shielding and thorough power-rail decoupling between stages.

{{< diagram src="diagrams/e8-kt22/radar-if-strip-bw-and-log-gain.svg" caption="Marine RADAR 30/60 MHz IF amplifier strip showing 120 dB gain math (8-22C5), AGC/IAGC 20–40 dB span (8-22C6), overcoupling warning (8-22C1), adaptive bandwidth (8-22C3), and log-IF dynamic range (8-22C4)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Overcoupling effect | Excessive feedback at 120 dB triggers **oscillations** | {{< q "8-22C1" >}} |
| Standard IF center freq | **30 or 60 MHz** (not 455 kHz or 10.7 MHz) | {{< q "8-22C2" >}} |
| Bandwidth vs. range | **Wide** for short range; **narrow** for long range | {{< q "8-22C3" >}} |
| Log vs. linear IF | Logarithmic gives **greater dynamic range** | {{< q "8-22C4" >}} |
| $2\ \mu\text{V}$ to $2\text{ V}$ gain | $20 \log_{10}(10^6) = \mathbf{120\text{ dB}}$ | {{< q "8-22C5" >}} |
| AGC / IAGC control span | Typically varies **20 to 40 dB** | {{< q "8-22C6" >}} |

{{< pool-quiz >}}
