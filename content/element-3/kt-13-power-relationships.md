---
title: "Power Relationships"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 13
weight: 13
status: "fact-checked"
summary: "AC power factor (cos θ = true power / apparent power) and power-triangle relationships at 30°, 45°, and 60° phase angles."
questions:
  - "3-13B1"
  - "3-13B2"
  - "3-13B3"
  - "3-13B4"
  - "3-13B5"
  - "3-13B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 13 — 3-13B1 through 3-13B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), AC Power & Power Factor"
---

When a shipboard diesel generator feeds radar drive motors, cooling blowers, and inductive power-supply transformers, voltage and current rarely remain in phase. Meanwhile, mechanical-to-electrical conversions and load-resistance scaling laws appear continually in power-system design and troubleshooting. Building on the AC power triangle introduced in [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}), this chapter covers numerical calculations for **power factor**, **true power**, **constant-voltage power scaling**, and **horsepower-to-watt conversion**.

## From Electrical Power Factor to Real Load Sizing

In any sinusoidal AC circuit where voltage and current are separated by a phase angle $\theta$ (whether inductive lagging or capacitive leading), the **power factor (PF)** equals the cosine of that phase angle:

$$\text{Power Factor (PF)} = \cos(\theta) = \frac{P_{\text{true}}}{P_{\text{apparent}}}$$

Power factor ranges from $0$ (purely reactive circuit, $\theta = 90^\circ$, zero true power dissipated) to $1.0$ (purely resistive or resonant circuit, $\theta = 0^\circ$, 100% of apparent power does real work).

Three standard cosine values appear regularly in R-L circuit analysis:

| Phase Angle ($\theta$) | Power Factor ($\cos\theta$) | Practical Meaning |
| :---: | :---: | :--- |
| $0^\circ$ | $1.000$ | Purely resistive (all apparent power is true power) |
| **$30^\circ$** | **$\mathbf{0.866}$** ($\frac{\sqrt{3}}{2}$) | 86.6% of apparent power becomes true power {{< q "3-13B6" >}} |
| **$45^\circ$** | **$\mathbf{0.707}$** ($\frac{\sqrt{2}}{2}$) | 70.7% of apparent power becomes true power ($R = X_L$) {{< q "3-13B5" >}} |
| **$60^\circ$** | **$\mathbf{0.500}$** ($\frac{1}{2}$) | Half (50%) of apparent power becomes true power {{< q "3-13B1" >}} |
| $90^\circ$ | $0.000$ | Purely reactive (zero true power dissipated) |

Notice the monotonic trend: as the phase angle $\theta$ grows larger (more reactance relative to resistance), the power factor **decreases** ($0.866 \rightarrow 0.707 \rightarrow 0.500$).

Once power factor is known, true power in an out-of-phase AC circuit equals **apparent power times the power factor** {{< q "3-13B4" >}}:

$$P_{\text{true}} = P_{\text{apparent}} \times \text{PF} = V_{\text{RMS}} \cdot I_{\text{RMS}} \cdot \cos\theta$$

*(Check: If a $120\text{ V}$, $10\text{ A}$ R-L motor load has a $60^\circ$ phase angle, its apparent power is $1{,}200\text{ VA}$, its power factor is $\cos 60^\circ = 0.5$, and its true power dissipation is $1{,}200 \times 0.5 = 600\text{ W}$.)*

{{< diagram src="diagrams/e3-kt13/power-factor-angles.svg" caption="Unit apparent-power quarter-circle comparing power factor (cos θ) horizontal projections at 30° (0.866), 45° (0.707), and 60° (0.500) (3-13B1, 3-13B4–3-13B6)." >}}

### Sizing Real Loads: Resistance Scaling & Mechanical Horsepower

Once you can read true watts off a power triangle, two everyday scaling rules let you size feeders, heaters, and motor circuits from the same steady supply bus.

- **Halving Resistance at Constant Voltage ($P = E^2 / R$):** On a fixed-voltage rail, power varies inversely with resistance. Halving the resistance doubles current ($I = E / (R/2)$), which **doubles power dissipation** {{< q "3-13B2" >}}:
  $$P_{\text{new}} = \frac{E^2}{R/2} = 2 \left(\frac{E^2}{R}\right) = 2 P_{\text{orig}}$$
  *(Numerical check: $10\text{ V}$ across $10\ \Omega$ dissipates $10\text{ W}$; halving to $5\ \Omega$ at the same $10\text{ V}$ gives $20\text{ W}$. By contrast, only at constant current $P = I^2 R$ would halving resistance halve power.)*

- **Converting Mechanical Horsepower to Watts:** Feeders and breakers for radar antenna drive motors, cooling blowers, and bilge pumps link mechanical output directly to electrical watts. James Watt defined one **horsepower** as lifting $550\text{ pounds}$ vertically at $1\text{ foot per second}$ ($550\text{ ft}\cdot\text{lb/s}$). In SI electrical units, one horsepower equals **746 watts** {{< q "3-13B3" >}}:
  $$1\text{ HP} = 746\text{ W}$$
  This same constant ($746\text{ W/HP}$) underpins motor current calculations in [Motors & Generators]({{< relref "/element-3/kt-62-motors-generators.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Power factor at $60^\circ$ | $\cos 60^\circ = \mathbf{0.500}$ | {{< q "3-13B1" >}} |
| Constant voltage, halved $R$ | $P = E^2 / R$ → power **doubles** | {{< q "3-13B2" >}} |
| One horsepower in watts | **746 W** (550 lb at 1 ft/s) | {{< q "3-13B3" >}} |
| True power from phase shift | Apparent power **$\times$ power factor** | {{< q "3-13B4" >}} |
| Power factor at $45^\circ$ | $\cos 45^\circ = \mathbf{0.707}$ | {{< q "3-13B5" >}} |
| Power factor at $30^\circ$ | $\cos 30^\circ = \mathbf{0.866}$ | {{< q "3-13B6" >}} |

{{< pool-quiz >}}
