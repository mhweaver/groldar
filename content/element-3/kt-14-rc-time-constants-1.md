---
title: "RC Time Constants-1"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 14
weight: 14
status: "fact-checked"
summary: "Universal RC (τ = RC) and RL (τ = L/R) exponential charging and discharging percentages at 1τ (63.2%/36.8%) through 5τ."
questions:
  - "3-14B1"
  - "3-14B2"
  - "3-14B3"
  - "3-14B4"
  - "3-14B5"
  - "3-14B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 14 — 3-14B1 through 3-14B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), RC & RL Time Constants"
---

RC and RL transient curves govern the timing of many radio circuits, from automatic gain control (AGC) attack and release networks to transmitter bleeder circuits, radar pulse-forming networks, and repeater squelch tails. Capacitors oppose sudden changes in *voltage*, whereas inductors oppose sudden changes in *current*. Rather than reaching their final values instantaneously, both follow the same exponential curve scaled by a single parameter: the **time constant ($\tau$)**.

## Defining One Time Constant ($\tau$) for RC and RL Circuits

### RC Circuits (Capacitor Voltage)
In a resistor-capacitor (RC) circuit connected to a DC supply $V_S$, the capacitor initially has $0\text{ V}$ across it, so maximum charging current rushes in at $t = 0$. As charge accumulates on the plates, the rising capacitor voltage pushes back against the supply voltage, gradually slowing the charging rate in an exponential decay toward $V_S$.

The **time constant** ($\tau$, Greek letter *tau*) of an RC circuit is simply the product of resistance and capacitance:
$$\tau = R \times C \quad (\text{seconds} = \text{ohms} \times \text{farads})$$

By mathematical definition ($1 - e^{-1} = 1 - 0.3679 = 0.6321$), **one RC time constant** is the time required for the capacitor to charge to **63.2% of the supply voltage** {{< q "3-14B1" >}} {{< q "3-14B2" >}} (or, during discharge, to drop *by* $63.2\%$ down *to* $36.8\%$ of its starting voltage).

### RL Circuits (Inductor Current)
In a resistor-inductor (RL) circuit connected to a DC supply, back EMF (Lenz's law) opposes the sudden onset of current. Here, **current** (not voltage) rises exponentially toward its steady-state maximum $I_{\max} = V_S / R$.

The time constant of an RL circuit is the ratio of inductance to resistance:
$$\tau = \frac{L}{R} \quad (\text{seconds} = \text{henries} / \text{ohms})$$

With voltage swapped for current, **one RL time constant** is the time required for circuit current to build up to **63.2% of its maximum value** {{< q "3-14B3" >}} {{< q "3-14B4" >}}.

## The Universal Exponential Table (1τ Through 5τ)

Time constants simplify transient analysis because during *every* successive interval $\tau$, the circuit closes **63.2% of whatever gap remains** (and leaves **36.8%** of the remaining gap). Using $e^{-t/\tau}$:

* **Charging / Build-up Equation:** $\%\text{ of Final Value} = \left(1 - e^{-n}\right) \times 100\%$
* **Discharging / Decay Equation:** $\%\text{ of Starting Value} = e^{-n} \times 100\%$

where $n = t / \tau$ is the number of elapsed time constants:

| Elapsed Time ($n\tau$) | Charging (RC Voltage or RL Current) | Discharging / Decay Remaining |
| :---: | :---: | :---: |
| **$0\tau$** | $0.0\%$ | $100.0\%$ |
| **$1\tau$** | **$63.2\%$** | $36.8\%$ |
| **$2\tau$** | **$86.5\%$** {{< q "3-14B5" >}} | **$13.5\%$** {{< q "3-14B6" >}} |
| **$3\tau$** | $95.0\%$ | $5.0\%$ |
| **$4\tau$** | $98.2\%$ | $1.8\%$ |
| **$5\tau$** | $99.3\%$ ("Fully charged / discharged") | $0.7\%$ |

At **$2\tau$**, step through the same 63.2%-of-the-remaining-gap rule:
- During charging, $1\tau$ leaves $36.8\%$ to go; the second $\tau$ covers $0.632 \times 36.8\% = 23.3\%$, reaching $63.2\% + 23.3\% = \mathbf{86.5\%}$ of supply voltage.
- During discharging, each $\tau$ multiplies the remaining voltage by $0.368$, leaving $0.368 \times 0.368 = 0.1354 = \mathbf{13.5\%}$ (the exact complement of $86.5\%$: $100\% - 86.5\% = 13.5\%$).

In practice, technicians treat **$5\tau$** ($99.3\%$ charged / $0.7\%$ remaining) as effectively complete. That is why safety procedures require waiting at least 5 RC time constants after disconnecting a high-voltage transmitter—and still discharging filter capacitors safely as covered in [RADAR Safety]({{< relref "/element-8/kt-50-safety.md" >}})—while series and parallel bleeder networks follow the scaling rules in [RC Time Constants-2]({{< relref "/element-3/kt-15-rc-time-constants-2.md" >}}).

{{< diagram src="diagrams/e3-kt14/universal-time-constant-curves.svg" caption="Universal RC and RL exponential charging (1 − e⁻ⁿ) and discharging (e⁻ⁿ) curves from 0τ to 5τ showing 63.2%/36.8% at 1τ and 86.5%/13.5% at 2τ (3-14B1–3-14B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| $1\tau$ RC charging definition | Capacitor voltage reaches **63.2%** of supply | {{< q "3-14B1" >}} {{< q "3-14B2" >}} |
| $1\tau$ RL buildup definition | Inductor **current** reaches **63.2%** of maximum | {{< q "3-14B3" >}} {{< q "3-14B4" >}} |
| $2\tau$ RC charging level | **86.5%** of supply voltage | {{< q "3-14B5" >}} |
| $2\tau$ RC discharging level | Drops *to* **13.5%** remaining ($100\% - 86.5\%$) | {{< q "3-14B6" >}} |

{{< pool-quiz >}}
