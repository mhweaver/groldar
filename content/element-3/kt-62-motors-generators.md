---
title: "Motors & Generators"
element: 3
subelement: "I"
subelement_title: "Power Sources"
key_topic: 62
weight: 62
status: "draft"
summary: "Series and shunt DC motor runaway physics, AC generator field current control, voltage regulation, and horsepower line current math."
questions:
  - "3-62I1"
  - "3-62I2"
  - "3-62I3"
  - "3-62I4"
  - "3-62I5"
  - "3-62I6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

Large commercial vessels and shore stations depend on rotating electrical machinery—DC radar scanner drive motors, high-power cooling blowers, shunt-wound DC battery-charging dynamos, and diesel-driven shipboard AC generators. Understanding how magnetic field strength controls DC motor speed (and why losing load or losing field excitation causes violent overspeed runaway!), how AC generator output voltage is regulated via field excitation current, and how to convert mechanical horsepower into real AC and DC motor line currents rounds out Subelement I.

---

## DC Motor Speed Physics: Why Weakening the Magnetic Field Makes a Motor Race!

Every spinning DC motor simultaneously acts like a generator inside its own windings, generating an opposing **counter-EMF ($E_{\text{back}}$)** proportional to both **magnetic field flux ($\Phi$)** and **rotational speed ($\omega$)**:

$$E_{\text{back}} \propto \Phi \times \text{Speed} \implies \text{Speed} \propto \frac{E_{\text{back}}}{\Phi}$$

Look closely at that denominator ($\Phi$): **magnetic field flux sits in the BOTTOM of the speed equation!** If the magnetic field weakens, the spinning armature must spin **faster** to generate enough counter-EMF to oppose the applied DC supply voltage! That single counter-intuitive law explains two legendary DC motor hazards:

### 1. Removing the Mechanical Load From a Series DC Motor
In a **series-wound DC motor**, the field coil is wired directly in series with the armature—meaning heavy mechanical load draws high current (creating a huge starting torque, great for winches and starters!). Now suppose a drive belt snaps or someone uncouples the mechanical load while the series motor is powered:
- With zero load, armature current drops sharply.
- Because the field is in series, field current and magnetic flux ($\Phi$) plummet right along with it!
- With $\Phi$ collapsing toward zero, the motor tries to accelerate infinitely fast to restore counter-EMF—until centrifugal force literally rips the rotor windings and commutator apart!

Therefore, **if the load is removed from an operating series DC motor, it will accelerate until it falls apart** {{< q "3-62I1" >}}. *(Never run a series DC motor unloaded—always couple it directly to its mechanical load via gears or shaft, never via a slip-prone belt!)*

### 2. Opening the Field Circuit of a Shunt DC Motor
In a **shunt-wound DC motor**, the high-resistance field winding is wired in parallel (shunt) across the DC supply, providing steady flux $\Phi$ and rock-steady speed from no-load to full-load. What happens if a broken wire or corroded brush opens that shunt field while the motor is running under a light or normal load?
- Field flux $\Phi$ collapses down to tiny residual core magnetism!
- Just like the unloaded series motor, dividing by tiny residual $\Phi$ causes armature current to surge and the motor to overspeed dramatically!

Accordingly, **if a shunt motor running with a load has its shunt field opened, it will speed up** {{< q "3-62I2" >}} (often racing to dangerous runaway speeds if lightly loaded, or blowing its overload breaker under heavy shaft torque).

---

## Generator Voltage Regulation & Separately-Excited AC Output Control

### 1. Voltage Regulation of a Shunt-Wound DC Generator
Just as with electronic DC power supplies (Key Topic 18, `3-18B3`), **the expression "voltage regulation" as it applies to a shunt-wound DC generator operating at a constant speed/frequency refers to voltage fluctuations from load to no-load** {{< q "3-62I3" >}}—specifically $\frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$.

### 2. Controlling Output Voltage of a Separately-Excited AC Generator
A shipboard diesel AC generator (alternator) spins at a fixed constant RPM so its AC line frequency stays locked precisely at $60\text{ Hz}$ (or $400\text{ Hz}$ in aviation). If you cannot speed up or slow down the engine without ruining line frequency, how does the automatic voltage regulator (AVR) hold output voltage steady at $120\text{ V}$ or $440\text{ V}$ as ship loads turn on and off?

