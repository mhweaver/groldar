---
title: "RC Time Constants-2"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 15
weight: 15
status: "draft"
summary: "Why single, two-in-series, and two-in-parallel identical R and C networks share the exact same time constant τ."
questions:
  - "3-15B1"
  - "3-15B2"
  - "3-15B3"
  - "3-15B4"
  - "3-15B5"
  - "3-15B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 15 — 3-15B1 through 3-15B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Series & Parallel RC Networks"
---

## Overview & Commercial Radio Context

In high-voltage RF transmitter power supplies, single electrolytic capacitors often cannot withstand the full DC plate/rail voltage alone (say 800 V DC), so engineers wire two identical capacitors in **series** to double the working voltage—and wire equalizing/bleeder resistors across each capacitor to balance the DC voltage split and safely bleed off lethal charge after power-down. Conversely, low-voltage high-current rails wire multiple capacitors and bleeders in **parallel**. Key Topic 15 tests your ability to calculate the RC time constant $\tau = R_T \times C_T$ across single, all-series, and all-parallel RC networks—and reveals a remarkable mathematical symmetry that makes these calculations nearly instantaneous.

---

## Core Formula & Metric-Prefix Shortcuts

The RC time constant is always the product of **total equivalent resistance** and **total equivalent capacitance**:

$$\tau = R_T \times C_T$$

Two unit pairings eliminate almost every exponent mistake:
1. **Megohms $\times$ Microfarads $=$ Seconds:**
   $$(1\text{ M}\Omega) \times (1\ \mu\text{F}) = (10^6\ \Omega) \times (10^{-6}\text{ F}) = \mathbf{1\text{ second}}$$
2. **Kilohms $\times$ Microfarads $=$ Milliseconds** (divide by $1{,}000$ to get seconds):
   $$(1\text{ k}\Omega) \times (1\ \mu\text{F}) = (10^3\ \Omega) \times (10^{-6}\text{ F}) = 10^{-3}\text{ s} = 0.001\text{ s}$$

### Single-Component Baseline Calculations

* **Single $100\ \mu\text{F}$ capacitor and $470\text{ k}\Omega$ resistor in series:**
  $$R_T = 470\text{ k}\Omega = 0.47\text{ M}\Omega, \quad C_T = 100\ \mu\text{F}$$
  $$\tau = 0.47\text{ M}\Omega \times 100\ \mu\text{F} = \mathbf{47\text{ seconds}}$$ {{< q "3-15B3" >}}

* **Single $220\ \mu\text{F}$ capacitor and $1\text{ M}\Omega$ resistor in parallel:**
  *(When discharging through its parallel bleeder resistor, a single $R$ and single $C$ simply form one closed RC loop, so $\tau = R \times C$ is identical whether drawn as a series charging loop or a parallel discharge loop!)*
  $$\tau = 1\text{ M}\Omega \times 220\ \mu\text{F} = \mathbf{220\text{ seconds}}$$ {{< q "3-15B4" >}}

---

## The Beautiful Cancellation Rule for Equal Series or Parallel RC Pairs

Now suppose you take **two identical resistors ($R, R$)** and **two identical capacitors ($C, C$)** and connect all four components either **all in series** or **all in parallel**. Remember from Key Topic 4 that resistors and capacitors combine in *exact opposite ways*:

### Case 1: All Four Components in Parallel
- Two equal capacitors in parallel **double** total capacitance: $C_T = C + C = 2C$.
- Two equal resistors in parallel **halve** total resistance: $R_T = R / 2$.
- Multiply them together:
  $$\tau = R_T \times C_T = \left(\frac{R}{2}\right) \times (2C) = R \times C$$
The factors of $2$ and $\frac{1}{2}$ **cancel completely**!

Let's verify both all-parallel exam problems step by step:
- **Two $220\ \mu\text{F}$ capacitors and two $1\text{ M}\Omega$ resistors all in parallel:**
  $C_T = 220 + 220 = 440\ \mu\text{F}$; $R_T = 1\text{ M}\Omega / 2 = 0.5\text{ M}\Omega$.
  $$\tau = 0.5\text{ M}\Omega \times 440\ \mu\text{F} = \mathbf{220\text{ seconds}}$$ {{< q "3-15B1" >}}

- **Two $100\ \mu\text{F}$ capacitors and two $470\text{ k}\Omega$ resistors all in parallel:**
  $C_T = 100 + 100 = 200\ \mu\text{F}$; $R_T = 470\text{ k}\Omega / 2 = 235\text{ k}\Omega = 0.235\text{ M}\Omega$.
  $$\tau = 0.235\text{ M}\Omega \times 200\ \mu\text{F} = \mathbf{47\text{ seconds}}$$ {{< q "3-15B5" >}}

### Case 2: All Four Components in Series
- Two equal capacitors in series **halve** total capacitance: $C_T = C / 2$.
- Two equal resistors in series **double** total resistance: $R_T = R + R = 2R$.
- Multiply them together:
  $$\tau = R_T \times C_T = (2R) \times \left(\frac{C}{2}\right) = R \times C$$
Once again, the factors of $2$ and $\frac{1}{2}$ **cancel completely**!

Let's verify both all-series exam problems step by step:
- **Two $100\ \mu\text{F}$ capacitors and two $470\text{ k}\Omega$ resistors all in series:**
  $C_T = 100 / 2 = 50\ \mu\text{F}$; $R_T = 470 + 470 = 940\text{ k}\Omega = 0.94\text{ M}\Omega$.
  $$\tau = 0.94\text{ M}\Omega \times 50\ \mu\text{F} = \mathbf{47\text{ seconds}}$$ {{< q "3-15B2" >}}

- **Two $220\ \mu\text{F}$ capacitors and two $1\text{ M}\Omega$ resistors all in series:**
  $C_T = 220 / 2 = 110\ \mu\text{F}$; $R_T = 1 + 1 = 2\text{ M}\Omega$.
  $$\tau = 2\text{ M}\Omega \times 110\ \mu\text{F} = \mathbf{220\text{ seconds}}$$ {{< q "3-15B6" >}}

*(Important Caveat for Real Bench Work: This neat cancellation works whenever the count of identical resistors equals the count of identical capacitors AND all components share the same topology—all series or all parallel. If a circuit mixes series capacitors with parallel resistors—or uses unequal values—always compute $R_T$ and $C_T$ individually first before multiplying!)*

{{< diagram src="diagrams/e3-kt15/rc-series-parallel-symmetry.svg" caption="RC time constant symmetry across single, two-in-series, and two-in-parallel identical R and C components: ×2 and ÷2 cancel so all three yield 220 s (3-15B1–3-15B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Double-Adding or Double-Halving:** Students often forget that capacitors combine opposite to resistors—accidentally getting $4\times$ ($440\text{ s}$ or $880\text{ s}$) or $\frac{1}{4}\times$ ($55\text{ s}$). Always verify: series **doubles R, halves C**; parallel **halves R, doubles C**.
- **Decimal Errors with $470\text{ k}\Omega$:** Convert $470\text{ k}\Omega$ straight to **$0.47\text{ M}\Omega$** so you can multiply by $\mu\text{F}$ directly to get seconds: $0.47 \times 100 = 47\text{ s}$ (never $4.7\text{ s}$ or $470\text{ s}$).

{{< pool-quiz >}}
