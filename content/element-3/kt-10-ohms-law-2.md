---
title: "Ohm’s Law-2"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 10
weight: 10
status: "fact-checked"
summary: "Power-resistance limits (E_max = √(PR)), RF peak-to-peak oscilloscope voltages, parallel weakest-link voltage ceilings, and KVL series/Zener drops."
questions:
  - "3-10B1"
  - "3-10B2"
  - "3-10B3"
  - "3-10B4"
  - "3-10B5"
  - "3-10B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 10 — 3-10B1 through 3-10B6)"
  - "U.S. Navy NEETS Module 1: Matter, Energy, and Direct Current (NAVEDTRA 14173), Power, Parallel Circuits & Voltage Dividers"
---

Combining the basic Ohm's Law relationships from [Ohm's Law-1]({{< relref "/element-3/kt-09-ohms-law-1.md" >}}) ($E = IR$) with Joule's Power Law ($P = EI$) provides the full power-rating toolkit needed to keep components within safe thermal limits. This chapter covers calculating the maximum safe voltage and current ratings of power resistors (individually and in parallel), translating a 100-watt RF transmitter's output into peak-to-peak oscilloscope voltage across a 50-ohm dummy load, and solving two official FCC schematic figures (**Figure 3B1** and **Figure 3B2**) involving series voltage division and Zener diode clamping.

## Combining Ohm's Law and Power Ratings ($P$, $E$, $I$, $R$)

Substituting $I = E/R$ and $E = IR$ into $P = E \times I$ produces two essential square-root formulas for determining component safe operating limits:

* **Maximum Safe Voltage across a Resistor (DC or RMS):**
  $$P = \frac{E^2}{R} \implies E_{\max} = \sqrt{P \times R}$$

* **Maximum Safe Current through a Resistor (DC or RMS):**
  $$P = I^2 R \implies I_{\max} = \sqrt{\frac{P}{R}}$$

### Worked Bench Examples

1. **Maximum Voltage Rating of a Single Power Resistor:**
   What is the maximum DC or RMS voltage that may be connected across a $20\text{-watt}$, $2{,}000\text{-ohm}$ resistor without exceeding its wattage rating?
   $$E_{\max} = \sqrt{P \times R} = \sqrt{20\text{ W} \times 2{,}000\ \Omega} = \sqrt{40{,}000} = \mathbf{200\text{ volts}}$$ {{< q "3-10B2" >}}

2. **Maximum Current Rating of a Single Power Resistor:**
   What is the maximum rated current-carrying capacity of a resistor marked "$2{,}000\text{ ohms}, 200\text{ watts}$" (such as a heavy bleeder or transmitter dummy-load element)?
   $$I_{\max} = \sqrt{\frac{P}{R}} = \sqrt{\frac{200\text{ W}}{2{,}000\ \Omega}} = \sqrt{0.10} \approx \mathbf{0.316\text{ amps}}$$ {{< q "3-10B6" >}}

3. **Parallel Resistors — The "Weakest Link" Rule:**
   Suppose a $500\ \Omega$, $2\text{-watt}$ resistor and a $1{,}500\ \Omega$, $1\text{-watt}$ resistor are connected in **parallel**. What is the maximum voltage that can be applied across the parallel combination without exceeding *either* resistor's wattage rating?
   Because components in parallel share the *exact same voltage*, you must compute each resistor's individual voltage ceiling and choose the **lower** of the two:
   - For the $500\ \Omega$, $2\text{ W}$ resistor:
     $$E_{\max,1} = \sqrt{2\text{ W} \times 500\ \Omega} = \sqrt{1{,}000} \approx \mathbf{31.6\text{ volts}}$$
   - For the $1{,}500\ \Omega$, $1\text{ W}$ resistor:
     $$E_{\max,2} = \sqrt{1\text{ W} \times 1{,}500\ \Omega} = \sqrt{1{,}500} \approx 38.7\text{ volts}$$
   If you applied $38.7\text{ V}$, the $1{,}500\ \Omega$ resistor would sit right at $1\text{ W}$, while the $500\ \Omega$ resistor would dissipate $38.7^2 / 500 = 3.0\text{ W}$ (150% of its rating, leading to overheating). The parallel network is therefore limited to **31.6 volts** {{< q "3-10B3" >}}.

## Peak-to-Peak RF Voltage on a 50-Ohm Transmitter Output

When testing a $100\text{-watt}$ marine or aviation RF transmitter into a $50\text{-ohm}$ resistive dummy load with an oscilloscope, remember that transmitter power ratings (like $100\text{ W}$ average/CW or PEP) are computed from **RMS** voltage, whereas an oscilloscope displays **peak-to-peak** voltage ($V_{pp}$), a conversion developed further in [Waveforms]({{< relref "/element-3/kt-12-waveforms.md" >}}).

Follow the three-step chain carefully:
1. **Find RMS RF voltage:**
   $$V_{\text{RMS}} = \sqrt{P \times R} = \sqrt{100\text{ W} \times 50\ \Omega} = \sqrt{5{,}000} \approx 70.71\text{ V}_{\text{RMS}}$$
2. **Convert RMS to Peak voltage:**
   $$V_{\text{peak}} = V_{\text{RMS}} \times \sqrt{2} = 70.71 \times 1.4142 = 100.0\text{ V}_{\text{peak}}$$
3. **Convert Peak to Peak-to-Peak voltage:**
   $$V_{pp} = 2 \times V_{\text{peak}} = 2 \times 100.0\text{ V} = \mathbf{200\text{ volts}}$$ {{< q "3-10B1" >}}

