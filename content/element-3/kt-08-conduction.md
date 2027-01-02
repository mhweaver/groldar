---
title: "Conduction"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 8
weight: 8
status: "fact-checked"
summary: "Conductor area vs. resistance (R = ρL/A), descending metal conductivity ranking, RMS heating equivalence, reactive power exchange, true power, and maximum power transfer."
questions:
  - "3-8A1"
  - "3-8A2"
  - "3-8A3"
  - "3-8A4"
  - "3-8A5"
  - "3-8A6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement A, Key Topic 8 — 3-8A1 through 3-8A6)"
  - "U.S. Navy NEETS Module 1: Matter, Energy, and Direct Current (NAVEDTRA 14173), Conductors & Maximum Power Transfer"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), True, Apparent & Reactive Power"
---

Conductor resistance, material conductivity, RMS heating equivalence, reactive power exchange, and impedance matching link physical material properties directly to circuit power flow. These principles govern how marine DC power wiring is sized, why reactive components exchange energy without dissipating heat, and why commercial RF systems standardize around matched 50-ohm loads.

## Conductor Geometry and Conductivity Rankings

The DC electrical resistance of any uniform wire or busbar depends on three physical factors (at a constant temperature): the material's inherent resistivity ($\rho$), the wire's length ($L$), and its cross-sectional area ($A$):

$$R = \rho \frac{L}{A}$$

Think of electrical current flowing through a wire like water flowing through a pipe:
- Making the pipe **longer** ($L$) adds friction and increases resistance linearly.
- Making the pipe **narrower** (smaller cross-sectional area $A$) restricts flow and increases resistance inversely.

Specifically, because resistance is inversely proportional to cross-sectional area, **cutting a conductor's cross-sectional area in half doubles its resistance** {{< q "3-8A3" >}}. Conversely, doubling the cross-sectional area cuts the resistance in half. (Keep the distinction between *diameter* and *cross-sectional area* clear: halving the *area* doubles resistance, whereas halving the *diameter* cuts area to one-fourth and quadruples resistance. Question {{< q "3-8A3" >}} explicitly specifies halving the **cross-sectional area**.)

### Descending Conductivity of Common Engineering Metals
When choosing between common industrial metals for busbars, chassis grounds, antenna elements, or wiring, remember the exact order of **descending conductivity** (from best conductor to poorest conductor among the standard five):

**Silver → Copper → Aluminum → Iron → Lead** {{< q "3-8A4" >}}

Relative to copper set at 100% (IACS — International Annealed Copper Standard):
- **Silver:** ~106% (best electrical conductor at room temperature)
- **Copper:** 100% (standard wiring, PCB traces, coax)
- **Aluminum:** ~61% (lightweight Yagi elements, shipboard masts, utility lines)
- **Iron:** ~17% (structural steel, transformer cores—poor conductor compared to Cu/Al)
- **Lead:** ~8% (battery posts, solder alloy component, shielding—highest resistance in this group)

{{< diagram src="diagrams/e3-kt08/wire-area-and-conductivity.svg" caption="Figure 1. Left: Halving cross-sectional area at fixed length doubles resistance (R = ρL/A). Right: Relative conductivity (% IACS) ranked silver, copper, aluminum, iron, and lead (3-8A3, 3-8A4)." >}}

## RMS Heating Equivalence, Reactive Power Exchange, and True Power

Three essential AC power concepts introduced in [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}) and [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}}) connect directly to conduction and heating:

### 1. RMS Heating Equivalence
Why do electrical engineers standardize on RMS rather than peak or average voltage when specifying power lines and RF output? Because **root mean square (RMS) is the term used to identify an AC voltage that would cause the same heating in a resistor as a corresponding value of DC voltage** {{< q "3-8A1" >}}. A 100-ohm heating element connected across $120\text{ V}_{\text{RMS}}$ AC produces the exact same $144\text{ watts}$ of heat ($P = E^2 / R$) as it would across a $120\text{ V}$ DC battery bank.

### 2. What Actually Happens to Reactive Power?
In a circuit containing both inductors and capacitors (such as an RF tank circuit or a power system with inductive motors and power-factor correction capacitors), what becomes of the **reactive power**? **It alternates between magnetic and electric fields and is not dissipated** {{< q "3-8A2" >}}.

During one quarter of the AC cycle, an inductor builds up a magnetic field; as that field collapses during the next quarter-cycle, the returning energy charges a capacitor's electrostatic field (or returns to the source). Ideal inductors and capacitors store and exchange this energy back and forth endlessly without converting it into heat—only the resistive portion ($R$) of a circuit actually dissipates real power as heat (or radiates it as RF waves via radiation resistance).

