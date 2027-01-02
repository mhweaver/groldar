---
title: "Motors & Generators"
element: 3
subelement: "I"
subelement_title: "Power Sources"
key_topic: 62
weight: 62
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 1 — Introduction to Matter, Energy, and Direct Current (NAVEDTRA 14173)"
  - "U.S. Navy NEETS Module 5 — Introduction to Generators and Motors (NAVEDTRA 14177)"

---

Commercial vessels and shore stations depend on rotating electrical machinery—DC radar scanner drive motors, cooling blowers, shunt-wound DC battery-charging dynamos, and diesel-driven shipboard AC generators. Governing all of these machines are the magnetic-flux and counter-EMF principles from [Magnetism]({{< relref "/element-3/kt-02-magnetism.md" >}}), which dictate DC motor speed stability, AC alternator voltage control, generator voltage regulation, and horsepower-to-current conversions.

## DC Motor Speed Physics: Why Weakening the Magnetic Field Makes a Motor Race

Every spinning DC motor simultaneously acts like a generator inside its own windings, generating an opposing **counter-EMF ($E_{\text{back}}$)** proportional to both **magnetic field flux ($\Phi$)** and **rotational speed ($\omega$)**:

$$E_{\text{back}} \propto \Phi \times \text{Speed} \implies \text{Speed} \propto \frac{E_{\text{back}}}{\Phi}$$

Because magnetic field flux $\Phi$ sits in the denominator of the speed equation, weakening the magnetic field forces the armature to spin *faster* to generate enough counter-EMF to oppose the applied DC supply voltage. That single relationship explains two critical DC motor hazards.

### 1. Removing the Mechanical Load From a Series DC Motor
In a **series-wound DC motor**, the field coil is wired directly in series with the armature, so heavy mechanical loads draw high current and produce high starting torque suitable for winches and starters. Suppose a drive belt snaps or someone uncouples the mechanical load while the series motor is energized:
- With no load, armature current drops sharply.
- Because the field is in series, field current and magnetic flux ($\Phi$) drop right along with it.
- With $\Phi$ collapsing toward zero, the motor accelerates rapidly in an attempt to restore counter-EMF, until centrifugal forces tear the rotor windings and commutator apart.

Consequently, removing the mechanical load from an operating series DC motor causes it to accelerate until it falls apart {{< q "3-62I1" >}}. Series DC motors should always be coupled positively via gears or a solid shaft rather than a belt that can slip or break.

### 2. Opening the Field Circuit of a Shunt DC Motor
In a **shunt-wound DC motor**, the high-resistance field winding is wired in parallel (shunt) across the DC supply, providing steady flux $\Phi$ and nearly constant speed from no-load to full-load. If a broken wire or corroded brush opens that shunt field while the motor is running under load:
- Field flux $\Phi$ collapses down to tiny residual core magnetism.
- Dividing by that tiny residual $\Phi$ drives armature current upward and causes the motor to overspeed dramatically.

As a result, opening the shunt field of a loaded shunt motor causes it to **speed up** {{< q "3-62I2" >}}—racing toward runaway speed if lightly loaded, or tripping its overload protection under heavy shaft torque.

## Generator Voltage Regulation & Separately-Excited AC Output Control

### 1. Voltage Regulation of a Shunt-Wound DC Generator
Just as with the electronic power-supply regulation formula in [Calculations]({{< relref "/element-3/kt-18-calculations.md" >}}), **voltage regulation** for a shunt-wound DC generator operating at constant rotational speed describes voltage fluctuations from load to no-load {{< q "3-62I3" >}}, expressed as $\frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$. *(DC generators have no output frequency; the phrase "constant frequency" occasionally appearing in legacy question text simply means constant prime-mover speed.)*

### 2. Controlling Output Voltage of a Separately-Excited AC Generator
A shipboard diesel AC generator (alternator) turns at a fixed RPM so its line frequency stays locked at $60\text{ Hz}$ (or $400\text{ Hz}$ in aviation). Because engine speed cannot be altered without shifting line frequency, the automatic voltage regulator (AVR) holds output voltage steady at $120\text{ V}$ or $440\text{ V}$ as loads change by varying the DC **field current** feeding the rotating electromagnet.

