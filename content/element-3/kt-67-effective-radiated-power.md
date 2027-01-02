---
title: "Effective Radiated Power"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 67
weight: 67
status: "fact-checked"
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

Commercial FCC station authorizations for VHF/UHF repeaters, coast stations, and land-mobile base stations regulate **Effective Radiated Power (ERP)** rather than raw transmitter bench output alone. ERP is the net power radiated in the antenna's favored direction after subtracting losses through duplexers, [ferrite isolators and circulators]({{< relref "/element-3/kt-63-antenna-theory.md" >}}), and [coaxial feedlines]({{< relref "/element-3/kt-66-transmission-lines.md" >}}), and then adding the directional gain of the antenna. Using the decibel power relationships from [Power Relationships]({{< relref "/element-3/kt-13-power-relationships.md" >}}), every repeater ERP problem reduces to a straightforward two-step calculation.

## The Two-Step ERP Procedure

Because decibels convert cascaded gains and losses into addition and subtraction, sum all system dB changes first to obtain a single **Net System Gain ($\text{dB}_{\text{net}}$)**, then apply that net gain to transmitter power output ($P_{\text{TX}}$):

$$\text{dB}_{\text{net}} = \text{Antenna Gain (dB)} - \text{Feedline Loss (dB)} - \text{Duplexer/Circulator Loss (dB)}$$

$$\text{ERP} = P_{\text{TX}} \times 10^{(\text{dB}_{\text{net}} / 10)}$$

### Mental-Math Multiplier Table

Each ERP problem in this topic evaluates to one of six net decibel values (`-3, -2, -1, 0, +1, +3 dB`):

| Net System Gain ($\text{dB}_{\text{net}}$) | Exact Power Multiplier ($10^{\text{dB}/10}$) | Approximate Scaling |
| :---: | :---: | :--- |
| **$-3\text{ dB}$** | **$0.501$** ($\approx \div 2$) | Half of TX power |
| **$-2\text{ dB}$** | **$0.631$** | ~63% of TX power |
| **$-1\text{ dB}$** | **$0.794$** | ~79.4% of TX power |
| **$0\text{ dB}$** | **$1.000$** | Exact break-even (ERP = TX power) |
| **$+1\text{ dB}$** | **$1.259$** | ~126% of TX power (+26%) |
| **$+3\text{ dB}$** | **$1.995$** ($\approx \times 2$) | Double TX power |

## Worked Repeater ERP Calculations

Apply the two-step recipe across all six commercial repeater configurations:

1. **$50\text{ W}$ TX, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, $6\text{ dB}$ antenna gain:**
   - $\text{dB}_{\text{net}} = -4 - 3 + 6 = \mathbf{-1\text{ dB}}$
   - $\text{ERP} = 50\text{ W} \times 10^{-0.1} = 50 \times 0.7943 = \mathbf{39.7\text{ watts}}$ {{< q "3-67J1" >}}

2. **$75\text{ W}$ TX, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, $10\text{ dB}$ antenna gain:**
   - $\text{dB}_{\text{net}} = -4 - 3 + 10 = \mathbf{+3\text{ dB}}$ (power doubles)
   - $\text{ERP} = 75\text{ W} \times 2 = \mathbf{150\text{ watts}}$ {{< q "3-67J2" >}}

3. **$75\text{ W}$ TX, $5\text{ dB}$ feedline loss, $4\text{ dB}$ duplexer/circulator loss, $6\text{ dB}$ antenna gain:**
   - $\text{dB}_{\text{net}} = -5 - 4 + 6 = \mathbf{-3\text{ dB}}$ (power halves)
   - $\text{ERP} = 75\text{ W} \times 10^{-0.3} = 75 \times 0.5012 = \mathbf{37.6\text{ watts}}$ {{< q "3-67J3" >}}

4. **$100\text{ W}$ TX, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, $7\text{ dB}$ antenna gain:**
   - $\text{dB}_{\text{net}} = -4 - 3 + 7 = \mathbf{0\text{ dB}}$ (exact break-even)
   - $\text{ERP} = 100\text{ W} \times 1 = \mathbf{100\text{ watts}}$ {{< q "3-67J4" >}}

5. **$100\text{ W}$ TX, $5\text{ dB}$ feedline loss, $4\text{ dB}$ duplexer/circulator loss, $10\text{ dB}$ antenna gain:**
   - $\text{dB}_{\text{net}} = -5 - 4 + 10 = \mathbf{+1\text{ dB}}$
   - $\text{ERP} = 100\text{ W} \times 10^{+0.1} = 100 \times 1.2589 = \mathbf{126\text{ watts}}$ {{< q "3-67J5" >}}

6. **$50\text{ W}$ TX, $5\text{ dB}$ feedline loss, $4\text{ dB}$ duplexer/circulator loss, $7\text{ dB}$ antenna gain:**
   - $\text{dB}_{\text{net}} = -5 - 4 + 7 = \mathbf{-2\text{ dB}}$
   - $\text{ERP} = 50\text{ W} \times 10^{-0.2} = 50 \times 0.6310 = \mathbf{31.5\text{ watts}}$ {{< q "3-67J6" >}}

{{< diagram src="diagrams/e3-kt67/repeater-erp-link-budget.svg" caption="Commercial repeater signal-flow link budget and net dB power multiplier ladder (3-67J1–3-67J6)." >}}

## Quick Exam Checkpoints

- **Check the sign of $\text{dB}_{\text{net}}$ first:** Before computing the multiplier, note whether total losses exceed antenna gain:
  - When $\text{dB}_{\text{net}} < 0$, ERP is **less** than $P_{\text{TX}}$ {{< q "3-67J1" >}} {{< q "3-67J3" >}} {{< q "3-67J6" >}}.
  - When $\text{dB}_{\text{net}} = 0$, ERP **equals** $P_{\text{TX}}$ {{< q "3-67J4" >}}.
  - When $\text{dB}_{\text{net}} > 0$, ERP is **greater** than $P_{\text{TX}}$ {{< q "3-67J2" >}} {{< q "3-67J5" >}}.

{{< pool-quiz >}}
