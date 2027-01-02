---
title: "Impedance Networks-2"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 17
weight: 17
status: "fact-checked"
summary: "Polar coordinate impedance (|Z| ∠ θ) for series and parallel RL, RC, and RLC circuits with phase-angle sign rules."
questions:
  - "3-17B1"
  - "3-17B2"
  - "3-17B3"
  - "3-17B4"
  - "3-17B5"
  - "3-17B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 17 — 3-17B1 through 3-17B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Polar Impedance & Phasors"
---

While [Impedance Networks-1]({{< relref "/element-3/kt-16-impedance-networks-1.md" >}}) uses rectangular coordinates ($R \pm jX$) for direct addition in series circuits, multiplying or dividing AC quantities—such as applying AC Ohm's Law ($I = E / Z$)—is much cleaner in **polar coordinates** ($|Z|\ \angle\ \theta$). **Using the polar coordinate system to visually represent a voltage in a sine-wave circuit produces a plot showing the magnitude and phase angle** {{< q "3-17B6" >}}, drawn as an arrow from the origin whose length gives amplitude and whose angle relative to the horizontal reference axis gives phase ($\theta$), the same phase angle that governs the AC power triangle in [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}).

## Series Impedance Networks in Polar Coordinates

For any **series** circuit containing resistance $R$, inductive reactance $X_L$, and capacitive reactance $X_C$:
1. Find the **net reactance**: $X_{\text{net}} = X_L - X_C$ (positive = net inductive; negative = net capacitive).
2. Find the **magnitude** via the Pythagorean theorem:
   $$|Z| = \sqrt{R^2 + X_{\text{net}}^2}$$
3. Find the **phase angle**:
   $$\theta = \arctan\left(\frac{X_{\text{net}}}{R}\right)$$

Standard right triangles ($1\text{-}1\text{-}\sqrt{2}$ and $3\text{-}4\text{-}5$) simplify the three series impedance calculations:

### 1. $100\ \Omega$ Inductive Reactance in Series With $100\ \Omega$ Resistor
- Rectangular: $100 + j100$
- Magnitude: $|Z| = \sqrt{100^2 + 100^2} = 100\sqrt{2} = \mathbf{141.4\ \Omega \approx 141\ \Omega}$
- Phase angle: $\theta = \arctan(100 / 100) = \mathbf{+45^\circ}$ (positive because inductive)
- Polar result: **141 ohms, /45 degrees** {{< q "3-17B2" >}}

### 2. $400\ \Omega$ Capacitive Reactance in Series With $300\ \Omega$ Resistor
- Rectangular: $300 - j400$ (a $3\text{-}4\text{-}5$ triangle)
- Magnitude: $|Z| = \sqrt{300^2 + (-400)^2} = \mathbf{500\ \Omega}$
- Phase angle: $\theta = \arctan(-400 / 300) = \mathbf{-53.1^\circ}$ (negative because capacitive)
- Polar result: **500 ohms, /-53.1 degrees** {{< q "3-17B3" >}}

### 3. $300\ \Omega$ Capacitor, $600\ \Omega$ Inductor, and $400\ \Omega$ Resistor All in Series
Inductive and capacitive reactances oppose each other $180^\circ$ out of phase, so subtract them first (just as equal opposing reactances cancel completely at resonance in [R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}})):
- Net reactance: $X_{\text{net}} = X_L - X_C = 600 - 300 = +300\ \Omega$ (net inductive)
- Rectangular: $400 + j300$ (another $3\text{-}4\text{-}5$ triangle)
- Magnitude: $|Z| = \sqrt{400^2 + 300^2} = \mathbf{500\ \Omega}$
- Phase angle: $\theta = \arctan(300 / 400) = +36.87^\circ \approx \mathbf{+37^\circ}$
- Polar result: **500 ohms, /37 degrees** {{< q "3-17B4" >}}

## Parallel Impedance Networks in Polar Coordinates

For a **parallel** circuit containing one resistor $R$ and one reactive branch $X$ ($X_L$ or $X_C$), a direct polar formula avoids complex-conjugate algebra:

$$|Z_{\text{parallel}}| = \frac{R \cdot X}{\sqrt{R^2 + X^2}}$$

