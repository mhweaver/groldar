---
title: "Resistance, Capacitance & Inductance"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 4
weight: 4
status: "fact-checked"
summary: "Free electrons in low-resistance conductors, gold/silver/copper ranking, series inductors vs. parallel capacitors, coil turn tuning, and bypass capacitors."
questions:
  - "3-4A1"
  - "3-4A2"
  - "3-4A3"
  - "3-4A4"
  - "3-4A5"
  - "3-4A6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement A, Key Topic 4 — 3-4A1 through 3-4A6)"
  - "U.S. Navy NEETS Module 1: Matter, Energy, and Direct Current (NAVEDTRA 14173), Conductance & Resistance"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Capacitance & Inductance"
---

Resistance, capacitance, and inductance are the three passive building blocks of analog and RF electronics. Whether designing a low-pass harmonic filter, decoupling a transceiver's DC supply rail, or tapping turns off an antenna loading coil to bring an HF whip into resonance, technicians rely on how real conductors behave, how inductors and capacitors combine in series and parallel, and how bypass capacitors steer AC signals to ground.

## Atomic Basis of Conductivity and Top Low-Resistance Metals

Electrical current in metallic wires is the drift of electrons moving from atom to atom under an applied voltage. Atoms in insulators (such as glass, ceramic, or quartz) bind their outer-shell (valence) electrons tightly, preventing easy migration. Good conductors with minimum resistance contain **many free electrons** {{< q "3-4A2" >}}—loosely bound valence electrons that detach effortlessly from their parent atoms and form a mobile "electron sea" ready to drift the instant an electric field is applied.

