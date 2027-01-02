---
title: "RC Time Constants-2"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 15
weight: 15
status: "fact-checked"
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

In high-voltage RF transmitter power supplies, single electrolytic capacitors often cannot withstand the full DC rail voltage alone, so engineers wire two identical capacitors in **series** to double the working voltage—and place equalizing bleeder resistors across each capacitor to balance the voltage split and discharge stored energy safely after power-down. Low-voltage, high-current rails instead wire capacitors and bleeders in **parallel**. Building on the universal exponential behavior in [RC Time Constants-1]({{< relref "/element-3/kt-14-rc-time-constants-1.md" >}}), this chapter examines how $\tau = R_T \times C_T$ behaves across single, all-series, and all-parallel RC networks.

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
  *(When discharging through its parallel bleeder resistor, a single $R$ and single $C$ form one closed RC loop, so $\tau = R \times C$ is identical whether drawn as a series charging loop or a parallel discharge loop.)*
  $$\tau = 1\text{ M}\Omega \times 220\ \mu\text{F} = \mathbf{220\text{ seconds}}$$ {{< q "3-15B4" >}}

## Cancellation Rule for Equal Series or Parallel RC Pairs

Suppose you take **two identical resistors ($R, R$)** and **two identical capacitors ($C, C$)** and connect all four components either **all in series** or **all in parallel**. As covered in [Resistance, Capacitance & Inductance]({{< relref "/element-3/kt-04-resistance-capacitance-inductance.md" >}}), resistors and capacitors combine in opposite ways:

### Case 1: All Four Components in Parallel
- Two equal capacitors in parallel **double** total capacitance: $C_T = C + C = 2C$.
- Two equal resistors in parallel **halve** total resistance: $R_T = R / 2$.
- Multiply them together:
  $$\tau = R_T \times C_T = \left(\frac{R}{2}\right) \times (2C) = R \times C$$
The factors of $2$ and $\frac{1}{2}$ **cancel completely**.

Applying this to both all-parallel configurations:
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
Once again, the factors of $2$ and $\frac{1}{2}$ **cancel completely**.

Applying this to both all-series configurations:
- **Two $100\ \mu\text{F}$ capacitors and two $470\text{ k}\Omega$ resistors all in series:**
  $C_T = 100 / 2 = 50\ \mu\text{F}$; $R_T = 470 + 470 = 940\text{ k}\Omega = 0.94\text{ M}\Omega$.
  $$\tau = 0.94\text{ M}\Omega \times 50\ \mu\text{F} = \mathbf{47\text{ seconds}}$$ {{< q "3-15B2" >}}

- **Two $220\ \mu\text{F}$ capacitors and two $1\text{ M}\Omega$ resistors all in series:**
  $C_T = 220 / 2 = 110\ \mu\text{F}$; $R_T = 1 + 1 = 2\text{ M}\Omega$.
  $$\tau = 2\text{ M}\Omega \times 110\ \mu\text{F} = \mathbf{220\text{ seconds}}$$ {{< q "3-15B6" >}}

*(Practical caveat: This cancellation holds only when the count of identical resistors equals the count of identical capacitors and every component shares the same topology—all series or all parallel. If a circuit mixes series capacitors with parallel resistors, or uses unequal component values, compute $R_T$ and $C_T$ individually before multiplying.)*

{{< diagram src="diagrams/e3-kt15/rc-series-parallel-symmetry.svg" caption="RC time constant symmetry across single, two-in-series, and two-in-parallel identical R and C components: ×2 and ÷2 cancel so all three yield 220 s (3-15B1–3-15B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Parallel pair (220 µF, 1 MΩ) | $R/2 \times 2C$ cancels → **220 s** | {{< q "3-15B1" >}} |
| Series pair (100 µF, 470 kΩ) | $2R \times C/2$ cancels → **47 s** | {{< q "3-15B2" >}} |
| Single series (100 µF, 470 kΩ) | $0.47\text{ M}\Omega \times 100\ \mu\text{F} = \mathbf{47\text{ s}}$ | {{< q "3-15B3" >}} |
| Single parallel (220 µF, 1 MΩ) | $1\text{ M}\Omega \times 220\ \mu\text{F} = \mathbf{220\text{ s}}$ | {{< q "3-15B4" >}} |
| Parallel pair (100 µF, 470 kΩ) | $R/2 \times 2C$ cancels → **47 s** | {{< q "3-15B5" >}} |
| Series pair (220 µF, 1 MΩ) | $2R \times C/2$ cancels → **220 s** | {{< q "3-15B6" >}} |

{{< pool-quiz >}}
