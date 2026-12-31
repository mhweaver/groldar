---
title: "Electrical Elements"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 1
weight: 1
status: "draft"
summary: "Energy storage in Joules across capacitors and inductors, electrical power in watts, inductive reactance (XL = 2πfL), and the AC power triangle."
questions:
  - "3-1A1"
  - "3-1A2"
  - "3-1A3"
  - "3-1A4"
  - "3-1A5"
  - "3-1A6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement A, Key Topic 1 — 3-1A1 through 3-1A6)"
  - "U.S. Navy NEETS Module 1: Matter, Energy, and Direct Current (NAVEDTRA 14173), Power & Energy"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Reactance & AC Power"
---

## Overview & Commercial Radio Context

Every piece of radio-frequency and power equipment a General Radiotelephone Operator License (GROL) holder maintains—from a 150-watt shipboard MF/HF single-sideband transceiver and its automatic antenna tuner to a hangar-mounted aviation VHF base station—operates by moving, storing, and transforming electrical energy. At direct current (DC), power calculations are straightforward because voltage and current remain steady and aligned. The moment alternating current (AC) enters the picture, however, inductors and capacitors begin storing energy in magnetic and electrostatic fields during one portion of the waveform cycle and returning it to the source during another. Understanding the distinction between energy and power, how capacitors store electrostatic energy, how coils oppose changing currents through inductive reactance, and why AC circuits exhibit three distinct forms of power (true, reactive, and apparent) lays the foundation for all subsequent RF troubleshooting, transmitter tuning, and power-supply maintenance.

---

## Energy Storage in Electrostatic Fields

Before analyzing AC power flow, it helps to separate **energy** (the total capacity to do electrical work) from **power** (the rate at which that work is done or energy is transferred). In the International System of Units (SI), electrical energy—including the **amount of electrical energy stored in an electrostatic field**—is expressed in **Joules** {{< q "3-1A3" >}}. One Joule equals the work performed when one watt of power is expended for one second ($1\text{ J} = 1\text{ W}\cdot\text{s}$), or when one coulomb of electric charge is moved across a potential difference of one volt ($1\text{ J} = 1\text{ C}\cdot\text{V}$).

The circuit component specifically designed to **store electrical energy in an electrostatic field** is the **capacitor** {{< q "3-1A4" >}}. Structurally, a capacitor consists of two conductive plates separated by an insulating material called a dielectric (such as air, ceramic, mica, polyester film, or aluminum oxide). When a voltage source is connected across the plates, electrons are pulled from one plate and forced onto the other. No steady DC current flows *through* the ideal dielectric, yet the separation of opposite charges establishes an intense electric (electrostatic) field across the insulating gap. That electric field physically strains the electron orbits within the dielectric molecules, storing potential energy.

The exact amount of energy stored in a charged capacitor is given by:

$$E = \frac{1}{2} C V^2$$

where $E$ is stored energy in Joules, $C$ is capacitance in Farads, and $V$ is the voltage across the plates in Volts. Notice the squared voltage term: doubling the voltage on a high-voltage transmitter filter capacitor quadruples the stored energy in Joules. This is why commercial transmitter power supplies include bleeder resistors across their high-voltage filter capacitors—even after AC mains power is disconnected, a charged capacitor bank can retain lethal energy in its electrostatic field until safely discharged.

By contrast, an **inductor** stores energy in a *magnetic* (electromagnetic) field created by current flow ($E = \frac{1}{2} L I^2$), a **battery** stores *chemical* energy and converts it to electrical energy via electrochemical reactions, and a **transformer** transfers energy between windings via mutual magnetic induction rather than storing bulk electrostatic energy.

{{< diagram src="diagrams/e3-kt01/electrostatic-capacitor.svg" caption="Figure 1. Parallel-plate capacitor connected to a DC source showing charge separation, dielectric insulation, and electrostatic field lines storing energy in Joules (3-1A3, 3-1A4)." >}}

---

