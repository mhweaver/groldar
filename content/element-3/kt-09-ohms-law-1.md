---
title: "Ohm’s Law-1"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 9
weight: 9
status: "draft"
summary: "Ohm's Law formulas (E = IR, I = E/R, R = E/I), voltmeter multiplier resistors, and series relay dropping resistor calculations."
questions:
  - "3-9B1"
  - "3-9B2"
  - "3-9B3"
  - "3-9B4"
  - "3-9B5"
  - "3-9B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 9 — 3-9B1 through 3-9B6)"
  - "U.S. Navy NEETS Module 1: Matter, Energy, and Direct Current (NAVEDTRA 14173), Ohm's Law & Series Circuits"
---

## Overview & Commercial Radio Context

Ohm's Law is the daily arithmetic of every electronics bench, shipboard radio room, and avionics bay. Whether you are calculating a series multiplier resistor to extend an analog panel voltmeter to 200 V DC, sizing a dropping resistor so a 62.5-volt marine relay coil can run safely off a 110 V DC shipboard bus, or verifying whether a current draw matches a schematic's expected voltage drop, Ohm's Law links **electromotive force (voltage, $E$)**, **current ($I$)**, and **resistance ($R$)** into one exact algebraic relationship.

---

## The Three Valid Forms of Ohm's Law

In any linear resistive circuit, the current flowing through a conductor is directly proportional to the applied voltage and inversely proportional to the resistance:

1. **Solving for Voltage ($E$):** $E = I \times R$
2. **Solving for Current ($I$):** $I = \frac{E}{R}$
3. **Solving for Resistance ($R$):** $R = \frac{E}{I}$

On the exam, a classic algebra check asks you to spot a scrambled formula. Knowing the three valid forms above immediately reveals that **$I = R / E$ is incorrect** {{< q "3-9B2" >}} (dividing resistance by voltage gives the reciprocal of current, $1/I$, not current). A quick dimensional sanity check catches this every time: if resistance $R$ goes up while voltage $E$ stays fixed, current $I$ must *shrink*, so $R$ belongs in the denominator ($I = E / R$), never the numerator.

### Basic Single-Step Bench Calculations

Let's walk through the three core single-step calculations that test each algebraic rearrangement directly:

* **Finding Voltage ($E = I \times R$):** Suppose a current of $2\text{ amperes}$ flows through a $50\text{-ohm}$ resistor (for instance, a resistive test load or current-sensing element). Multiplying current by resistance gives:
  $$E = 2\text{ A} \times 50\ \Omega = \mathbf{100\text{ volts}}$$ {{< q "3-9B3" >}}

* **Finding Current ($I = E / R$):** Suppose a $100\text{-ohm}$ resistor is connected directly across a $200\text{-volt}$ power rail. Dividing voltage by resistance gives:
  $$I = \frac{200\text{ V}}{100\ \Omega} = \mathbf{2\text{ amperes}}$$ {{< q "3-9B4" >}}

* **Finding Resistance ($R = E / I$):** Suppose you measure $3\text{ amperes}$ of current flowing through an unknown resistor connected across $90\text{ volts}$. Dividing voltage by current gives:
  $$R = \frac{90\text{ V}}{3\text{ A}} = \mathbf{30\text{ ohms}}$$ {{< q "3-9B5" >}}

---

## Multi-Step Series Circuit Applications: Meter Multipliers & Relay Dropping Resistors

Real-world commercial radio servicing quickly moves beyond single-resistor circuits into **series voltage-dropping circuits**, where the same current flows through every component in the loop and the individual voltage drops add up to the supply voltage ($E_{\text{total}} = E_1 + E_2$).

### 1. Calculating a Voltmeter Series Multiplier Resistor
An analog D'Arsonval meter movement is fundamentally a delicate microammeter that reaches full-scale needle deflection at a tiny fixed current—commonly $50\ \mu\text{A}$ ($50 \times 10^{-6}\text{ A}$). To turn that movement into a high-range DC voltmeter capable of reading $200\text{ V}$ at full scale, you connect a large **series multiplier resistor** in line with the meter so that at $200\text{ V}$, exactly $50\ \mu\text{A}$ flows through the loop.

Applying Ohm's Law ($R = E / I$) for a $50\ \mu\text{A}$ DC meter movement at $200\text{ V DC}$ (neglecting the tiny internal coil resistance of the meter movement, typically a few kilohms, which is negligible compared to megohms):

