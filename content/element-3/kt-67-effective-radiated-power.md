---
title: "Effective Radiated Power"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 67
weight: 67
status: "draft"
summary: "Commercial repeater ERP link-budget calculations summing duplexer, circulator, and feedline losses with antenna gain."
questions:
  - "3-67J1"
  - "3-67J2"
  - "3-67J3"
  - "3-67J4"
  - "3-67J5"
  - "3-67J6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

FCC station licenses for commercial VHF/UHF repeaters, coast stations, and land-mobile base stations do *not* just regulate raw transmitter wattage—they cap **Effective Radiated Power (ERP)**, which is the actual net RF power radiated in the antenna's favored direction after accounting for **every decibel lost** in duplexers, ferrite isolators/circulators, and long tower feedlines, plus **every decibel gained** by a directional or collinear tower antenna! All six questions in Key Topic 67 follow one identical, super-clean 2-step recipe.

---

## The Universal 2-Step ERP Recipe

Because decibels are logarithmic, you simply **add gains and subtract losses** first to get one **Net System Gain ($\text{dB}_{\text{net}}$)**, then convert that single number into a power multiplier:

$$\text{dB}_{\text{net}} = \text{Antenna Gain (dB)} - \text{Feedline Loss (dB)} - \text{Duplexer/Circulator Loss (dB)}$$

$$\text{ERP} = P_{\text{TX}} \times 10^{(\text{dB}_{\text{net}} / 10)}$$

### Quick Mental-Math Multiplier Table (No Calculator Needed!)

Every single question in Key Topic 67 lands on one of just **six tiny net dB values** (`-3, -2, -1, 0, +1, +3 dB`):

| Net System Gain ($\text{dB}_{\text{net}}$) | Exact Power Multiplier ($10^{\text{dB}/10}$) | Mental-Math Meaning |
| :---: | :---: | :--- |
| **$-3\text{ dB}$** | **$0.501$** ($\approx \div 2$) | Cut TX power in **half** |
| **$-2\text{ dB}$** | **$0.631$** | ~63% of TX power |
| **$-1\text{ dB}$** | **$0.794$** | ~79.4% of TX power |
| **$0\text{ dB}$** | **$1.000$** | **Exact tie!** ERP = TX power |
| **$+1\text{ dB}$** | **$1.259$** | ~126% of TX power (+26%) |
| **$+3\text{ dB}$** | **$1.995$** ($\approx \times 2$) | **Double** TX power |

---

## All Six Worked Repeater ERP Calculations

Walk through each official repeater configuration step-by-step:

1. **$50\text{ W}$ TX, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, $6\text{ dB}$ antenna gain (`3-67J1`):**
   - $\text{dB}_{\text{net}} = -4 - 3 + 6 = \mathbf{-1\text{ dB}}$
   - $\text{ERP} = 50\text{ W} \times 10^{-0.1} = 50 \times 0.7943 = \mathbf{39.7\text{ watts}}$ {{< q "3-67J1" >}}

2. **$75\text{ W}$ TX, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, $10\text{ dB}$ antenna gain (`3-67J2`):**
   - $\text{dB}_{\text{net}} = -4 - 3 + 10 = \mathbf{+3\text{ dB}}$ (power doubles!)
   - $\text{ERP} = 75\text{ W} \times 2 = \mathbf{150\text{ watts}}$ {{< q "3-67J2" >}}

3. **$75\text{ W}$ TX, $5\text{ dB}$ feedline loss, $4\text{ dB}$ duplexer/circulator loss, $6\text{ dB}$ antenna gain (`3-67J3`):**
   - $\text{dB}_{\text{net}} = -5 - 4 + 6 = \mathbf{-3\text{ dB}}$ (power halves!)
   - $\text{ERP} = 75\text{ W} \times 10^{-0.3} = 75 \times 0.5012 = \mathbf{37.6\text{ watts}}$ {{< q "3-67J3" >}}

4. **$100\text{ W}$ TX, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, $7\text{ dB}$ antenna gain (`3-67J4`):**
   - $\text{dB}_{\text{net}} = -4 - 3 + 7 = \mathbf{0\text{ dB}}$ (exact break-even!)
   - $\text{ERP} = 100\text{ W} \times 1 = \mathbf{100\text{ watts}}$ {{< q "3-67J4" >}}

5. **$100\text{ W}$ TX, $5\text{ dB}$ feedline loss, $4\text{ dB}$ duplexer/circulator loss, $10\text{ dB}$ antenna gain (`3-67J5`):**
   - $\text{dB}_{\text{net}} = -5 - 4 + 10 = \mathbf{+1\text{ dB}}$
   - $\text{ERP} = 100\text{ W} \times 10^{+0.1} = 100 \times 1.2589 = \mathbf{126\text{ watts}}$ {{< q "3-67J5" >}}

6. **$50\text{ W}$ TX, $5\text{ dB}$ feedline loss, $4\text{ dB}$ duplexer/circulator loss, $7\text{ dB}$ antenna gain (`3-67J6`):**
   - $\text{dB}_{\text{net}} = -5 - 4 + 7 = \mathbf{-2\text{ dB}}$
   - $\text{ERP} = 50\text{ W} \times 10^{-0.2} = 50 \times 0.6310 = \mathbf{31.5\text{ watts}}$ {{< q "3-67J6" >}}

{{< diagram src="diagrams/e3-kt67/repeater-erp-link-budget.svg" caption="Commercial repeater signal-flow link budget and net dB power multiplier ladder (3-67J1–3-67J6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Sign Sanity Check (`3-67J1`–`3-67J6`):** Look at whether $\text{dB}_{\text{net}}$ is negative, zero, or positive *before* touching a calculator!
  - If $\text{dB}_{\text{net}} < 0$, ERP **must be LESS than $P_{\text{TX}}$** (immediately knocks out inflated distractors!).
  - If $\text{dB}_{\text{net}} = 0$, ERP **equals $P_{\text{TX}}$** (`3-67J4`: `100 W`).
  - If $\text{dB}_{\text{net}} > 0$, ERP **must be GREATER than $P_{\text{TX}}$**.

{{< pool-quiz >}}