Among commonly available engineering metals, **gold, silver, and copper** are the best low-resistance conductors {{< q "3-4A3" >}}. Ranked by electrical conductivity (lowest resistivity first, expanded into a full five-metal scale in [Conduction]({{< relref "/element-3/kt-08-conduction.md" >}})):
1. **Silver** — The highest conductivity of all metals (often used as thin plating on RF tank coils, waveguides, and precision connectors where skin effect concentrates current at the surface).
2. **Copper** — Nearly as conductive as silver (~94% of silver's conductivity) at a fraction of the cost; the universal workhorse for wire, PCB traces, transformer windings, and coaxial cable.
3. **Gold** — Slightly higher resistivity than copper (~70% of copper's conductivity), yet prized for relay contacts, edge connectors, and RF switches because it does not oxidize or tarnish in humid or marine environments.
4. *(For reference: Aluminum follows closely behind gold in conductivity and is widely used in antenna tubing and overhead power lines because of its light weight; iron, nickel, bronze, stainless steel, zinc, and lead all have substantially higher resistance.)*

Real circuits do not stop at a single wire, however—engineers arrange resistors, inductors, and capacitors into series and parallel groups to achieve values, ratings, or frequency responses no single part can provide.

## Combining Inductors in Series and Capacitors in Parallel

A reliable memory anchor is that inductors combine just like resistors, whereas capacitors combine in the exact opposite way (assuming inductors are magnetically shielded or separated so there is no mutual inductance between them):

### Inductors in Series (Additive)
Connecting inductors end-to-end forces the same current through every winding in sequence, increasing the total effective number of turns and total magnetic flux linkage. The total inductance of inductors wired in series is calculated by simple **addition** {{< q "3-4A1" >}}:

$$L_T = L_1 + L_2 + \dots + L_n$$

*(Conversely, inductors in parallel combine via the reciprocal formula: $\frac{1}{L_T} = \frac{1}{L_1} + \frac{1}{L_2} + \dots$, just like parallel resistors.)*

### Capacitors in Parallel (Additive)
Wiring capacitors side-by-side (in parallel) ties all their top plates together and all their bottom plates together. Physically, this is identical to building one larger capacitor with a combined plate surface area equal to the sum of all individual plate areas. Since capacitance increases directly with plate area, the total capacitance of three capacitors in parallel is found by **adding them directly** {{< q "3-4A5" >}}:

$$C_T = C_1 + C_2 + C_3$$

*(Conversely, capacitors in series increase the effective spacing between the outer plates and reduce total capacitance via the reciprocal formula: $\frac{1}{C_T} = \frac{1}{C_1} + \frac{1}{C_2} + \frac{1}{C_3}$.)*

| Connection | Resistors ($R$) | Inductors ($L$, no mutual coupling) | Capacitors ($C$) |
| :--- | :--- | :--- | :--- |
| **Series** | $R_T = R_1 + R_2 + \dots$ | **$L_T = L_1 + L_2 + \dots$** | $\frac{1}{C_T} = \frac{1}{C_1} + \frac{1}{C_2} + \dots$ |
| **Parallel** | $\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2} + \dots$ | $\frac{1}{L_T} = \frac{1}{L_1} + \frac{1}{L_2} + \dots$ | **$C_T = C_1 + C_2 + \dots$** |

{{< diagram src="diagrams/e3-kt04/series-parallel-rlc.svg" caption="Figure 1. Left: Inductors in series sum directly like resistors (LT = L1 + L2). Right: Capacitors in parallel sum directly because plate areas combine (CT = C1 + C2 + C3) (3-4A1, 3-4A5)." >}}

## Controlling Inductance in Antenna Coils

How do you physically change the inductance of a coil in the field—for example, when tuning a mobile or marine HF antenna's base-loading coil or an RF tank inductor? The inductance of a single-layer solenoid coil follows the physical relationship:

$$L \propto \frac{\mu \cdot N^2 \cdot A}{\ell}$$

where:
- $\mu$ is the **permeability** of the core material (adding a ferrite or iron core *increases* $L$).
- $N$ is the **number of turns** (note the $N^2$ dependence: halving the turns quarters the inductance, assuming length stays constant).
- $A$ is the **cross-sectional area** of the coil (wider diameter *increases* $L$).
- $\ell$ is the **length** of the coil (stretching turns apart *increases* $\ell$ and *reduces* $L$; compressing turns together *decreases* $\ell$ and *increases* $L$).

From this relationship, you reduce the inductance of an antenna coil by **reducing the number of turns** {{< q "3-4A6" >}} (for instance, moving a shorting tap clip or unwinding excess turns). By contrast, adding turns increases $N$, adding a higher-permeability core increases $\mu$, and compressing the turns decreases $\ell$—each of which *increases* inductance.

## Bypass Capacitors: Keeping AC Out of DC Paths

Capacitors behave as frequency-selective gates: their capacitive reactance $X_C = \frac{1}{2\pi f C}$ is infinite at DC ($0\text{ Hz}$), blocking direct current completely, yet drops to a very small value at audio or radio frequencies. Engineers exploit this property in two complementary roles:
- **Coupling (blocking) capacitor** (connected in *series* between stages): Passes AC signal forward while blocking DC bias voltages from upsetting the next stage.
- **Bypass capacitor** (connected in *shunt* from a circuit node directly to ground): Removes alternating current by providing a **low-impedance path to ground** {{< q "3-4A4" >}} while leaving the node's steady DC bias voltage undisturbed.

Where do you see bypass capacitors in practical radio gear?
1. **Emitter / Cathode Bypass:** Placed in parallel with a transistor's emitter biasing resistor ($R_E$). The resistor establishes a stable DC bias point, while the bypass capacitor shunts the AC signal component around $R_E$ straight to ground so AC negative feedback does not kill the stage's voltage gain.
2. **Power Supply Decoupling:** Placed from a stage's $+V_{CC}$ power rail to ground right beside an RF amplifier or digital IC. Any stray RF signal or switching noise trying to travel back along the DC power bus sees a near-short to ground through the bypass capacitor, preventing unwanted feedback and parasitic oscillation between stages.

{{< diagram src="diagrams/e3-kt04/bypass-capacitor.svg" caption="Figure 2. A bypass capacitor blocks steady DC (XC = ∞) while shunting unwanted AC or RF signals to ground through a low-impedance path (3-4A4)." >}}

These series-parallel rules and reactance behaviors apply directly when combining [capacitors]({{< relref "/element-3/kt-20-capacitors.md" >}}) for higher voltage ratings or preserving time constants in [RC networks]({{< relref "/element-3/kt-15-rc-time-constants-2.md" >}}).

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Series inductors | Add directly ($L_T = L_1 + L_2 + \dots$) when uncoupled | {{< q "3-4A1" >}} |
| Good low-resistance conductors | Contain **many free electrons** (loosely bound valence electrons) | {{< q "3-4A2" >}} |
| Top low-resistance metals | **Gold, silver, and copper** | {{< q "3-4A3" >}} |
| Bypass capacitor role | Shunts **AC** to ground via a low-impedance path; blocks DC | {{< q "3-4A4" >}} |
| Parallel capacitors | Add directly ($C_T = C_1 + C_2 + C_3$) as plate areas combine | {{< q "3-4A5" >}} |
| Reducing antenna coil inductance | **Reduce the number of turns** ($L \propto N^2$) | {{< q "3-4A6" >}} |

{{< pool-quiz >}}
