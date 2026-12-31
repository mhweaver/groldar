---
title: "Impedance Networks-1"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 16
weight: 16
status: "draft"
summary: "Rectangular complex impedance notation (R ± jX) for series and parallel RL and RC networks."
questions:
  - "3-16B1"
  - "3-16B2"
  - "3-16B3"
  - "3-16B4"
  - "3-16B5"
  - "3-16B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 16 — 3-16B1 through 3-16B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Complex Impedance & j-Operator"
---

## Overview & Commercial Radio Context

When an RF technician hooks a Vector Network Analyzer (VNA) or antenna analyzer up to a marine whip antenna, coaxial matching stub, or receiver front-end filter, the screen does not just read "50 ohms"—it reads a complex **impedance** such as $20 + j19\ \Omega$ or $400 - j318\ \Omega$. Because resistance ($R$) dissipates energy in phase while reactance ($X_L$ or $X_C$) stores energy $90^\circ$ out of phase, you cannot simply add ohms arithmetically. Instead, engineers represent impedance in **rectangular coordinates** on the complex plane as:

$$Z = R \pm jX$$

where:
- **$R$ (Real part, horizontal axis):** Pure resistance in ohms (always listed **first**, never attached to $j$).
- **$+jX_L$ (Positive imaginary axis, $+90^\circ$):** Inductive reactance ($X_L = 2\pi f L$). **Inductors always carry a PLUS sign ($+j$).**
- **$-jX_C$ (Negative imaginary axis, $-90^\circ$):** Capacitive reactance ($X_C = \frac{1}{2\pi f C}$). **Capacitors always carry a MINUS sign ($-j$).**

*(Why $j$ instead of $i$? Mathematicians use $i = \sqrt{-1}$, but electrical engineers already reserved $i$ for instantaneous current—so electronics uses $j$ to avoid confusion!)*

---

## Series R-L and R-C Impedance Networks in Rectangular Form

For a **series** circuit, total impedance is simply the direct rectangular sum of the resistance and the reactance:
- **Series R-L:** $Z = R + jX_L$
- **Series R-C:** $Z = R - jX_C$

Watch how cleanly the metric prefixes cancel out in each of the five series problems in Key Topic 16:

### 1. $0.1\ \mu\text{H}$ Inductor in Series With $20\ \Omega$ Resistor at $30\text{ MHz}$
Notice $\text{MHz} \times \mu\text{H} = 10^6 \times 10^{-6} = 1$:
$$X_L = 2\pi f L = 2 \times 3.1416 \times 30 \times 0.1 = 18.85\ \Omega \approx 19\ \Omega$$
Since it is an inductor in series ($+j$):
$$Z = \mathbf{20 + j19}$$ {{< q "3-16B1" >}}

### 2. $0.1\ \mu\text{H}$ Inductor in Series With $30\ \Omega$ Resistor at $5\text{ MHz}$
$$X_L = 2\pi f L = 6.2832 \times 5 \times 0.1 = 3.14\ \Omega \approx 3\ \Omega$$
In series with $R = 30\ \Omega$ ($+j$ for inductor):
$$Z = \mathbf{30 + j3}$$ {{< q "3-16B2" >}}

### 3. $10\ \mu\text{H}$ Inductor in Series With $40\ \Omega$ Resistor at $500\text{ MHz}$
$$X_L = 2\pi f L = 6.2832 \times 500 \times 10 = 31{,}416\ \Omega \approx 31{,}400\ \Omega$$
In series with $R = 40\ \Omega$ ($+j$ for inductor):
$$Z = \mathbf{40 + j31400}$$ {{< q "3-16B3" >}}
*(Practical RF note: At 500 MHz UHF, even a modest $10\ \mu\text{H}$ coil looks like a massive $31.4\text{ k}\Omega$ RF choke!)*

### 4. $1.0\text{ mH}$ Inductor in Series With $200\ \Omega$ Resistor at $30\text{ kHz}$
Notice $\text{kHz} \times \text{mH} = 10^3 \times 10^{-3} = 1$:
$$X_L = 2\pi f L = 6.2832 \times 30 \times 1.0 = 188.5\ \Omega \approx 188\ \Omega$$
In series with $R = 200\ \Omega$ ($+j$ for inductor):
$$Z = \mathbf{200 + j188}$$ {{< q "3-16B4" >}}