Just as mutual induction in [Transformers]({{< relref "/element-3/kt-21-transformers.md" >}}) depends on magnetic flux linking windings, stronger DC field current produces greater magnetic flux cutting the stator coils and raises AC output voltage, while lower field current reduces it. At constant shaft speed, the output of a separately-excited AC generator is therefore controlled by the amount of **field current** {{< q "3-62I6" >}}.

## Motor Line Current Calculations (Horsepower, Efficiency, and Power Factor)

As established in [Power Relationships]({{< relref "/element-3/kt-13-power-relationships.md" >}}), **$1\text{ Horsepower (HP)} = 746\text{ Watts}$** of useful *mechanical output power* at the shaft. Because real motors lose energy as winding heat, core losses, and bearing friction (**efficiency $\eta < 1.0$**), the electrical input power drawn from the line is always larger than the shaft output power:

$$P_{\text{in (Watts)}} = \frac{\text{HP} \times 746}{\eta}$$

From input power, solve for line current:
- **DC Motor (unity power factor, $\text{PF} = 1$):**
  $$I_{\text{DC}} = \frac{P_{\text{in}}}{E} = \frac{\text{HP} \times 746}{\eta \times E}$$
- **Single-Phase AC Motor (with lagging Power Factor $\text{PF} = \cos\theta$):**
  Because $P_{\text{in}} = E \times I \times \text{PF}$, divide by *both* voltage and power factor:
  $$I_{\text{AC}} = \frac{P_{\text{in}}}{E \times \text{PF}} = \frac{\text{HP} \times 746}{\eta \times E \times \text{PF}}$$

### Worked Motor Current Examples

1. **7-HP AC Motor on 120 V, PF = 0.8, 95% Efficient:**
   - Useful mechanical shaft power: $P_{\text{out}} = 7 \times 746\text{ W} = 5{,}222\text{ W}$
   - Real electrical input power (accounting for 95% efficiency):
     $$P_{\text{in}} = \frac{5{,}222\text{ W}}{0.95} = 5{,}496.8\text{ W}$$
   - AC line current (accounting for 120 V and 0.8 power factor):
     $$I = \frac{5{,}496.8\text{ W}}{120\text{ V} \times 0.8} = \frac{5{,}496.8}{96} = 57.26\text{ A} \approx \mathbf{57.3\text{ amps}}$$ {{< q "3-62I4" >}}
   *(Note: Truncating rather than rounding yields `57.2 amps`, which appears in the FCC pool key.)*

2. **3-HP, 100 V DC Motor at 85% Efficiency:**
   - Useful mechanical shaft power: $P_{\text{out}} = 3 \times 746\text{ W} = 2{,}238\text{ W}$
   - Electrical DC input power (accounting for 85% efficiency):
     $$P_{\text{in}} = \frac{2{,}238\text{ W}}{0.85} = 2{,}632.9\text{ W}$$
   - DC line current:
     $$I = \frac{2{,}632.9\text{ W}}{100\text{ V}} = 26.329\text{ A} \approx \mathbf{26.3\text{ amps}}$$ {{< q "3-62I5" >}}
   *(Note: Trailing zeros after a decimal point are significant, so the pool's `26.300 amps` format pads `26.3 A` to three decimal places—five significant figures.)*

{{< diagram src="diagrams/e3-kt62/dc-motors-ac-gen-and-hp-math.svg" caption="Series and shunt DC motor runaway physics, separately-excited AC alternator field current control, and AC/DC horsepower current math (3-62I1–3-62I6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Unloaded series DC motor | Field flux collapses → accelerates until it falls apart | {{< q "3-62I1" >}} |
| Open shunt DC motor field | Residual flux drops → motor speeds up | {{< q "3-62I2" >}} |
| Shunt generator regulation | Voltage fluctuation between full load and no load | {{< q "3-62I3" >}} |
| AC motor line current | Divide $(\text{HP} \times 746)$ by $(\eta \times E \times \text{PF})$ → $\approx 57.3\text{ A}$ *(pool: `57.2 A`)* | {{< q "3-62I4" >}} |
| DC motor line current | Divide $(\text{HP} \times 746)$ by $(\eta \times E)$ → $\approx 26.3\text{ A}$ | {{< q "3-62I5" >}} |
| AC alternator output control | Vary DC field current at constant shaft speed | {{< q "3-62I6" >}} |

{{< pool-quiz >}}
