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

While [Impedance Networks-1]({{< relref "/element-3/kt-16-impedance-networks-1.md" >}}) uses rectangular coordinates ($R \pm jX$) for direct addition in series circuits, multiplying or dividing AC quantities—such as applying AC Ohm's Law ($I = E / Z$)—is much cleaner in **polar coordinates** ($|Z|\ \angle\ \theta$; sometimes written in plain ASCII with a slash, such as `141 ohms, /45 degrees`). Plotting a sine-wave voltage in polar form produces a vector showing its **magnitude and phase angle** {{< q "3-17B6" >}}, drawn from the origin with length equal to amplitude and angle $\theta$ measured from the positive horizontal axis—the same phase angle that governs the AC power triangle in [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}).

## Series Impedance Networks in Polar Coordinates

For any **series** circuit containing resistance $R$, inductive reactance $X_L$, and capacitive reactance $X_C$:
1. Find the **net reactance**: $X_{\text{net}} = X_L - X_C$ (positive = net inductive; negative = net capacitive).
2. Find the **magnitude** via the Pythagorean theorem:
   $$|Z| = \sqrt{R^2 + X_{\text{net}}^2}$$
3. Find the **phase angle**:
   $$\theta = \arctan\left(\frac{X_{\text{net}}}{R}\right)$$

Standard right triangles ($1\text{-}1\text{-}\sqrt{2}$ and $3\text{-}4\text{-}5$) simplify the three series impedance calculations:

### Series RL: $100\ \Omega$ $X_L$ With $100\ \Omega$ $R$
- Rectangular: $100 + j100$
- Magnitude: $|Z| = \sqrt{100^2 + 100^2} = 100\sqrt{2} = \mathbf{141.4\ \Omega \approx 141\ \Omega}$
- Phase angle: $\theta = \arctan(100 / 100) = \mathbf{+45^\circ}$ (positive because inductive)
- Polar result: **$141\ \Omega\ \angle +45^\circ$** {{< q "3-17B2" >}}

### Series RC: $400\ \Omega$ $X_C$ With $300\ \Omega$ $R$
- Rectangular: $300 - j400$ (a $3\text{-}4\text{-}5$ triangle)
- Magnitude: $|Z| = \sqrt{300^2 + (-400)^2} = \mathbf{500\ \Omega}$
- Phase angle: $\theta = \arctan(-400 / 300) = \mathbf{-53.1^\circ}$ (negative because capacitive)
- Polar result: **$500\ \Omega\ \angle -53.1^\circ$** {{< q "3-17B3" >}}

### Series RLC: $300\ \Omega$ $X_C$, $600\ \Omega$ $X_L$, and $400\ \Omega$ $R$
Inductive and capacitive reactances oppose each other $180^\circ$ out of phase, so subtract them first (just as equal opposing reactances cancel completely at resonance in [R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}})):
- Net reactance: $X_{\text{net}} = X_L - X_C = 600 - 300 = +300\ \Omega$ (net inductive)
- Rectangular: $400 + j300$ (another $3\text{-}4\text{-}5$ triangle)
- Magnitude: $|Z| = \sqrt{400^2 + 300^2} = \mathbf{500\ \Omega}$
- Phase angle: $\theta = \arctan(300 / 400) = +36.87^\circ \approx \mathbf{+37^\circ}$
- Polar result: **$500\ \Omega\ \angle +37^\circ$** {{< q "3-17B4" >}}

## Parallel Impedance Networks in Polar Coordinates

For a **parallel** circuit containing one resistor $R$ and one reactive branch $X$ ($X_L$ or $X_C$), a direct polar formula avoids complex-conjugate algebra:

$$|Z_{\text{parallel}}| = \frac{R \cdot X}{\sqrt{R^2 + X^2}}$$

And for the phase angle, note the **inverted ratio** ($R$ over $X$) compared to a series circuit:
- **Parallel R-L (Inductive $\implies$ positive impedance angle):** $\theta = +\arctan\left(\frac{R}{X_L}\right)$
- **Parallel R-C (Capacitive $\implies$ negative impedance angle):** $\theta = -\arctan\left(\frac{R}{X_C}\right)$

