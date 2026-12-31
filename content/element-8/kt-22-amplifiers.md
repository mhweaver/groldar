---
title: "Amplifiers"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 22
weight: 22
status: "draft"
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

## Overview & Shipboard Context

Because a classic marine radar has zero RF amplification before the crystal mixer, practically **100% of the receiver's massive signal boost**—amplifying microvolt target echoes a million times up to volt-level pulses—happens inside the multi-stage **Intermediate Frequency (IF) amplifier strip**! Key Topic 22 covers standard shipboard radar IF frequencies (**30 or 60 MHz**), why IF bandwidth switches automatically with range scale, why **logarithmic IF strips** beat linear strips on dynamic range, how to calculate **120 dB of IF voltage gain**, typical **AGC/IAGC** control ranges, and the danger of **overcoupling** high-gain IF stages.

---

## Standard Marine RADAR IF Frequency, Bandwidth Switching & Overcoupling

### 1. Standard Marine RADAR Intermediate Frequency (`8-22C2`)
Forget the `455 kHz` and `10.7 MHz` IFs used in AM/FM voice radios! To pass razor-narrow $0.05\ \mu\text{s}$ harbor radar pulses without smearing their edges, a radar IF strip needs up to $10\text{–}20\text{ MHz}$ of passband width—impossible on a 455 kHz or 10.7 MHz center frequency! Therefore, **shipboard radar IF strips typically operate at 30 or 60 MHz** {{< q "8-22C2" >}} (with 60 MHz being the most common modern marine radar standard!).

### 2. Automatic IF Bandwidth vs. Range Scale (`8-22C3`)
Remember Fourier's rule from pulse engineering: **narrower pulses require WIDER bandwidth** ($\text{BW}_{\text{opt}} \approx 1.2 / \text{PW}$)!
- On **short ranges** (e.g., 1.5 NM harbor scale), the transmitter fires ultra-**narrow** $0.05\ \mu\text{s}$ pulses—demanding a **WIDE** IF bandwidth (say 15–20 MHz) to preserve crisp steep pulse edges and sharp close-range resolution!
- On **long ranges** (e.g., 24–48 NM ocean scale), the transmitter switches to **wide** $1.0\ \mu\text{s}$ pulses—letting the receiver switch to a **NARROW** IF bandwidth (say 1–3 MHz), which slashes thermal receiver noise floor dramatically and lets faint distant freighters pop out cleanly!

Therefore, **the IF amplifier bandwidth in a RADAR receiver is wide for short ranges and narrow for long ranges** {{< q "8-22C3" >}}.

### 3. The Danger of Overcoupling in a High-Gain IF Strip (`8-22C1`)
With a million-fold ($120\text{ dB}$) voltage gain packed into a tiny metal IF box, even microscopic unintended feedback from output back to input can turn the entire IF strip into a screaming RF oscillator that blanks out the entire screen! Thus, **excessive inter-stage coupling triggers unwanted oscillations** {{< q "8-22C1" >}}. *(That is why radar IF strips sit inside compartmentalized, heavily shielded aluminum boxes with careful power-rail decoupling between every single stage!)*

---

## Logarithmic IF Dynamic Range, 120 dB Gain Math, and AGC/IAGC

### 1. Logarithmic vs. Linear IF Amplifiers (`8-22C4`)
Reinforcing Key Topic 19 (`8-19C2`), because a logarithmic IF strip boosts microvolt whispers strongly while compressing massive close-in breakwater or sea-clutter echoes without saturating, **a log-IF strip delivers a much wider dynamic range than a linear design** {{< q "8-22C4" >}}.

### 2. Calculating Voltage Gain in Decibels (`8-22C5`)
Notice the critical factor of **20** (not 10!) whenever converting a **voltage** ratio into decibels:

$$\text{Voltage Gain (dB)} = 20 \log_{10}\!\left(\frac{V_{\text{out}}}{V_{\text{in}}}\right)$$

**Worked Exam Problem (`8-22C5`):** The high-gain IF amplifiers in a RADAR receiver amplify a **$2\text{-microvolt}$** ($2 \times 10^{-6}\text{ V}$) input signal up to an output level of **$2\text{ volts}$**. What is the gain in dB?
1. Voltage ratio:
   $$\frac{V_{\text{out}}}{V_{\text{in}}} = \frac{2\text{ V}}{2 \times 10^{-6}\text{ V}} = 1{,}000{,}000 = 10^6$$
2. Convert voltage ratio to dB ($\times 20$!):
   $$\text{Gain} = 20 \log_{10}(10^6) = 20 \times 6 = \mathbf{120\text{ dB}}$$ {{< q "8-22C5" >}}
*(Trap Alert: Using $10 \log_{10}$ by mistake gives `60 dB`—distractor A! Always use **$20 \log_{10}$** for **voltages** and **currents**, and $10 \log_{10}$ for **power**!)*

### 3. AGC and IAGC Gain-Control Span (`8-22C6`)
**AGC (Automatic Gain Control)** adjusts receiver gain smoothly across slow changes, while **IAGC (Instantaneous Automatic Gain Control)** reacts pulse-by-pulse within microseconds inside each IF stage to suppress wide patches of rain or land clutter without hiding real ship targets embedded inside the clutter! **In a RADAR receiver, AGC and IAGC typically vary gain between 20 and 40 dB** {{< q "8-22C6" >}}.

{{< diagram src="diagrams/e8-kt22/radar-if-strip-bw-and-log-gain.svg" caption="Marine RADAR 30/60 MHz IF amplifier strip showing 120 dB gain math (8-22C6), AGC/IAGC 20–40 dB span (8-22C5), overcoupling warning (8-22C1), adaptive bandwidth (8-22C3), and log-IF dynamic range (8-22C4)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **IF Bandwidth Direction (`8-22C3`):** Remember **SHORT range = NARROW pulse = WIDE IF bandwidth**; **LONG range = WIDE pulse = NARROW IF bandwidth**! Never invert them!
- **20 log vs. 10 log (`8-22C5`):** $2\ \mu\text{V}$ to $2\text{ V}$ is a $10^6$ **voltage** ratio $\implies 20 \times 6 = \mathbf{120\text{ dB}}$ (NOT 60 dB!).
- **RADAR IF Frequency (`8-22C2`):** **30 or 60 MHz** (never 455 kHz or 10.7 MHz!).

{{< pool-quiz >}}
