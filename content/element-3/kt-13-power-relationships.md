---
title: "Power Relationships"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 13
weight: 13
status: "draft"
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

## Overview & Commercial Radio Context

When a shipboard diesel generator feeds radar drive motors, cooling blowers, and inductive power-supply transformers, voltage and current rarely stay perfectly in phase. Meanwhile, mechanical-to-electrical conversions (translating motor horsepower into electrical watts) and scaling laws (understanding how changing a load resistance alters heat dissipation under a fixed voltage bus) show up constantly in power-system design and troubleshooting. This Key Topic turns the AC Power Triangle from Key Topic 1 into rapid numerical calculations for **power factor**, **true power**, **constant-voltage power scaling**, and **horsepower-to-watt conversion**.

---

## Power Factor ($\text{PF} = \cos\theta$) and True Power

In any sinusoidal AC circuit where voltage and current are separated by a phase angle $\theta$ (whether inductive lagging or capacitive leading), the **power factor (PF)** is defined as the cosine of that phase angle:

$$\text{Power Factor (PF)} = \cos(\theta) = \frac{P_{\text{true}}}{P_{\text{apparent}}}$$

Power factor ranges from $0$ (purely reactive circuit, $\theta = 90^\circ$, zero true power dissipated) to $1.0$ (purely resistive or resonant circuit, $\theta = 0^\circ$, 100% of apparent power does real work).

Memorize the three standard cosine values that appear directly in R-L circuit questions:

| Phase Angle ($\theta$) | Power Factor ($\cos\theta$) | Practical Meaning |
| :---: | :---: | :--- |
| $0^\circ$ | $1.000$ | Purely resistive (all apparent power is true power) |
| **$30^\circ$** | **$\mathbf{0.866}$** ($\frac{\sqrt{3}}{2}$) | 86.6% of apparent power becomes true power {{< q "3-13B6" >}} |
| **$45^\circ$** | **$\mathbf{0.707}$** ($\frac{\sqrt{2}}{2}$) | 70.7% of apparent power becomes true power ($R = X_L$) {{< q "3-13B5" >}} |
| **$60^\circ$** | **$\mathbf{0.500}$** ($\frac{1}{2}$) | Half (50%) of apparent power becomes true power {{< q "3-13B1" >}} |
| $90^\circ$ | $0.000$ | Purely reactive (zero true power dissipated) |

Notice the monotonic trend: as the phase angle $\theta$ grows larger (more reactance relative to resistance), the power factor **decreases** ($0.866 \rightarrow 0.707 \rightarrow 0.500$).

And once you know the power factor, **in a circuit where the AC voltage and current are out of phase, true power is determined by multiplying the apparent power times the power factor** {{< q "3-13B4" >}}:

$$P_{\text{true}} = P_{\text{apparent}} \times \text{PF} = V_{\text{RMS}} \cdot I_{\text{RMS}} \cdot \cos\theta$$

*(Check: If a $120\text{ V}$, $10\text{ A}$ R-L motor load has a $60^\circ$ phase angle, its apparent power is $1{,}200\text{ VA}$, its power factor is $\cos 60^\circ = 0.5$, and its true power dissipation is $1{,}200 \times 0.5 = 600\text{ W}$.)*

{{< diagram src="diagrams/e3-kt13/power-factor-angles.svg" caption="Unit apparent-power quarter-circle comparing power factor (cos θ) horizontal projections at 30° (0.866), 45° (0.707), and 60° (0.500) (3-13B1, 3-13B4–3-13B6)." >}}

---

## Constant-Voltage Power Scaling ($P = E^2 / R$)

Students frequently guess wrong when asked how power changes if resistance changes—because the answer depends entirely on whether **voltage** or **current** is held constant!

* **Constant Voltage ($P = E^2 / R$):** Power is **inversely proportional** to resistance. If you keep voltage $E$ fixed and **halve the resistance**, current doubles ($I = E / (R/2) = 2I$), so power dissipation **doubles** {{< q "3-13B2" >}}:
  $$P_{\text{new}} = \frac{E^2}{R/2} = 2 \left(\frac{E^2}{R}\right) = 2 P_{\text{orig}}$$
  *(Numerical check: $10\text{ V}$ across $10\ \Omega$ dissipates $100 / 10 = 10\text{ W}$. Halve the resistor to $5\ \Omega$ at the same $10\text{ V}$: $100 / 5 = 20\text{ W}$ — doubled!)*
* *(Contrast — Constant Current, $P = I^2 R$: Only if current were held fixed would halving resistance halve power. And doubling voltage across a fixed resistor quadruples power because $E$ is squared.)*

---

## Electrical-to-Mechanical Power: Horsepower and Watts

Marine and aviation technicians routinely size electrical feeders and circuit breakers for mechanical loads such as radar antenna drive motors, transmitter cooling blowers, and bilge pumps. James Watt originally defined mechanical **horsepower** as the work rate required to lift $550\text{ pounds}$ vertically at a rate of $1\text{ foot per second}$ ($550\text{ ft}\cdot\text{lb/s}$, or $33{,}000\text{ ft}\cdot\text{lb/min}$).

Converted into SI electrical power units, **$746\text{ watts}$ (corresponding to lifting 550 pounds at the rate of one foot per second) is the equivalent of one horsepower** {{< q "3-13B3" >}}:

$$1\text{ HP} = 746\text{ W}$$

You will reuse this exact constant ($746\text{ W/HP}$) in Subelement I (Key Topic 62: Motors & Generators) when computing line currents for 3-HP and 7-HP motors!

---

## Common Exam Pitfalls & Concept Contrasts

- **Mixing Up $\cos 30^\circ$ and $\cos 60^\circ$:** Remember that **$\cos 0^\circ = 1$** and **$\cos 90^\circ = 0$**, so smaller angle = bigger cosine! Thus $\cos 30^\circ = \mathbf{0.866}$ (`3-13B6`), $\cos 45^\circ = \mathbf{0.707}$ (`3-13B5`), and $\cos 60^\circ = \mathbf{0.5}$ (`3-13B1`). (Watch out for tangent distractors like `0.577` and `1.73`!)
- **Halved Resistance at Constant Voltage (`3-13B2`):** Less resistance on a constant-voltage supply lets *more* current flow, so power **doubles** (it does NOT halve or quadruple).

{{< pool-quiz >}}