And for the phase angle, note the **inverted ratio** ($R$ over $X$) compared to a series circuit:
- **Parallel R-L (Inductive $\implies$ positive impedance angle):** $\theta = +\arctan\left(\frac{R}{X_L}\right)$
- **Parallel R-C (Capacitive $\implies$ negative impedance angle):** $\theta = -\arctan\left(\frac{R}{X_C}\right)$

*(Because branch currents split inversely with impedance in parallel circuits, $I_X / I_R = (V/X) / (V/R) = R / X$, which inverts the tangent ratio relative to series circuits. Even so, the impedance phase angle $\theta_Z$ remains **positive for inductive** and **negative for capacitive** networks in both series and parallel configurations.)*

### 4. $400\ \Omega$ Inductive Reactance in Parallel With $300\ \Omega$ Resistor
- Magnitude:
  $$|Z| = \frac{300 \times 400}{\sqrt{300^2 + 400^2}} = \frac{120{,}000}{500} = \mathbf{240\ \Omega}$$
- Phase angle (inductive $\implies$ positive, and $R/X_L = 300/400$):
  $$\theta = +\arctan\left(\frac{300}{400}\right) = \mathbf{+36.9^\circ}$$
- Polar result: **240 ohms, /36.9 degrees** {{< q "3-17B5" >}}
*(Sanity check: A parallel impedance is always smaller than the smallest branch ($240\ \Omega < 300\ \Omega$), ruling out $500\ \Omega$.)*

### 5. $100\text{ pF}$ Capacitor in Parallel With $4{,}000\ \Omega$ Resistor at $500\text{ kHz}$
1. **Compute $X_C$:**
   $$X_C = \frac{1}{2\pi (500 \times 10^3\text{ Hz})(100 \times 10^{-12}\text{ F})} = \frac{1}{0.00031416} = 3{,}183.1\ \Omega$$
2. **Compute parallel magnitude $|Z|$:**
   $$|Z| = \frac{4{,}000 \times 3{,}183.1}{\sqrt{4{,}000^2 + 3{,}183.1^2}} = \frac{12{,}732{,}400}{\sqrt{26{,}132{,}126}} = \frac{12{,}732{,}400}{5{,}112} = \mathbf{2{,}490.7\ \Omega \approx 2{,}490\ \Omega}$$
3. **Compute phase angle (capacitive $\implies$ negative, and $R/X_C = 4{,}000 / 3{,}183.1$):**
   $$\theta = -\arctan\left(\frac{4{,}000}{3{,}183.1}\right) = -\arctan(1.2566) = \mathbf{-51.5^\circ}$$
- Polar result: **2490 ohms, /-51.5 degrees** {{< q "3-17B1" >}}

*(Sanity check: The parallel impedance must be smaller than both $4{,}000\ \Omega$ and $3{,}183\ \Omega$ ($2{,}490\ \Omega$), and because the reactive branch is capacitive, the phase angle must be negative ($-51.5^\circ$)).*

{{< diagram src="diagrams/e3-kt17/polar-coordinates-phasors.svg" caption="Polar phasor plot showing magnitude and phase angle for series RLC (500 Ω ∠ +37°), parallel RL (240 Ω ∠ +36.9°), and series RC (500 Ω ∠ −53.1°) alongside series/parallel formulas (3-17B1–3-17B6)." >}}

## Quick Exam Checkpoints

- **Angle Sign Consistency:** Impedance phase angle is **positive ($+$)** whenever net reactance is inductive {{< q "3-17B2" >}} {{< q "3-17B4" >}} {{< q "3-17B5" >}} and **negative ($-$)** whenever net reactance is capacitive {{< q "3-17B1" >}} {{< q "3-17B3" >}}.
- **Parallel vs. Series Magnitude Check:** Series impedance is always *larger* than either $R$ or $X$ alone ($500 > 400$), whereas parallel impedance is always *smaller* than either branch alone ($240 < 300$, $2490 < 3183$).
- **Parallel Angle Ratio Flip:** Use $\arctan(X / R)$ for series circuits and $\arctan(R / X)$ for parallel circuits; forgetting to invert the ratio gives $53.1^\circ$ instead of $36.9^\circ$ (or $38.5^\circ$ instead of $51.5^\circ$).

{{< pool-quiz >}}