$$R = \frac{E}{I} = \frac{200\text{ V}}{50 \times 10^{-6}\text{ A}} = \frac{200}{0.000050} = 4{,}000{,}000\ \Omega = \mathbf{4\text{ megohms}}$$ {{< q "3-9B1" >}}

**Engineering Prefix Shortcut:** Notice that $\frac{\text{Volts}}{\text{Microamperes } (\mu\text{A})} = \text{Megohms (M}\Omega\text{)}$ directly! So $\frac{200\text{ V}}{50\ \mu\text{A}} = 4\text{ M}\Omega$ in your head without risking a decimal-point error. (Similarly, $\frac{\text{Volts}}{\text{Milliamperes (mA)}} = \text{Kilohms (k}\Omega\text{)}$.) Also notice that this $50\ \mu\text{A}$ movement corresponds to a classic **$20{,}000\ \Omega/\text{V}$** analog VOM sensitivity rating ($20{,}000\ \Omega/\text{V} \times 200\text{ V} = 4\text{ M}\Omega$).

### 2. Sizing a Series Dropping Resistor for a Relay Coil
Suppose a transmitter switching relay has a coil resistance of $500\ \Omega$ and requires an operating current of $125\text{ mA}$ ($0.125\text{ A}$), but your only available DC supply bus is $110\text{ V DC}$. Connecting the coil straight across $110\text{ V}$ would push $220\text{ mA}$ through it and burn up the windings! You need a series dropping resistor $R_S$ to absorb the excess voltage and limit the series loop current to exactly $125\text{ mA}$.

You can solve this cleanly by either of two equivalent methods:

* **Method A (Total Resistance Method):**
  1. Find the total loop resistance needed for $0.125\text{ A}$ at $110\text{ V}$:
     $$R_{\text{total}} = \frac{110\text{ V}}{0.125\text{ A}} = 880\ \Omega$$
  2. Subtract the relay coil's own $500\ \Omega$ resistance:
     $$R_{\text{series}} = 880\ \Omega - 500\ \Omega = \mathbf{380\text{ ohms}}$$ {{< q "3-9B6" >}}

* **Method B (Voltage Drop Method):**
  1. Find the coil's required operating voltage: $E_{\text{coil}} = 0.125\text{ A} \times 500\ \Omega = 62.5\text{ V}$.
  2. Find the excess voltage the series resistor must drop: $E_{\text{drop}} = 110\text{ V} - 62.5\text{ V} = 47.5\text{ V}$.
  3. Divide that voltage drop by the $0.125\text{ A}$ series current:
     $$R_{\text{series}} = \frac{47.5\text{ V}}{0.125\text{ A}} = \mathbf{380\text{ ohms}}$$

*(Bench Power Tip: That $380\ \Omega$ dropping resistor will dissipate $P = I^2 R = (0.125)^2 \times 380 \approx 5.94\text{ W}$ as continuous heat, so on a real installation you would specify at least a 10-watt or 15-watt wirewound power resistor for reliable thermal margin.)*

{{< diagram src="diagrams/e3-kt09/ohms-law-triangle.svg" caption="Ohm's Law triangle (E, I, R) with valid equations and a 110 V DC series dropping resistor loop limiting a 500 Ω relay coil to 125 mA (3-9B1–3-9B6)." >}}

---

## Common Exam Pitfalls & Metric Prefix Shortcuts

- **Microamps ($\mu\text{A}$) vs. Milliamps (mA):** In `3-9B1`, forgetting that $50\ \mu\text{A} = 50 \times 10^{-6}\text{ A}$ (not $10^{-3}$) will put you off by a factor of 1,000 ($4\text{ k}\Omega$ instead of **$4\text{ M}\Omega$**). Memorize the prefix pairings: $\text{V} / \mu\text{A} = \text{M}\Omega$ and $\text{V} / \text{mA} = \text{k}\Omega$.
- **Forgetting to Subtract the Relay Coil Resistance:** In `3-9B6`, computing $110 / 0.125 = 880\ \Omega$ is only Step 1—always subtract the coil's own $500\ \Omega$ to get **$380\ \Omega$**.
- **Read "INCORRECT" Carefully:** Question `3-9B2` asks which formula is *incorrect* (**$I = R / E$**).

{{< pool-quiz >}}
