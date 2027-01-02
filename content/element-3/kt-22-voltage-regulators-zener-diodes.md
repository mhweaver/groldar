---
title: "Voltage Regulators, Zener Diodes"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 22
weight: 22
status: "fact-checked"
summary: "Zener diodes as stable voltage references, linear series-pass and three-terminal IC regulators, and high-efficiency PWM switching regulators."
questions:
  - "3-22C1"
  - "3-22C2"
  - "3-22C3"
  - "3-22C4"
  - "3-22C5"
  - "3-22C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 22 — 3-22C1 through 3-22C6)"
  - "Original engineering synthesis (public-domain power-supply regulation & Zener diode engineering)"
---

An unregulated rectifier-and-capacitor supply sags whenever a marine HF transmitter hits voice peaks and rises when a vessel's alternator speeds up or shore power fluctuates. Frequency synthesizers, oscillators, microprocessors, and RF bias networks require steady supply rails, because even slight ripple on a VCO rail modulates hum onto the transmitted carrier. **Electronic voltage regulators** hold DC output steady against both **line variations** (input supply changes) and **load variations** (current demand swings), using **Zener diodes** as voltage references inside **linear**, **three-terminal IC**, and **switching** architectures.

## Zener Diodes as Stable Voltage References

A standard rectifier [diode]({{< relref "/element-3/kt-24-diodes.md" >}}) fails if forced far past its reverse breakdown voltage. A **Zener diode**, by contrast, is specially doped to break down sharply and nondestructively in reverse bias at a tightly controlled **Zener voltage ($V_Z$)**—maintaining a nearly constant voltage across its terminals even as reverse current varies over a wide operating range.

Because of this flat reverse-breakdown voltage plateau:
- **A Zener diode** is usually used as a stable reference voltage in a linear voltage regulator {{< q "3-22C3" >}}.
- More broadly, in a regulated power supply, a Zener diode is the component most commonly used to establish a reference voltage {{< q "3-22C4" >}}.

Commercial Zener diodes are available across a broad range of voltage ratings from **2.4 volts to 200 volts and above** {{< q "3-22C6" >}}. Below roughly $5.6\text{ V}$, breakdown is dominated by the quantum **Zener effect** (which has a slight negative temperature coefficient); above $5.6\text{ V}$, it is dominated by the **avalanche effect** (which has a slight positive temperature coefficient). Near $5.1\text{ V}$–$5.6\text{ V}$, the two effects nearly cancel, yielding particularly temperature-stable references. *(Sizing the series dropping resistor for a shunt Zener clamp is worked in [Ohm's Law-2]({{< relref "/element-3/kt-10-ohms-law-2.md" >}}) and [Calculations]({{< relref "/element-3/kt-18-calculations.md" >}}).)*

## Linear Regulators and Three-Terminal IC Regulators

### How a Linear Regulator Works
Consider placing an electronically controlled variable resistor (a **series pass transistor**) in line between an unregulated DC input (say 18 V) and a regulated 12 V output. A sensing divider continuously monitors the output voltage and compares it inside an **error amplifier** against a steady **Zener reference voltage**. If the load draws more current and the output begins to dip, the error amplifier drives the pass transistor slightly harder (lower resistance) to restore 12.00 V; if the input voltage climbs, it throttles the pass transistor back.

In concise technical terms, a **linear electronic voltage regulator** continuously varies the conduction of its control element in direct proportion to either the supply line voltage or the output load current {{< q "3-22C1" >}}.

* **Strengths:** Very low output ripple, negligible RF switching noise or EMI (making linear regulators well suited for quiet receiver VFOs, PLLs, and low-noise audio stages), and simple design.
* **Drawback:** Lower efficiency—excess voltage dropped across the pass element dissipates as waste heat, $P_{\text{heat}} = (V_{\text{in}} - V_{\text{out}}) \times I_{\text{load}}$. Dropping 18 V to 12 V at 10 A wastes 60 watts as heat, requiring large heatsinks.

### Inside a Three-Terminal Voltage Regulator IC
Integrated circuits such as the **LM7805** (+5 V), **LM7812** (+12 V), **LM7912** (-12 V), and adjustable **LM317** package an entire closed-loop linear regulator into a 3-pin housing (`IN`, `GND/ADJ`, `OUT`). Despite having only three external pins, a **three-terminal regulator** internally contains a voltage reference, error amplifier, sensing resistors and transistors, and a pass element {{< q "3-22C5" >}}, along with built-in thermal shutdown and short-circuit current limiting.

## Switching Electronic Voltage Regulators (SMPS)

When powering a 100-watt transceiver at 13.8 V / 25 A—or running avionics off a 28 V aircraft bus where weight and heat matter—linear regulators become bulky and hot. **Switching regulators** (buck, boost, or buck-boost converters) solve this by changing how the control device operates.

Instead of operating a pass transistor partly on like a heat-dissipating resistor, a **switching regulator** switches its control device fully on and fully off at high speed, varying the **on/off duty cycle** in proportion to line or load changes {{< q "3-22C2" >}} (Pulse-Width Modulation, or PWM, typically running from 50 kHz to several MHz).

Switching regulators routinely achieve 80%–95% efficiency for two reasons:
- When the transistor switch is **fully off**, current is zero, so $P = V \times 0 = 0\text{ W}$ heat.
- When the transistor switch is **fully on (saturated)**, the voltage drop across it is near zero, so $P \approx 0 \times I = 0\text{ W}$ heat.

An output **inductor-capacitor (LC) low-pass filter** and catch (freewheeling) diode average the high-frequency rectangular pulses into smooth DC. When load current rises or input voltage drops, the feedback loop widens the on **duty cycle** to deliver more energy per cycle into the LC filter.

| Feature | Linear Voltage Regulator | Switching Voltage Regulator |
| :--- | :--- | :--- |
| **Control Element Behavior** | Conduction varied **continuously in proportion** to line/load | Switched **hard on/off**; **duty cycle** varied with line/load |
| **Efficiency** | Low to moderate (scales with $V_{\text{out}}/V_{\text{in}}$; e.g., ~67% at 18 V → 12 V); excess power burned as heat | High (80%–95%); compact, cool, lightweight |
| **RF Noise / EMI** | Ultra-quiet (ideal for RF oscillators & receiver front ends) | Generates high-frequency switching harmonics (requires RF filtering/shielding) |

{{< diagram src="diagrams/e3-kt22/linear-vs-switching-regulator.svg" caption="Comparison of a three-terminal linear IC regulator with internal Zener reference, error amp, sensing resistors, and pass element (3-22C1, 3-22C3–3-22C6) vs. a PWM buck switching regulator (3-22C2)." >}}

## Quick Exam Checkpoints

- **Linear vs. switching control:** A **linear** regulator varies control-element conduction continuously in proportion to line or load {{< q "3-22C1" >}}; a **switching** regulator switches the control device on or off with duty cycle proportional to line or load {{< q "3-22C2" >}}.
- **Zener reference role and range:** A Zener diode provides the stable reference voltage in regulated supplies and linear regulators {{< q "3-22C3" >}} {{< q "3-22C4" >}}, and is manufactured in ratings from **2.4 volts to 200 volts and above** {{< q "3-22C6" >}}.
- **Three-terminal regulator internals:** Three pins (`IN`, `GND`, `OUT`) do *not* mean three output voltages; the IC houses a complete **voltage reference, error amplifier, sensing resistors and transistors, and a pass element** {{< q "3-22C5" >}}.

{{< pool-quiz >}}
