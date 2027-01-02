---
title: "Impedance Networks-1"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 16
weight: 16
status: "fact-checked"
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

When a Vector Network Analyzer (VNA) or antenna analyzer measures a marine whip, coaxial matching stub, or receiver front-end filter, it reports a complex **impedance** such as $20 + j19\ \Omega$ or $400 - j318\ \Omega$. Because resistance ($R$) dissipates energy in phase while reactance ($X_L$ or $X_C$) stores energy $90^\circ$ out of phase, ohms of resistance and reactance cannot be added arithmetically. Building on the reactance and phase concepts in [Electrical Elements]({{< relref "/element-3/kt-01-electrical-elements.md" >}}), this chapter expresses series and parallel RL and RC networks in rectangular coordinates ($R \pm jX$).

## Rectangular Complex Impedance ($R \pm jX$)

Engineers represent complex impedance on the rectangular complex plane as:

$$Z = R \pm jX$$

where:
- **$R$ (Real part, horizontal axis):** Pure resistance in ohms (always listed **first**, never attached to $j$).
- **$+jX_L$ (Positive imaginary axis, $+90^\circ$):** Inductive reactance ($X_L = 2\pi f L$). **Inductors always carry a plus sign ($+j$).**
- **$-jX_C$ (Negative imaginary axis, $-90^\circ$):** Capacitive reactance ($X_C = \frac{1}{2\pi f C}$). **Capacitors always carry a minus sign ($-j$).**

*(Mathematicians write $i = \sqrt{-1}$, whereas electrical engineering reserves $i$ for instantaneous current and uses $j$ instead.)*

## Series R-L and R-C Impedance Networks in Rectangular Form

For a **series** circuit, total impedance is the direct rectangular sum of the resistance and the reactance:
- **Series R-L:** $Z = R + jX_L$
- **Series R-C:** $Z = R - jX_C$

Notice how metric prefixes simplify each series calculation:

### Series RL (VHF): $0.1\ \mu\text{H}$ and $20\ \Omega$ at $30\text{ MHz}$
Because $\text{MHz} \times \mu\text{H} = 10^6 \times 10^{-6} = 1$:
$$X_L = 2\pi f L = 2 \times 3.1416 \times 30 \times 0.1 = 18.85\ \Omega \approx 19\ \Omega$$
Since it is an inductor in series ($+j$):
$$Z = \mathbf{20 + j19}$$ {{< q "3-16B1" >}}

### Series RL (HF): $0.1\ \mu\text{H}$ and $30\ \Omega$ at $5\text{ MHz}$
$$X_L = 2\pi f L = 6.2832 \times 5 \times 0.1 = 3.14\ \Omega \approx 3\ \Omega$$
In series with $R = 30\ \Omega$ ($+j$ for inductor):
$$Z = \mathbf{30 + j3}$$ {{< q "3-16B2" >}}

### Series RL (UHF): $10\ \mu\text{H}$ and $40\ \Omega$ at $500\text{ MHz}$
$$X_L = 2\pi f L = 6.2832 \times 500 \times 10 = 31{,}416\ \Omega \approx 31{,}400\ \Omega$$
In series with $R = 40\ \Omega$ ($+j$ for inductor):
$$Z = \mathbf{40 + j31400}$$ {{< q "3-16B3" >}}
*(Practical RF note: At 500 MHz UHF, even a modest $10\ \mu\text{H}$ coil presents a $31.4\text{ k}\Omega$ RF choke impedance.)*

### Series RL (LF): $1.0\text{ mH}$ and $200\ \Omega$ at $30\text{ kHz}$
Because $\text{kHz} \times \text{mH} = 10^3 \times 10^{-3} = 1$:
$$X_L = 2\pi f L = 6.2832 \times 30 \times 1.0 = 188.5\ \Omega \quad (\text{pool truncates to } 188\ \Omega)$$
In series with $R = 200\ \Omega$ ($+j$ for inductor):
$$Z = \mathbf{200 + j188}\ \Omega$$ {{< q "3-16B4" >}}

### Series RC (MF): $0.001\ \mu\text{F}$ and $400\ \Omega$ at $500\text{ kHz}$
First compute capacitive reactance $X_C$:
$$X_C = \frac{1}{2\pi f C} = \frac{1}{2\pi (500 \times 10^3\text{ Hz})(0.001 \times 10^{-6}\text{ F})} = \frac{1}{0.0031416} = 318.3\ \Omega \approx 318\ \Omega$$
Since it is a capacitor in series (**$-j$**):
$$Z = \mathbf{400 - j318}$$ {{< q "3-16B6" >}}

## Parallel R-C Impedance Network in Rectangular Form

A **parallel** R-C network requires one extra algebraic step because you cannot simply write $R - jX_C$. Instead, combine the two parallel branches using the complex product-over-sum rule:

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

**Sanity Check for Parallel R-C:** Because $X_C \approx 318\ \Omega$ is slightly larger than $R = 300\ \Omega$, the smaller-impedance resistive branch carries more current, making the parallel combination slightly more resistive than capacitive. The real part ($159$) stays larger than the imaginary part ($150$), both sit below their individual branch values, and the capacitive sign remains negative ($-j$).

Rectangular notation makes series addition straightforward, whereas multiplying or dividing AC quantities—such as applying AC Ohm's Law ($I = E / Z$)—is simpler in polar coordinates, covered in [Impedance Networks-2]({{< relref "/element-3/kt-17-impedance-networks-2.md" >}}). When both inductive and capacitive reactances are present and cancel at resonance ($+jX_L - jX_C = 0$), the network reduces to pure resistance, as examined in [R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}}).

{{< diagram src="diagrams/e3-kt16/complex-impedance-plane.svg" caption="Rectangular complex impedance plane (R ± jX) plotting series RL (20 + j19 Ω), series RC (400 − j318 Ω), and parallel RC (159 − j150 Ω) (3-16B1–3-16B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Series $0.1\ \mu\text{H}$ + $20\ \Omega$ at 30 MHz | Inductor ($+j$), $R$ first → **$20 + j19$** | {{< q "3-16B1" >}} |
| Series $0.1\ \mu\text{H}$ + $30\ \Omega$ at 5 MHz | Inductor ($+j$), $X_L \approx 3\ \Omega$ → **$30 + j3$** | {{< q "3-16B2" >}} |
| Series $10\ \mu\text{H}$ + $40\ \Omega$ at 500 MHz | Inductor ($+j$), $X_L \approx 31.4\text{ k}\Omega$ → **$40 + j31400$** | {{< q "3-16B3" >}} |
| Series $1.0\text{ mH}$ + $200\ \Omega$ at 30 kHz | Inductor ($+j$), $\text{kHz}\cdot\text{mH} = 1$ → **$200 + j188$** | {{< q "3-16B4" >}} |
| Parallel $0.01\ \mu\text{F}$ + $300\ \Omega$ at 50 kHz | Capacitor ($-j$), smaller than branches → **$159 - j150$** | {{< q "3-16B5" >}} |
| Series $0.001\ \mu\text{F}$ + $400\ \Omega$ at 500 kHz | Capacitor ($-j$), $X_C \approx 318\ \Omega$ → **$400 - j318$** | {{< q "3-16B6" >}} |

{{< pool-quiz >}}