By adjusting the strength of the rotating electromagnet's DC **field current**! More DC field current produces stronger magnetic flux cutting the stator coils $\implies$ higher AC output voltage; less DC field current $\implies$ lower AC output voltage.

In other words, holding shaft speed fixed lets the operator or AVR regulate a separately-excited alternator's output level simply by varying its DC **field current** {{< q "3-62I6" >}}.

---

## Motor Line Current Calculations (Horsepower, Efficiency, and Power Factor)

Remember from Key Topic 13 (`3-13B3`): **$1\text{ Horsepower (HP)} = 746\text{ Watts}$** of useful *mechanical output power* at the shaft. Because real motors lose some energy as copper/core heat and bearing friction (**efficiency, $\eta < 1.0$**), the electrical real input power drawn from the line is always *larger* than the shaft output power:

$$P_{\text{in (Watts)}} = \frac{\text{HP} \times 746}{\eta}$$

Then solve for line current:
- **DC Motor (no power factor, $\text{PF} = 1$):**
  $$I_{\text{DC}} = \frac{P_{\text{in}}}{E} = \frac{\text{HP} \times 746}{\eta \times E}$$
- **Single-Phase AC Motor (with lagging Power Factor $\text{PF} = \cos\theta$):**
  Because $P_{\text{in}} = E \times I \times \text{PF}$, divide by *both* voltage AND power factor!
  $$I_{\text{AC}} = \frac{P_{\text{in}}}{E \times \text{PF}} = \frac{\text{HP} \times 746}{\eta \times E \times \text{PF}}$$

### Worked Exam Motor Current Problems

1. **7-HP AC Motor on 120 V, PF = 0.8, 95% Efficient (`3-62I4`):**
   - Useful mechanical shaft power: $P_{\text{out}} = 7 \times 746\text{ W} = 5{,}222\text{ W}$
   - Real electrical input power (accounting for 95% efficiency):
     $$P_{\text{in}} = \frac{5{,}222\text{ W}}{0.95} = 5{,}496.8\text{ W}$$
   - AC line current (accounting for 120 V and 0.8 power factor):
     $$I = \frac{5{,}496.8\text{ W}}{120\text{ V} \times 0.8} = \frac{5{,}496.8}{96} = 57.26\text{ A} \approx \mathbf{57.2\text{ amps}}$$ {{< q "3-62I4" >}}

2. **3-HP, 100 V DC Motor at 85% Efficiency (`3-62I5`):**
   - Useful mechanical shaft power: $P_{\text{out}} = 3 \times 746\text{ W} = 2{,}238\text{ W}$
   - Electrical DC input power (accounting for 85% efficiency):
     $$P_{\text{in}} = \frac{2{,}238\text{ W}}{0.85} = 2{,}632.9\text{ W}$$
   - DC line current:
     $$I = \frac{2{,}632.9\text{ W}}{100\text{ V}} = 26.329\text{ A} \approx \mathbf{26.300\text{ amps}}$$ {{< q "3-62I5" >}}
   *(Note: Classic FCC pool rounding of `26.3` is printed as `26.300 amps`—easily distinguished from the other choices `8.545`, `20.345`, and `25.000 amps`!)*

{{< diagram src="diagrams/e3-kt62/dc-motors-ac-gen-and-hp-math.svg" caption="Series and shunt DC motor runaway physics, separately-excited AC alternator field current control, and AC/DC horsepower current math (3-62I1–3-62I6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Divide (Never Multiply!) by Efficiency and Power Factor (`3-62I4`, `3-62I5`):** Because inefficiency and low power factor force a motor to draw *MORE* current from the wall to deliver its rated shaft horsepower, both $\eta$ and $\text{PF}$ go in the **denominator**! (Multiplying instead of dividing in `3-62I5` lands right near distractor `20.345 amps`!)
- **Open Shunt Field = SPEEDS UP, Not Stops (`3-62I2`):** Opening a shunt motor's field winding collapses magnetic flux $\Phi$ in the denominator of speed, making the motor **speed up** dangerously!
- **Field Current Controls AC Alternator Output (`3-62I6`):** Do not pick "the exciter" when the more direct physical answer **"the amount of field current"** is offered!

{{< pool-quiz >}}
