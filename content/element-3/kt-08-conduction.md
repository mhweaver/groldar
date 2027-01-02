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

How efficiently electrical energy travels from a source to a load depends on three separate layers of physics: the **metal geometry and conductivity** of the wiring itself, the distinction between **heat-producing real power and stored reactive power** under AC, and the **impedance match** between source and load. Taken in order, these three ideas explain how marine DC supply cables are sized, why reactive currents do not warm ideal coils or capacitors, and why commercial RF systems standardize on matched 50-ohm loads.

## Conductor Resistance & Metal Conductivity

The DC electrical resistance of any uniform wire or busbar depends on three physical factors (at a constant temperature): the material's inherent resistivity ($\rho$), the wire's length ($L$), and its cross-sectional area ($A$):

$$R = \rho \frac{L}{A}$$

Think of electrical current flowing through a wire like water flowing through a pipe:
- Making the pipe **longer** ($L$) adds friction and increases resistance linearly.
- Making the pipe **narrower** (smaller cross-sectional area $A$) restricts flow and increases resistance inversely.

Because resistance varies inversely with cross-sectional area, cutting a conductor's cross-sectional area in half **doubles its resistance** {{< q "3-8A3" >}}, whereas doubling the area cuts resistance in half. *(Note: Keep cross-sectional area distinct from wire diameter—halving the **area** doubles resistance, whereas halving the **diameter** cuts area to one-fourth and quadruples resistance.)*

### Descending Conductivity of Common Engineering Metals
When choosing among common industrial metals for busbars, chassis grounds, antenna elements, or wiring, rank the standard five in order of **descending conductivity** (best conductor to poorest):

**Silver → Copper → Aluminum → Iron → Lead** {{< q "3-8A4" >}}

Relative to copper set at 100% (IACS — International Annealed Copper Standard):
- **Silver:** ~106% (best electrical conductor at room temperature)
- **Copper:** 100% (standard wiring, PCB traces, coax)
- **Aluminum:** ~61% (lightweight Yagi elements, shipboard masts, utility lines)
- **Iron:** ~17% (structural steel, transformer cores—poor conductor compared to Cu/Al)
- **Lead:** ~8% (battery posts, solder alloy component, shielding—highest resistance in this group)

{{< diagram src="diagrams/e3-kt08/wire-area-and-conductivity.svg" caption="Figure 1. Left: Halving cross-sectional area at fixed length doubles resistance (R = ρL/A). Right: Relative conductivity (% IACS) ranked silver, copper, aluminum, iron, and lead (3-8A3, 3-8A4)." >}}

## AC Power, RMS & Reactance

Wire resistance explains power loss once current is flowing—but with alternating current, not every volt-ampere moving down a conductor ends up as heat in a load. Separating **effective AC heating**, **reactive energy exchange**, and **true power** keeps power budgets accurate (building on [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}) and [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}})).

### Effective (RMS) Voltage
As introduced in [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}}), **RMS (root mean square)** identifies the AC voltage that produces the same resistive heating as an equal DC voltage {{< q "3-8A1" >}}. That equivalence lets standard AC meter readings feed straight into $P = E^2 / R$ on purely resistive loads.

### Where Reactive Power Goes
In a circuit containing inductors and capacitors—such as an RF tank circuit or a shipboard power bus with inductive motors and correction capacitors—**reactive power** alternates continuously between **magnetic and electric fields** and is not dissipated {{< q "3-8A2" >}}. During one quarter-cycle an inductor builds a magnetic field; as that field collapses during the next quarter-cycle, its energy charges a capacitor's electrostatic field (or returns to the source). Only resistance ($R$) dissipates real power as heat or radiates it as RF energy via radiation resistance.