**Direct Formula for Scopes:** Combining all three steps yields:
$$V_{pp} = 2\sqrt{2 \cdot P \cdot R} = \sqrt{8 \cdot P \cdot R}$$
Checking: $\sqrt{8 \times 100 \times 50} = \sqrt{40{,}000} = 200\text{ V}_{pp}$.

{{< diagram src="diagrams/e3-kt10/power-wheel-limits.svg" caption="Three-step RF power-to-oscilloscope Vpp conversion (100 W into 50 Ω = 200 Vpp) and parallel resistor weakest-link voltage ceiling (3-10B1–3-10B3, 3-10B6)." >}}

## Voltage Division and Zener Clamping: Figures 3B1 and 3B2

Reading schematics reliably often comes down to applying **Kirchhoff's Voltage Law (KVL)**—the sum of all voltage drops around any closed DC loop must equal the applied source voltage.

### 1. Figure 3B1 — Resistive Series Voltage Divider
In **Figure 3B1**, a **$10\text{ V DC}$** supply feeds a series resistive string of **$R_1 = 300\ \Omega$**, **$R_2 = 200\ \Omega$**, and **$R_3 = 100\ \Omega$** (total resistance **$R_T = 600\ \Omega$**, so $R_1$ accounts for exactly half of the total circuit resistance). Diode **$D_1$** is connected from the $R_1$–$R_2$ junction to the negative rail with its cathode on top, making it reverse-biased (non-conducting) under positive supply voltage, so it acts as an open circuit and carries no current.

By the voltage divider rule:
$$V_{R1} = E_{\text{source}} \times \frac{R_1}{R_T} = 10\text{ V} \times \frac{300\ \Omega}{600\ \Omega} = 10\text{ V} \times 0.5 = \mathbf{5\text{ volts}}$$ {{< q "3-10B4" >}}

Equivalently, using Ohm's Law step-by-step: $I = \frac{10\text{ V}}{600\ \Omega} = 16.67\text{ mA}$, and $V_{R1} = 0.01667\text{ A} \times 300\ \Omega = 5\text{ V}$.

{{< diagram src="figures/element3/fig-3b1.png" caption="Official FCC Figure 3B1: DC series voltage divider. With R1 = 300 Ω representing half of the total 600 Ω series resistance across 10 V DC, the voltage across R1 is 5 V (3-10B4)." >}}

### 2. Figure 3B2 — Series Resistor With a 3 V Zener Diode Clamp
**Figure 3B2** illustrates a Zener-regulated series circuit (see also [Voltage Regulators / Zener Diodes]({{< relref "/element-3/kt-22-voltage-regulators-zener-diodes.md" >}})). The circuit is powered by a **$12\text{ V DC}$** supply feeding resistor **$R_1$** ($10\text{ k}\Omega$) into a reverse-biased **$3\text{ V}$ Zener diode** in parallel with a series load branch ($R_2 = 10\text{ k}\Omega$ and $R_3 = 5\text{ k}\Omega$, total $15\text{ k}\Omega$). Without the Zener diode, the unloaded divider voltage at that node would be $12\text{ V} \times \frac{15\text{ k}\Omega}{25\text{ k}\Omega} = 7.2\text{ V}$, which exceeds the $3\text{ V}$ breakdown rating, ensuring the Zener conducts in reverse breakdown.

Because the node sits well above $3\text{ V}$, the active Zener holds the voltage across itself (and every parallel load) steady at **$3\text{ volts}$** rather than letting the circuit act as an unconstrained resistive divider. By Kirchhoff's Voltage Law, whatever voltage the Zener does not take *must* be dropped across the series current-limiting resistor $R_1$:

$$V_{R1} = E_{\text{supply}} - V_{\text{Zener}} = 12\text{ V} - 3\text{ V} = \mathbf{9\text{ volts}}$$ {{< q "3-10B5" >}}

Recognizing the bent-wing cathode symbol of the Zener diode reduces this calculation to a single subtraction.

{{< diagram src="figures/element3/fig-3b2.png" caption="Official FCC Figure 3B2: Series dropping resistor R1 with a reverse-biased 3 V Zener diode clamp across a 12 V DC supply. By KVL, R1 drops 12 V − 3 V = 9 V (3-10B5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| RF scope $V_{pp}$ (100 W into 50 Ω) | $V_{pp} = \sqrt{8PR} = \mathbf{200\text{ V}_{pp}}$ | {{< q "3-10B1" >}} |
| Resistor max voltage rating | $E_{\max} = \sqrt{PR}$ ($\sqrt{20 \times 2{,}000} = \mathbf{200\text{ V}}$) | {{< q "3-10B2" >}} |
| Parallel resistor voltage ceiling | Lowest individual $E_{\max} = \sqrt{PR}$ (**31.6 V** weakest link) | {{< q "3-10B3" >}} |
| Figure 3B1 divider drop | $R_1$ is half of $600\ \Omega$ across $10\text{ V}$ → **5 V** ($D_1$ reverse-biased) | {{< q "3-10B4" >}} |
| Figure 3B2 Zener clamp drop | KVL: $12\text{ V} - 3\text{ V Zener} = \mathbf{9\text{ V}}$ across $R_1$ | {{< q "3-10B5" >}} |
| Resistor max current rating | $I_{\max} = \sqrt{P/R}$ ($\sqrt{200 / 2{,}000} \approx \mathbf{0.316\text{ A}}$) | {{< q "3-10B6" >}} |

{{< pool-quiz >}}
