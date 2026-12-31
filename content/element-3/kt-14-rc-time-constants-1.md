---
title: "RC Time Constants-1"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 14
weight: 14
status: "draft"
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

## Overview & Commercial Radio Context

Every time an AGC (Automatic Gain Control) attack/release circuit smooths out fading HF signals, a high-voltage transmitter power supply bleeds down safely after shutdown, a radar pulse-forming network shapes a trigger spike, or a squelch tail holds a repeater carrier briefly after a voice transmission ends, an **RC or RL transient curve** is doing the timing. Capacitors resist sudden changes in *voltage*, while inductors resist sudden changes in *current*. Neither reaches its final value instantaneously—instead, both follow an identical, universal exponential curve governed by a single metric: the **time constant ($\tau$)**.

---

## Defining One Time Constant ($\tau$) for RC and RL Circuits

### RC Circuits (Capacitor Voltage)
In a resistor-capacitor (RC) circuit connected to a DC supply $V_S$, the capacitor initially has $0\text{ V}$ across it, so maximum charging current rushes in at $t = 0$. As charge accumulates on the plates, the rising capacitor voltage pushes back against the supply voltage, gradually slowing the charging rate in an exponential decay toward $V_S$.

The **time constant** ($\tau$, Greek letter *tau*) of an RC circuit is simply the product of resistance and capacitance:
$$\tau = R \times C \quad (\text{seconds} = \text{ohms} \times \text{farads})$$

By mathematical definition (derived from $1 - e^{-1} = 1 - 0.3679 = 0.6321$), **one time constant is the term for the time required for the capacitor in an RC circuit to be charged to 63.2% of the supply voltage** {{< q "3-14B1" >}}. Put the other way around, **the meaning of "time constant of an RC circuit" is the time required to charge the capacitor in the circuit to 63.2% of the supply voltage** {{< q "3-14B2" >}} (or, during discharge, the time required for the capacitor voltage to drop *by* $63.2\%$ down *to* $36.8\%$ of its starting voltage).

### RL Circuits (Inductor Current)
In a resistor-inductor (RL) circuit connected to a DC supply, back EMF (Lenz's law) opposes the sudden onset of current. Here, it is **current** (not voltage!) that rises exponentially toward its steady-state maximum $I_{\max} = V_S / R$.

The time constant of an RL circuit is the ratio of inductance to resistance:
$$\tau = \frac{L}{R} \quad (\text{seconds} = \text{henries} / \text{ohms})$$

Notice the exact symmetry with RC circuits, with one critical swap (*voltage* $\leftrightarrow$ *current*): **one time constant is the term for the time required for the current in an RL circuit to build up to 63.2% of the maximum value** {{< q "3-14B3" >}}. Explicitly, **the meaning of "time constant of an RL circuit" is the time required for the current in the circuit to build up to 63.2% of the maximum value** {{< q "3-14B4" >}}.

---

## The Universal Exponential Table (1τ Through 5τ)

Why do engineers love time constants? Because during *every* successive time constant interval $\tau$, the circuit closes **63.2% of whatever gap remains** (and leaves **36.8%** of the remaining gap). Using $e^{-t/\tau}$:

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

Look closely at the **$2\tau$** row, which is tested directly in both charging and discharging directions:
- **After two time constants ($2\tau$), a charging capacitor in an RC circuit is charged to 86.5% of the supply voltage** {{< q "3-14B5" >}}.
  *(Step-by-step intuition: After $1\tau$, it reaches $63.2\%$, leaving $36.8\%$ to go. During the 2nd $\tau$, it climbs $63.2\%$ of that remaining $36.8\%$: $0.632 \times 36.8\% = 23.3\%$. Total $= 63.2\% + 23.3\% = \mathbf{86.5\%}$!)*
- **After two time constants ($2\tau$), a discharging capacitor in an RC circuit is discharged *to* 13.5% of its starting voltage** {{< q "3-14B6" >}}.
  *(Notice the complement: $100\% - 86.5\% = \mathbf{13.5\%}$, or $0.368 \times 0.368 = 0.1354 = 13.5\%$!)*

In practice, technicians treat **$5\tau$** ($99.3\%$ charged / $0.7\%$ remaining) as effectively complete. That is why safety standards require waiting at least 5 RC time constants after unplugging a high-voltage transmitter before checking its bleeder-discharged filter capacitors with a voltmeter.

{{< diagram src="diagrams/e3-kt14/universal-time-constant-curves.svg" caption="Universal RC and RL exponential charging (1 − e⁻ⁿ) and discharging (e⁻ⁿ) curves from 0τ to 5τ showing 63.2%/36.8% at 1τ and 86.5%/13.5% at 2τ (3-14B1–3-14B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **RC = Voltage, RL = Current (`3-14B4`):** In an RL circuit, the time constant measures the buildup of **current** (not voltage!) to **63.2%** of its maximum value. (Voltage across the inductor actually *starts* at 100% and decays *down* to 36.8% at $1\tau$!)
- **Discharged *TO* vs. Discharged *BY* (`3-14B6`):** Question `3-14B6` asks what percentage the capacitor is discharged **to** after $2\tau$. It drops *by* $86.5\%$, leaving **$13.5\%$** remaining! Don't pick `86.5%` for discharge!
- **63.2% vs. 36.8%:** Charging at $1\tau$ is **63.2%** (`3-14B2`, `3-14B4`); $36.8\%$ is what remains during discharge at $1\tau$.

{{< pool-quiz >}}
