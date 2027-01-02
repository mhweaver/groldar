---
title: "Calculations"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 18
weight: 18
status: "fact-checked"
summary: "Bench design calculations for Zener midpoint biasing, transformer impedance-matching turns ratios, percent voltage regulation, and conductance."
questions:
  - "3-18B1"
  - "3-18B2"
  - "3-18B3"
  - "3-18B4"
  - "3-18B5"
  - "3-18B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 18 — 3-18B1 through 3-18B6)"
  - "U.S. Navy NEETS Module 2 & 7: Transformers, Zener Voltage Regulators & Power-Supply Regulation"
---

The closing topic of Subelement B brings together five practical technician calculations: **series AC impedance magnitude**, **Zener diode regulator bias resistor sizing**, **power-supply percentage voltage regulation**, **transformer impedance-matching turns ratios**, and electrical **conductance**. Each formula applies core circuit laws directly to power supplies, audio stages, and RF matching networks.

## 1. Series AC Impedance Magnitude ($|Z|$)

As developed in [Impedance Networks-2]({{< relref "/element-3/kt-17-impedance-networks-2.md" >}}), when a series AC circuit contains resistance $R$, inductive reactance $X_L$, and capacitive reactance $X_C$, the total opposition to AC current (impedance magnitude $|Z|$) is the hypotenuse of the impedance right triangle:

$$|Z| = \sqrt{R^2 + (X_L - X_C)^2}$$

**Worked Problem:** Find the impedance magnitude of a series AC circuit with $R = 6\ \Omega$, $X_L = 17\ \Omega$, and $X_C = 0\ \Omega$:
$$|Z| = \sqrt{6^2 + (17 - 0)^2} = \sqrt{36 + 289} = \sqrt{325} = 18.03\ \Omega \approx \mathbf{18\text{ ohms}}$$ {{< q "3-18B1" >}}
*(Notice that $17 - 6 = 11\ \Omega$ and $17 + 6 = 23\ \Omega$ are incorrect because resistance and reactance combine in quadrature rather than by ordinary subtraction or addition.)*

## 2. Zener Diode Regulator Bias Resistor Sizing

In a simple shunt Zener voltage regulator, a series current-limiting resistor $R_S$ connects the unregulated DC supply ($V_{\text{in}}$) to the Zener diode ($V_Z$). To keep the Zener regulating cleanly without either dropping out of breakdown (below $I_{\min}$) or overheating (above $I_{\max}$), designers bias it near the **midpoint** of its operating current range:

$$I_{\text{mid}} = \frac{I_{\min} + I_{\max}}{2}, \qquad R_S = \frac{V_{\text{in}} - V_Z}{I_{\text{mid}}}$$

**Worked Problem:** A $1\text{-watt}$, $10\text{-volt}$ Zener diode has $I_{\min} = 5\text{ mA}$, $I_{\max} = 95\text{ mA}$, and dynamic impedance $Z = 8\ \Omega$. It is wired into a $20\text{-V}$ power supply. What series current-limiting resistor sets its bias to the midpoint of its operating range?
1. **Find the midpoint Zener current:**
   $$I_{\text{mid}} = \frac{5\text{ mA} + 95\text{ mA}}{2} = \frac{100\text{ mA}}{2} = 50\text{ mA} = 0.05\text{ A}$$
2. **Find the voltage dropped across the series resistor:**
   $$V_R = V_{\text{in}} - V_Z = 20\text{ V} - 10\text{ V} = 10\text{ V}$$
