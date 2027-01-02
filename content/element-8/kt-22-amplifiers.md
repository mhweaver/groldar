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

## Standard Marine RADAR IF Frequency, Bandwidth Switching & Overcoupling

### Standard Marine RADAR Intermediate Frequency
Voice AM and FM communications receivers commonly use IFs of $455\text{ kHz}$ or $10.7\text{ MHz}$ ([IF Amplifiers]({{< relref "/element-3/kt-45-if-amplifiers.md" >}})). Passing a $0.05\ \mu\text{s}$ harbor radar pulse without rounding its leading edge, however, requires a passband up to $10\text{–}20\text{ MHz}$ wide—far too broad to fit around $455\text{ kHz}$ or $10.7\text{ MHz}$. Therefore, **shipboard radar IF strips typically operate at 30 or 60 MHz** {{< q "8-22C2" >}}, with $60\text{ MHz}$ serving as the standard in most modern marine units.

### Automatic IF Bandwidth vs. Range Scale
By Fourier's pulse-bandwidth relationship ($\text{BW} \approx 1 / \text{PW}$ to $1.2 / \text{PW}$), narrower pulses demand wider passbands:
- On **short ranges** (such as a 1.5 NM harbor scale), the transmitter emits narrow $0.05\ \mu\text{s}$ pulses, requiring a *wide* IF bandwidth (20–24 MHz, or roughly 15–20 MHz in practical marine units) to preserve steep pulse edges and fine close-range resolution.
- On **long ranges** (such as 24–48 NM ocean scales), the transmitter switches to wider $1.0\ \mu\text{s}$ pulses, allowing the receiver to switch to a *narrow* IF bandwidth (1–3 MHz) that reduces thermal noise and improves detection of weak, distant targets.

Accordingly, **the IF amplifier bandwidth in a RADAR receiver is wide for short ranges and narrow for long ranges** {{< q "8-22C3" >}}.

### Overcoupling and Instability in High-Gain IF Strips
With roughly $120\text{ dB}$ of voltage gain packed into a compact chassis, even small amounts of unintended feedback from output back to input can push an IF strip into self-sustained oscillation that blanks target echoes across the display. Thus, **excessive inter-stage coupling triggers unwanted oscillations** {{< q "8-22C1" >}}, which is why radar IF strips use compartmentalized shielding and thorough power-rail decoupling between stages.

## Logarithmic IF Dynamic Range, 120 dB Gain Math, and AGC/IAGC

### Logarithmic vs. Linear IF Amplifiers
As introduced in [Receiving Systems]({{< relref "/element-8/kt-19-receiving-systems.md" >}}), a logarithmic IF strip provides full gain to microvolt distant echoes while progressively compressing massive close-in breakwater or clutter returns without clipping. Consequently, **a logarithmic IF amplifier is preferable to a linear IF amplifier because it has a greater dynamic range** {{< q "8-22C4" >}}.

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
**Automatic Gain Control (AGC)** regulates overall receiver gain across gradual signal changes, while **Instantaneous Automatic Gain Control (IAGC)** reacts within microseconds on a pulse-by-pulse basis inside the IF stages to suppress extended patches of rain or land clutter without erasing real ships inside them (working alongside the range-timed suppression of [Sensitivity Time Control (STC)]({{< relref "/element-8/kt-25-sea-clutter-stc.md" >}})). **In a RADAR receiver, AGC and IAGC typically vary gain between 20 and 40 dB** {{< q "8-22C6" >}}.

{{< diagram src="diagrams/e8-kt22/radar-if-strip-bw-and-log-gain.svg" caption="Marine RADAR 30/60 MHz IF amplifier strip showing 120 dB gain math (8-22C5), AGC/IAGC 20–40 dB span (8-22C6), overcoupling warning (8-22C1), adaptive bandwidth (8-22C3), and log-IF dynamic range (8-22C4)." >}}

## Quick Exam Checkpoints

- **IF center frequency:** Shipboard radar IF strips normally operate at **30 or 60 MHz** {{< q "8-22C2" >}}, rather than 455 kHz or 10.7 MHz.
- **Bandwidth vs. range scale:** **Short range** pairs a narrow pulse with a **wide** IF bandwidth; **long range** pairs a wide pulse with a **narrow** IF bandwidth {{< q "8-22C3" >}}.
- **Overcoupling and log response:** Overcoupling causes **oscillations** {{< q "8-22C1" >}}, and logarithmic IF amplifiers provide **greater dynamic range** than linear designs {{< q "8-22C4" >}}.
- **Gain math and AGC span:** Boosting $2\ \mu\text{V}$ to $2\text{ V}$ is a $10^6$ voltage ratio, giving $20 \log_{10}(10^6) = \mathbf{120\text{ dB}}$ {{< q "8-22C5" >}}; AGC and IAGC typically vary between **20 and 40 dB** {{< q "8-22C6" >}}.

{{< pool-quiz >}}