### 5. $0.001\ \mu\text{F}$ Capacitor in Series With $400\ \Omega$ Resistor at $500\text{ kHz}$
First compute capacitive reactance $X_C$:
$$X_C = \frac{1}{2\pi f C} = \frac{1}{2\pi (500 \times 10^3\text{ Hz})(0.001 \times 10^{-6}\text{ F})} = \frac{1}{0.0031416} = 318.3\ \Omega \approx 318\ \Omega$$
Since it is a capacitor in series (**$-j$**):
$$Z = \mathbf{400 - j318}$$ {{< q "3-16B6" >}}

---

## Parallel R-C Impedance Network in Rectangular Form

A **parallel** R-C network requires one extra algebra step because you cannot simply write $R - jX_C$! Instead, you combine the two parallel branches using the complex product-over-sum rule:

$$Z_{\text{parallel}} = \frac{R \cdot (-jX_C)}{R - jX_C}$$

Multiplying numerator and denominator by the complex conjugate $(R + jX_C)$ separates the answer cleanly into its real ($R_{\text{eq}}$) and imaginary ($-jX_{\text{eq}}$) rectangular components:

$$Z_{\text{parallel}} = \underbrace{\frac{R \cdot X_C^2}{R^2 + X_C^2}}_{R_{\text{eq}}} - j \underbrace{\frac{R^2 \cdot X_C}{R^2 + X_C^2}}_{X_{\text{eq}}}$$

### Worked Example: $0.01\ \mu\text{F}$ Capacitor in Parallel With $300\ \Omega$ Resistor at $50\text{ kHz}$
1. **Compute $X_C$:**
   $$X_C = \frac{1}{2\pi (50 \times 10^3)(0.01 \times 10^{-6})} = \frac{1}{0.0031416} = 318.31\ \Omega$$
2. **Compute the common denominator $R^2 + X_C^2$:**
   $$R^2 + X_C^2 = 300^2 + 318.31^2 = 90{,}000 + 101{,}321 = 191{,}321$$
3. **Compute Equivalent Series Resistance ($R_{\text{eq}}$):**
   $$R_{\text{eq}} = \frac{300 \times 101{,}321}{191{,}321} = 158.88\ \Omega \approx \mathbf{159\ \Omega}$$
4. **Compute Equivalent Series Capacitive Reactance ($X_{\text{eq}}$):**
   $$X_{\text{eq}} = \frac{90{,}000 \times 318.31}{191{,}321} = 149.74\ \Omega \approx \mathbf{150\ \Omega}$$
5. **Write in rectangular form (capacitor = minus $j$):**
   $$Z = \mathbf{159 - j150}$$ {{< q "3-16B5" >}}

**Brilliant Sanity Check for Parallel R-C (`3-16B5`):** Notice that $X_C \approx 318\ \Omega$ is slightly *larger* than $R = 300\ \Omega$. In a parallel circuit, the *smaller*-impedance branch carries more current, so the overall parallel circuit is slightly more **resistive** than capacitive—meaning the real part ($159$) must be slightly larger than the imaginary part ($150$), and the sign must be **negative** ($-j$) because it's a capacitor! That instantly eliminates `150 - j159`, `150 + j159`, and `159 + j150`!

{{< diagram src="diagrams/e3-kt16/complex-impedance-plane.svg" caption="Rectangular complex impedance plane (R ± jX) plotting series RL (20 + j19 Ω), series RC (400 − j318 Ω), and parallel RC (159 − j150 Ω) (3-16B1–3-16B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Sign Rule (`+j` vs. `-j`):** **Inductors = $+j$** (`3-16B1`–`3-16B4`); **Capacitors = $-j$** (`3-16B5`, `3-16B6`). Never flip them!
- **Order Rule (`R` always comes FIRST):** Every question includes swapped distractors like `19 + j20` or `31400 + j40` where $X$ is put first and $R$ is attached to $j$. Resistance is *always* the real (non-$j$) number!
- **Spotting Parallel vs. Series:** Read carefully! `3-16B5` says **in parallel**, whereas the other five say **in series**. In parallel, both $R_{\text{eq}}$ and $X_{\text{eq}}$ are strictly *smaller* than the individual component values ($159 < 300$ and $150 < 318$).

{{< pool-quiz >}}