## Electrical Power and the Watt

While Joules measure accumulated energy, technicians usually measure the *rate* at which circuits consume, transmit, or dissipate energy. The **basic unit of electrical power** is the **Watt** {{< q "3-1A2" >}}, defined as one Joule of energy transferred per second ($1\text{ W} = 1\text{ J/s}$).

In a purely resistive circuit—or any DC circuit—electrical power is simply the product of voltage and current:

$$P = E \times I = I^2 R = \frac{E^2}{R}$$

For example, a 50-ohm dummy load carrying 2 amperes of RF current dissipates $P = (2\text{ A})^2 \times 50\ \Omega = 200\text{ watts}$ of heat. On the exam, be careful not to confuse the basic SI electrical units:
- **Watt (W):** Electrical power (rate of energy use).
- **Volt (V):** Electromotive force or electrical potential difference.
- **Ampere (A):** Electrical current (rate of charge flow, 1 Coulomb per second).
- **Ohm ($\Omega$):** Electrical resistance or reactance (opposition to current flow).
- **Joule (J):** Electrical energy or work.
- **Coulomb (C):** Quantity of electrical charge ($6.24 \times 10^{18}$ electrons).

---

## Inductive Reactance ($X_L$)

When an alternating current passes through an inductor (a coil of wire, often wound on an air, ferrite, or powdered-iron core), the continually changing current creates an expanding and collapsing magnetic field. By electromagnetic induction, this changing field induces an opposing voltage (counter-EMF) inside the coil that resists any change in current. This frequency-dependent opposition to AC current is called **inductive reactance**, symbolized as $X_L$ and measured in ohms.

If both the signal frequency $f$ (in Hertz) and the coil's inductance $L$ (in Henries) are known, the **formula that determines the inductive reactance of a coil** is {{< q "3-1A5" >}}:

$$X_L = 2\pi f L$$