*(Because branch currents split inversely with impedance in parallel circuits, $I_X / I_R = (V/X) / (V/R) = R / X$, which inverts the tangent ratio relative to series circuits. Even so, the impedance phase angle $\theta_Z$ remains **positive for inductive** and **negative for capacitive** networks in both series and parallel configurations.)*

### Parallel RL: $400\ \Omega$ $X_L$ With $300\ \Omega$ $R$
- Magnitude:
  $$|Z| = \frac{300 \times 400}{\sqrt{300^2 + 400^2}} = \frac{120{,}000}{500} = \mathbf{240\ \Omega}$$
- Phase angle (inductive $\implies$ positive, and $R/X_L = 300/400$):
  $$\theta = +\arctan\left(\frac{300}{400}\right) = \mathbf{+36.9^\circ}$$
- Polar result: **$240\ \Omega\ \angle +36.9^\circ$** {{< q "3-17B5" >}}
*(Sanity check: A parallel impedance is always smaller than its smallest branch, matching $240\ \Omega < 300\ \Omega$.)*

### Parallel RC: $100\text{ pF}$ Capacitor With $4{,}000\ \Omega$ Resistor at $500\text{ kHz}$
1. **Compute $X_C$:**
   $$X_C = \frac{1}{2\pi (500 \times 10^3\text{ Hz})(100 \times 10^{-12}\text{ F})} = \frac{1}{0.00031416} = 3{,}183.1\ \Omega$$
2. **Compute parallel magnitude $|Z|$:**
   $$|Z| = \frac{4{,}000 \times 3{,}183.1}{\sqrt{4{,}000^2 + 3{,}183.1^2}} = \frac{12{,}732{,}400}{\sqrt{26{,}132{,}126}} = \frac{12{,}732{,}400}{5{,}112} = \mathbf{2{,}490.7\ \Omega}$$ *(truncated to $2{,}490\ \Omega$ in the pool)*
3. **Compute phase angle (capacitive $\implies$ negative, and $R/X_C = 4{,}000 / 3{,}183.1$):**
   $$\theta = -\arctan\left(\frac{4{,}000}{3{,}183.1}\right) = -\arctan(1.2566) = \mathbf{-51.5^\circ}$$
- Polar result: **$2{,}490\ \Omega\ \angle -51.5^\circ$** {{< q "3-17B1" >}}

*(Sanity check: The parallel impedance must be smaller than both $4{,}000\ \Omega$ and $3{,}183\ \Omega$ [$2{,}490\ \Omega$], and because the reactive branch is capacitive, the phase angle must be negative [$-51.5^\circ$].)*

{{< diagram src="diagrams/e3-kt17/polar-coordinates-phasors.svg" caption="Polar phasor plot showing magnitude and phase angle for series RLC (500 Ω ∠ +37°), parallel RL (240 Ω ∠ +36.9°), and series RC (500 Ω ∠ −53.1°) alongside series/parallel formulas (3-17B1–3-17B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Parallel 100 pF & 4 kΩ at 500 kHz | Capacitive ($-$), $\arctan(R/X_C)$ → **$2{,}490\ \Omega\ \angle -51.5^\circ$** | {{< q "3-17B1" >}} |
| Series $100\ \Omega\ X_L$ & $100\ \Omega\ R$ | Inductive ($+$), $1\text{-}1\text{-}\sqrt{2}$ → **$141\ \Omega\ \angle +45^\circ$** | {{< q "3-17B2" >}} |
| Series $400\ \Omega\ X_C$ & $300\ \Omega\ R$ | Capacitive ($-$), $3\text{-}4\text{-}5$ → **$500\ \Omega\ \angle -53.1^\circ$** | {{< q "3-17B3" >}} |
| Series $300\ X_C$, $600\ X_L$, $400\ R$ | Net $+300\ X_L$ ($+$) → **$500\ \Omega\ \angle +37^\circ$** | {{< q "3-17B4" >}} |
| Parallel $400\ \Omega\ X_L$ & $300\ \Omega\ R$ | Smaller than branches, $\arctan(R/X_L)$ → **$240\ \Omega\ \angle +36.9^\circ$** | {{< q "3-17B5" >}} |
| Polar plot representation | Displays **magnitude and phase angle** | {{< q "3-17B6" >}} |

{{< pool-quiz >}}