### Computing True Power With Phase Shift
Whenever AC voltage and current are out of phase by angle $\theta$, multiplying $V_{\text{RMS}} \times I_{\text{RMS}}$ yields only *apparent power* (VA). To find **true power**—the actual power dissipated—multiply apparent power by the **power factor** {{< q "3-8A5" >}} (worked across multi-branch loads in [Power Relationships]({{< relref "/element-3/kt-13-power-relationships.md" >}})):

$$P_{\text{true}} = P_{\text{apparent}} \times \text{PF} = (V_{\text{RMS}} \times I_{\text{RMS}}) \times \cos\theta$$

**Worked Example:** An AC radio rack draws $5\text{ A}$ from a $120\text{ V}_{\text{RMS}}$ supply with a power factor of $0.8$.
- Apparent power $= 120\text{ V} \times 5\text{ A} = 600\text{ VA}$.
- True power dissipated $= 600\text{ VA} \times 0.8 = 480\text{ W}$.

## Maximum Power Transfer

Knowing how conductors carry current and how loads dissipate true power leads straight to a system-level design question: given a source with fixed internal impedance ($Z_S$, or $R_S$ at DC), what load impedance ($Z_L$) extracts the greatest power from it?

Check the extremes for a DC source $E$ driving load $R_L$:
- If $R_L = 0\ \Omega$ (short circuit): maximum current flows, but $V_L = 0$, so load power $P_L = 0\text{ W}$ (100% of power heats the source).
- If $R_L = \infty$ (open circuit): full source voltage appears at the terminals, but $I = 0$, so load power $P_L = 0\text{ W}$.
- Between those extremes, $P_L = \left(\frac{E}{R_S + R_L}\right)^2 R_L$ peaks sharply when the **load impedance equals the source's internal impedance** {{< q "3-8A6" >}} ($Z_L = Z_S$ for resistive circuits, or the complex conjugate $Z_L = Z_S^*$ when reactances are present, canceling $X_L$ and $X_C$).

**Worked Proof With Numbers:** Suppose a $10\text{ V}$ RF source has a fixed $50\ \Omega$ internal resistance:
- At $R_L = 10\ \Omega$: $I = 10 / 60 = 0.1667\text{ A} \implies P_L = (0.1667)^2 \times 10 = 0.278\text{ W}$.
- At **$R_L = 50\ \Omega$ (Matched)**: $I = 10 / 100 = 0.100\text{ A} \implies P_L = (0.100)^2 \times 50 = \mathbf{0.500\text{ W}}$ (maximum).
- At $R_L = 200\ \Omega$: $I = 10 / 250 = 0.040\text{ A} \implies P_L = (0.040)^2 \times 200 = 0.320\text{ W}$.

*(Engineering Nuance: At exact match $R_L = R_S$, efficiency is 50%—half the power reaches the load and half heats the source. In low-signal RF receivers and matched 50-ohm transmission systems, maximizing power transfer and eliminating standing-wave reflections comes first. AC utility power grids deliberately keep generator internal impedance vastly below the load impedance so efficiency approaches 95%+ rather than 50%.)*

{{< diagram src="diagrams/e3-kt08/max-power-transfer.svg" caption="Figure 2. Thévenin equivalent source (Z_S = 50 Ω) and normalized load power curve demonstrating maximum power transfer at the matched condition Z_L = Z_S (3-8A6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| RMS heating equivalence | AC voltage giving the **same resistor heating** as DC | {{< q "3-8A1" >}} |
| Reactive power behavior | Alternates between **magnetic and electric fields**; not dissipated | {{< q "3-8A2" >}} |
| Halving cross-sectional area | **Doubles resistance** ($R = \rho L / A$) | {{< q "3-8A3" >}} |
| Descending conductivity | **Silver, copper, aluminum, iron, lead** | {{< q "3-8A4" >}} |
| True power formula | Apparent power **multiplied by power factor** | {{< q "3-8A5" >}} |
| Maximum power transfer | Occurs when **load impedance equals source impedance** | {{< q "3-8A6" >}} |

{{< pool-quiz >}}
