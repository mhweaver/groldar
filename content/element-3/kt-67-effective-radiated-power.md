---
title: "Effective Radiated Power"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 67
weight: 67
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"

---

Commercial FCC station authorizations for VHF/UHF repeaters, coast stations, and land-mobile base stations regulate **Effective Radiated Power (ERP)** rather than raw transmitter bench output alone. ERP is the net power radiated in the antenna's favored direction after subtracting losses through duplexers, [ferrite isolators and circulators]({{< relref "/element-3/kt-63-antenna-theory.md" >}}), and [coaxial feedlines]({{< relref "/element-3/kt-66-transmission-lines.md" >}}), and then adding the directional gain of the antenna. Using the decibel power relationships from [Power Relationships]({{< relref "/element-3/kt-13-power-relationships.md" >}}), every repeater ERP problem reduces to a straightforward two-step calculation.

## The Two-Step ERP Procedure

Because decibels convert cascaded gains and losses into addition and subtraction, sum all system dB changes first to obtain a single **Net System Gain ($\text{dB}_{\text{net}}$)**, then apply that net gain to transmitter power output ($P_{\text{TX}}$):

$$\text{dB}_{\text{net}} = \text{Antenna Gain (dB)} - \text{Feedline Loss (dB)} - \text{Duplexer/Circulator Loss (dB)}$$

$$\text{ERP} = P_{\text{TX}} \times 10^{(\text{dB}_{\text{net}} / 10)}$$

### Mental-Math Multiplier Table

Common net decibel values in simple repeater link budgets include `-3`, `-2`, `-1`, `0`, `+1`, and `+3 dB`:

| Net System Gain ($\text{dB}_{\text{net}}$) | Exact Power Multiplier ($10^{\text{dB}/10}$) | Approximate Scaling |
| :---: | :---: | :--- |
| **$-3\text{ dB}$** | $0.501$ ($\approx \div 2$) | Half of TX power |
| **$-2\text{ dB}$** | $0.631$ | ~63% of TX power |
| **$-1\text{ dB}$** | $0.794$ | ~79.4% of TX power |
| **$0\text{ dB}$** | $1.000$ | Exact break-even (ERP = TX power) |
| **$+1\text{ dB}$** | $1.259$ | ~126% of TX power (+26%) |
| **$+3\text{ dB}$** | $1.995$ ($\approx \times 2$) | Double TX power |

## Three Representative Link-Budget Cases

Walking through one net-loss, one break-even, and one net-gain station shows why trimming feedline loss or stepping up antenna gain often outperforms buying a bigger transmitter:

- **Net Loss ($\text{dB}_{\text{net}} < 0$):** A $75\text{ W}$ transmitter feeding $5\text{ dB}$ of coax loss, $4\text{ dB}$ of duplexer/circulator loss, and a $6\text{ dB}$ antenna suffers $-5 - 4 + 6 = -3\text{ dB}$ net. Half of the transmitter's power vanishes before leaving the tower, leaving $\text{ERP} = 75 \times 0.5012 \approx \mathbf{37.6\text{ watts}}$ {{< q "3-67J3" >}}.
- **Break-Even ($\text{dB}_{\text{net}} = 0$):** With a $100\text{ W}$ transmitter, $4\text{ dB}$ feedline loss, $3\text{ dB}$ duplexer/circulator loss, and a $7\text{ dB}$ antenna, losses and gain cancel cleanly ($-4 - 3 + 7 = 0\text{ dB}$), so radiated ERP equals the transmitter rating: **$100\text{ watts}$** {{< q "3-67J4" >}}.
- **Net Gain ($\text{dB}_{\text{net}} > 0$):** Pair a $75\text{ W}$ transmitter with those same $4\text{ dB} + 3\text{ dB}$ losses and a $10\text{ dB}$ antenna: $-4 - 3 + 10 = +3\text{ dB}$ doubles the effective signal to $\mathbf{150\text{ watts}}$ {{< q "3-67J2" >}}—four times the radiated power of the $-3\text{ dB}$ site above using the *exact same* $75\text{ W}$ radio.

### Repeater Link-Budget Comparison Table

| $P_{\text{TX}}$ | Feedline Loss | Duplexer / Circulator Loss | Antenna Gain | $\text{dB}_{\text{net}}$ | ERP | Engineering Takeaway | Pool Ref |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | --- |
| $50\text{ W}$ | $4\text{ dB}$ | $3\text{ dB}$ | $6\text{ dB}$ | $-1\text{ dB}$ | $39.7\text{ W}$ | Antenna nearly offsets losses (~79% radiated) | {{< q "3-67J1" >}} |
| $75\text{ W}$ | $4\text{ dB}$ | $3\text{ dB}$ | $10\text{ dB}$ | $+3\text{ dB}$ | $150\text{ W}$ | Higher-gain antenna doubles effective output | {{< q "3-67J2" >}} |
| $75\text{ W}$ | $5\text{ dB}$ | $4\text{ dB}$ | $6\text{ dB}$ | $-3\text{ dB}$ | $37.6\text{ W}$ | Lossy coax/duplexer halves transmitter output | {{< q "3-67J3" >}} |
| $100\text{ W}$ | $4\text{ dB}$ | $3\text{ dB}$ | $7\text{ dB}$ | $0\text{ dB}$ | $100\text{ W}$ | Gain exactly compensates total system loss | {{< q "3-67J4" >}} |
| $100\text{ W}$ | $5\text{ dB}$ | $4\text{ dB}$ | $10\text{ dB}$ | $+1\text{ dB}$ | $126\text{ W}$ | Modest net gain (+26%) overcomes 9 dB loss | {{< q "3-67J5" >}} |
| $50\text{ W}$ | $5\text{ dB}$ | $4\text{ dB}$ | $7\text{ dB}$ | $-2\text{ dB}$ | $31.5\text{ W}$ *(31.55 W)* | 9 dB loss drops ERP to ~63% of bench rating | {{< q "3-67J6" >}} |

{{< diagram src="diagrams/e3-kt67/repeater-erp-link-budget.svg" caption="Commercial repeater signal-flow link budget and net dB power multiplier ladder (3-67J1–3-67J6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Net $-1\text{ dB}$ ($50\text{ W}$ TX) | $50 \times 0.794 \approx 39.7\text{ W}$ | {{< q "3-67J1" >}} |
| Net $+3\text{ dB}$ ($75\text{ W}$ TX) | Doubles power: $75 \times 2 = 150\text{ W}$ | {{< q "3-67J2" >}} |
| Net $-3\text{ dB}$ ($75\text{ W}$ TX) | Halves power: $75 \times 0.501 \approx 37.6\text{ W}$ | {{< q "3-67J3" >}} |
| Net $0\text{ dB}$ ($100\text{ W}$ TX) | Break-even: ERP equals $100\text{ W}$ | {{< q "3-67J4" >}} |
| Net $+1\text{ dB}$ ($100\text{ W}$ TX) | $100 \times 1.259 \approx 126\text{ W}$ | {{< q "3-67J5" >}} |
| Net $-2\text{ dB}$ ($50\text{ W}$ TX) | $50 \times 0.631 \approx 31.5\text{ W}$ | {{< q "3-67J6" >}} |

{{< pool-quiz >}}