### 3. Computing True Power With Phase Shift
Whenever AC voltage and current are out of phase by angle $\theta$, multiplying $V_{\text{RMS}} \times I_{\text{RMS}}$ yields only *apparent power* (VA). To **compute true power (the actual power dissipated in the circuit) when AC voltage and current are out of phase, you multiply apparent power times the power factor** {{< q "3-8A5" >}} (worked across multi-branch loads in [Power Relationships]({{< relref "/element-3/kt-13-power-relationships.md" >}})):

$$P_{\text{true}} = P_{\text{apparent}} \times \text{PF} = (V_{\text{RMS}} \times I_{\text{RMS}}) \times \cos\theta$$

**Worked Example:** An AC radio rack draws $5\text{ A}$ from a $120\text{ V}_{\text{RMS}}$ supply with a power factor of $0.8$.
- Apparent power $= 120\text{ V} \times 5\text{ A} = 600\text{ VA}$.
- True power dissipated $= 600\text{ VA} \times 0.8 = 480\text{ W}$.

## Maximum Power Transfer Theorem

Every real electrical power source—whether a battery, a laboratory signal generator, a microphone cartridge, or a 100-watt HF transmitter output stage—possesses some finite **internal impedance** ($Z_S$, or internal resistance $R_S$ at DC). When you connect a load ($Z_L$) across that source, how much power actually reaches the load?

Let's check the extremes for a DC source $E$ with fixed internal resistance $R_S$:
- If $R_L = 0\ \Omega$ (short circuit): maximum current flows, but $V_L = 0$, so load power $P_L = 0\text{ W}$ (100% of power burns up inside the source).
- If $R_L = \infty$ (open circuit): full source voltage appears at the terminals, but $I = 0$, so load power $P_L = 0\text{ W}$.
- Somewhere in between, load power reaches a distinct peak. Using calculus on $P_L = \left(\frac{E}{R_S + R_L}\right)^2 R_L$ proves that **for a source with fixed internal resistance, maximum power transfers to the load when the load impedance equals the source's internal impedance** {{< q "3-8A6" >}} ($Z_L = Z_S$ for resistive circuits, or the complex conjugate $Z_L = Z_S^*$ when reactances are present, canceling out $X_L$ and $X_C$).

**Worked Proof With Numbers:** Suppose a $10\text{ V}$ RF source has a fixed $50\ \Omega$ internal resistance:
- At $R_L = 10\ \Omega$: $I = 10 / 60 = 0.167\text{ A} \implies P_L = (0.167)^2 \times 10 = 0.278\text{ W}$.
- At **$R_L = 50\ \Omega$ (Matched)**: $I = 10 / 100 = 0.100\text{ A} \implies P_L = (0.100)^2 \times 50 = \mathbf{0.500\text{ W}}$ (maximum).
- At $R_L = 200\ \Omega$: $I = 10 / 250 = 0.040\text{ A} \implies P_L = (0.040)^2 \times 200 = 0.320\text{ W}$.

*(Important Engineering Nuance: At exact impedance match $R_L = R_S$, efficiency is 50%—half the total power goes to the load and half heats the source's internal resistance. In low-signal RF receivers and matched 50-ohm transmission systems, maximizing power transfer and eliminating standing-wave reflections is paramount. By contrast, AC utility power grids deliberately keep generator internal impedance vastly lower than the load impedance so efficiency approaches 95%+ rather than 50%.)*

{{< diagram src="diagrams/e3-kt08/max-power-transfer.svg" caption="Figure 2. Thévenin equivalent source (Z_S = 50 Ω) and normalized load power curve demonstrating maximum power transfer at the matched condition Z_L = Z_S (3-8A6)." >}}

## Quick Exam Checkpoints

- **Area vs. Diameter:** Halving the **cross-sectional area** *doubles* resistance {{< q "3-8A3" >}}; do not confuse this with halving the *diameter* (which quadruples resistance).
- **Reactive Power Fate:** Reactive power is **not dissipated** as heat, kinetic energy, or lost fields—it **alternates between magnetic and electric fields** {{< q "3-8A2" >}}.
- **True Power Formula:** True power equals Apparent Power **multiplied by** Power Factor {{< q "3-8A5" >}}, never divided by or subtracted from power factor.
- **Conductivity Order:** From best conductor to poorest among the standard five metals, the descending sequence is **Silver, Copper, Aluminum, Iron, Lead** {{< q "3-8A4" >}}.

{{< pool-quiz >}}