3. **Apply [Ohm's Law]({{< relref "/element-3/kt-09-ohms-law-1.md" >}}):**
   $$R_S = \frac{V_R}{I_{\text{mid}}} = \frac{10\text{ V}}{0.05\text{ A}} = \mathbf{200\text{ ohms}}$$ {{< q "3-18B2" >}}

*(Note: The $1\text{ W}$ rating and $Z = 8\ \Omega$ dynamic impedance are datasheet details; only $V_{\text{in}}$, $V_Z$, $I_{\min}$, and $I_{\max}$ are needed to find the midpoint bias resistor, extending the Zener voltage-drop analysis in [Ohm's Law-2]({{< relref "/element-3/kt-10-ohms-law-2.md" >}}).)*

## 3. Power-Supply Percentage Voltage Regulation

Every real power supply's output voltage droops slightly as more current is drawn from it, due to internal transformer, rectifier, and regulator impedance. **Percentage voltage regulation** quantifies how tightly a supply holds its voltage from **no-load ($V_{\text{NL}}$)** down to **full-load ($V_{\text{FL}}$)**:

$$\%\text{ Regulation} = \frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$$

**Critical detail:** Always place **full-load voltage ($V_{\text{FL}}$)** in the denominator—never no-load voltage. Lower percentage regulation indicates stiffer regulation ($0\%$ represents an ideal constant-voltage supply).

### Solving Forward (Find % Regulation)
A power supply measures $V_{\text{NL}} = 12\text{ V}$ at no load and $V_{\text{FL}} = 10\text{ V}$ at full load:
$$\%\text{ Regulation} = \frac{12\text{ V} - 10\text{ V}}{10\text{ V}} \times 100\% = \frac{2}{10} \times 100\% = \mathbf{20\%}$$ {{< q "3-18B3" >}}
*(Dividing by $V_{\text{NL}} = 12\text{ V}$ instead of $V_{\text{FL}} = 10\text{ V}$ yields the incorrect value $17\%$.)*

### Solving Backward (Find No-Load Voltage From Full-Load Voltage & % Regulation)
A power supply has a full-load voltage of $200\text{ V}$ and a regulation of $25\%$. What is its no-load voltage?
Rearranging the formula:
$$V_{\text{NL}} = V_{\text{FL}} \times \left(1 + \frac{\%\text{Reg}}{100}\right) = 200\text{ V} \times (1 + 0.25) = 200\text{ V} \times 1.25 = \mathbf{250\text{ volts}}$$ {{< q "3-18B5" >}}
*(Sanity check: Because real supplies droop under load, no-load voltage is always higher than full-load voltage, ruling out $150\text{ V}$ and $160\text{ V}$. Verifying back: $(250 - 200) / 200 = 50 / 200 = 25\%$.)*

## 4. Transformer Impedance-Matching Turns Ratio

While a transformer's **voltage** ratio equals its turns ratio directly ($\frac{V_p}{V_s} = \frac{N_p}{N_s}$), its **impedance** transformation ratio equals the **square** of the turns ratio—because stepping voltage up by $N$ simultaneously steps current down by $N$, multiplying $V/I$ by $N^2$:

$$\frac{Z_p}{Z_s} = \left(\frac{N_p}{N_s}\right)^2 \implies \frac{N_p}{N_s} = \sqrt{\frac{Z_p}{Z_s}}$$

**Worked Problem:** What turns ratio does a transformer need in order to match a $500\text{-ohm}$ source impedance to a $10\text{-ohm}$ load (such as matching an audio output stage to a speaker or an RF line to a low-impedance feedpoint)?
$$\frac{N_p}{N_s} = \sqrt{\frac{500\ \Omega}{10\ \Omega}} = \sqrt{50} = 7.071 \approx \mathbf{7.1\text{ to }1}$$ {{< q "3-18B4" >}}
*(Forgetting the square root gives $50\text{ to }1$ instead of $7.1\text{ to }1$; always take the square root of the impedance ratio when solving for the turns ratio.)*

## 5. Electrical Conductance ($G$) in Siemens (Mhos)

While **resistance ($R$)** measures how strongly a circuit *opposes* current flow (in Ohms), **conductance ($G$)** is its exact reciprocal—measuring how *easily* a circuit conducts current. The modern SI unit of conductance is the **Siemens (S)**, historically called the **mho** ("ohm" spelled backward, symbolized $\mho$):

$$G = \frac{1}{R} = \frac{I}{E}$$

**Worked Problem:** What is the conductance ($G$) of a circuit if $6\text{ amperes}$ of current flows when $12\text{ volts DC}$ is applied?
$$G = \frac{I}{E} = \frac{6\text{ A}}{12\text{ V}} = \mathbf{0.50\text{ Siemens (mhos)}}$$ {{< q "3-18B6" >}}
*(Equivalently, find resistance first: $R = 12\text{ V} / 6\text{ A} = 2\ \Omega$, then invert: $G = 1 / 2\ \Omega = 0.50\text{ S}$.)*

{{< diagram src="diagrams/e3-kt18/zener-transformer-regulation.svg" caption="Bench calculation toolkit: Zener midpoint biasing (R_S = 200 Ω), impedance-matching transformer turns ratio (7.1:1), voltage regulation (20%), and conductance G = I/E (3-18B2–3-18B6)." >}}

## Quick Exam Checkpoints

- **Regulation Denominator:** Always divide by **full-load voltage ($V_{\text{FL}}$)**, never no-load voltage, and keep in mind that $V_{\text{NL}} > V_{\text{FL}}$ {{< q "3-18B3" >}} {{< q "3-18B5" >}}.
- **Square Root on Transformer Impedance Ratio:** The turns ratio is $\sqrt{Z_p / Z_s} = \sqrt{50} \approx \mathbf{7.1:1}$, not $50:1$ {{< q "3-18B4" >}}.
- **Conductance Is $I/E$, Not $E/I$:** Resistance is $R = E / I = 12/6 = 2\ \Omega$, so conductance is its reciprocal, $G = I / E = 6/12 = \mathbf{0.50\text{ S}}$ {{< q "3-18B6" >}}.

{{< pool-quiz >}}