Because $2\pi$ is approximately $6.2832$, the formula tells you two crucial practical behaviors:
1. **Direct proportionality to frequency:** At DC ($f = 0\text{ Hz}$), an ideal inductor has zero reactance ($X_L = 0\ \Omega$) and behaves like a dead short (limited only by the wire's small DC resistance). As frequency climbs into the RF spectrum (kHz, MHz, GHz), $X_L$ increases linearly. That is why small RF chokes easily pass DC bias voltage to a transmitter power amplifier while presenting a high-impedance wall to RF energy.
2. **Direct proportionality to inductance:** Doubling the inductance $L$ doubles the inductive reactance at any given frequency.

**Worked Example:** Suppose an RF choke of $10\ \mu\text{H}$ ($10 \times 10^{-6}\text{ H}$) is used in a marine HF circuit operating at $10\text{ MHz}$ ($10 \times 10^6\text{ Hz}$). Its inductive reactance is:
$$X_L = 2 \times 3.1416 \times (10 \times 10^6\text{ Hz}) \times (10 \times 10^{-6}\text{ H}) \approx 628.3\ \Omega$$
Notice how the $10^6$ and $10^{-6}$ cancel neatly—a handy mental-math shortcut for MHz and $\mu\text{H}$!

Contrast $X_L$ with **capacitive reactance** ($X_C$), which opposes AC *inversely* with frequency:
$$X_C = \frac{1}{2\pi f C}$$
A common exam distractor swaps $X_L = 2\pi f L$ with $X_C = \frac{1}{2\pi f C}$ or drops the factor of $2$ (writing $\pi f L$). Remember that one full cycle of a sine wave spans $2\pi$ radians ($360^\circ$), which is where the $2\pi$ comes from in angular frequency $\omega = 2\pi f$.

---

## True Power, Reactive Power, and Apparent Power in AC Circuits

In a purely resistive AC circuit, voltage and current rise, peak, and cross zero in perfect lockstep (in phase, phase angle $\theta = 0^\circ$). Every watt supplied by the source is converted into heat, light, mechanical motion, or radiated RF energy. This real, work-performing power is called **true power** (or real/active power), measured in **Watts (W)**.

Real-world radio circuits, motors, power transformers, and detuned antenna systems, however, contain inductance and capacitance alongside resistance. An ideal inductor causes current to lag voltage by $90^\circ$; an ideal capacitor causes current to lead voltage by $90^\circ$. Whenever voltage and current are out of phase, energy flows from the source into the reactive component's magnetic or electrostatic field during one quarter-cycle and flows right back into the source during the next quarter-cycle.

This **out-of-phase power associated with inductors and capacitors** is called **reactive power** {{< q "3-1A6" >}}. Measured in **Volt-Amperes Reactive (VAR)** rather than watts, reactive power performs no net useful work and dissipates no heat in ideal components—yet it still forces real current to slosh back and forth through generator windings, transmission lines, and power wiring, causing copper ($I^2R$) losses and eating up equipment current ratings.

Now imagine connecting a standard AC voltmeter across an inductive load (such as a shipboard power transformer or motor) and placing an AC ammeter in series with the line. Neither basic instrument knows the phase angle $\theta$ between the voltage and current waveforms; each simply reports its RMS magnitude. When you multiply those two meter readings together ($V_{\text{RMS}} \times I_{\text{RMS}}$), **multiplying an AC voltmeter reading by an AC ammeter reading gives apparent power** {{< q "3-1A1" >}}. Apparent power is measured in **Volt-Amperes (VA)** (or kVA for generators and transformers).

These three AC power quantities form a right triangle called the **AC Power Triangle**:
- **Horizontal leg (adjacent):** True Power ($P$, in Watts) $= V_{\text{RMS}} \cdot I_{\text{RMS}} \cdot \cos\theta$
- **Vertical leg (opposite):** Reactive Power ($Q$, in VAR) $= V_{\text{RMS}} \cdot I_{\text{RMS}} \cdot \sin\theta$
- **Hypotenuse:** Apparent Power ($S$, in VA) $= V_{\text{RMS}} \cdot I_{\text{RMS}} = \sqrt{P^2 + Q^2}$

The ratio of True Power to Apparent Power is the **power factor** ($\text{PF} = P / S = \cos\theta$). Only when the circuit is purely resistive ($\theta = 0^\circ$, $\text{PF} = 1.0$) does apparent power equal true power. Whenever reactance is present ($\theta \neq 0^\circ$), apparent power is strictly *larger* than true power—which is why commercial AC generators, UPS units, and shipboard transformers are rated in VA or kVA rather than watts alone.

{{< diagram src="diagrams/e3-kt01/power-triangle.svg" caption="Figure 2. AC power triangle relating true power (P, watts), reactive power (Q, VAR), and apparent power (S, VA = V_ac × I_ac) through phase angle θ (3-1A1, 3-1A2, 3-1A6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Apparent Power vs. True Power vs. Power Factor:** Multiplying an AC voltmeter reading by an AC ammeter reading gives **apparent power** {{< q "3-1A1" >}}, *not* true power, because standard meters ignore phase angle. You only get true power when you multiply apparent power by the power factor ($\cos\theta$).
- **Joules vs. Coulombs vs. Watts:** **Joules** measure stored *energy* {{< q "3-1A3" >}}; **Coulombs** measure electrical *charge*; **Watts** measure *power* (energy per second {{< q "3-1A2" >}}).
- **Electrostatic vs. Magnetic Storage:** A **capacitor** stores energy in an *electrostatic* field {{< q "3-1A4" >}}; an **inductor** stores energy in a *magnetic* field.
- **Inductive vs. Capacitive Reactance Formula:** $X_L = 2\pi f L$ {{< q "3-1A5" >}} has $2\pi f L$ in the numerator (rises with frequency). Do not select $\pi f L$ (missing the 2) or $1 / (2\pi f C)$ (which is capacitive reactance $X_C$).

{{< pool-quiz >}}
