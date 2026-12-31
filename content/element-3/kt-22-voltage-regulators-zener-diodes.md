---
title: "Voltage Regulators, Zener Diodes"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 22
weight: 22
status: "draft"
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

## Overview & Commercial Radio Context

An unregulated rectifier-and-capacitor power supply sags whenever a marine HF radio transmits on voice peaks and rises when the vessel's alternator revs up or shore power fluctuates. Precision oscillators, frequency synthesizers, microprocessors, and RF amplifier bias networks cannot tolerate drifting supply rails—even a tiny voltage ripple on a VCO supply rail introduces unwanted FM hum right onto your transmitted carrier! **Electronic voltage regulators** lock DC output voltages rock-steady against both **line variations** (input supply changes) and **load variations** (current demand swings). This Key Topic contrasts **linear** vs. **switching** regulators, opens the lid on **three-terminal IC regulators** (like the classic 78xx/79xx and LM317 families), and explains why the **Zener diode** serves as the universal voltage reference.

---

## Zener Diodes as Stable Voltage References

A standard rectifier diode fails catastrophically if reverse-biased past its breakdown voltage. A **Zener diode**, however, is specially doped during fabrication to break down sharply, nondestructively, and reversely at a tightly controlled **Zener voltage ($V_Z$)**—maintaining a nearly constant voltage across its terminals even as reverse current swings over a wide operating range.

Because of this flat reverse-breakdown voltage plateau:
- **A Zener diode is usually used as a stable reference voltage in a linear voltage regulator** {{< q "3-22C3" >}}.
- More broadly, **in a regulated power supply, a Zener diode is the component most likely used to establish a reference voltage** {{< q "3-22C4" >}}.

In commercial electronics catalogs, **Zener diodes are available across a broad range of voltage ratings from 2.4 volts to 200 volts and above** {{< q "3-22C6" >}}. *(Physics side note: Below about $5.6\text{ V}$, breakdown is dominated by the quantum **Zener effect**, which has a slight negative temperature coefficient; above $5.6\text{ V}$, breakdown is dominated by the **avalanche effect**, which has a slight positive temperature coefficient. Around $5.6\text{ V}$–$6.2\text{ V}$, the two effects nearly cancel—making ~5.6 V–6.2 V Zeners exceptionally temperature-stable references!)*

---

## Linear Regulators and Three-Terminal IC Regulators

### How a Linear Regulator Works
Imagine placing an electronically controlled variable resistor (a **series pass transistor**) in line between an unregulated DC input (say 18 V) and a regulated 12 V output. A sensing divider continuously monitors the output voltage and compares it inside an **error amplifier** against a rock-steady **Zener reference voltage**. If the load draws more current and the output starts to dip by even a millivolt, the error amplifier smoothly drives the pass transistor slightly harder (lower resistance) to restore 12.00 V; if the input voltage climbs, it smoothly throttles the pass transistor back.

In concise technical terms, a **linear electronic voltage regulator** continuously adjusts the conduction of its series control element in direct proportion to either the supply line voltage or the output load current {{< q "3-22C1" >}}.

* **Strengths:** Exceptionally low output ripple, practically **zero RF switching hash/EMI** (making linear regulators favorites for quiet receiver VFOs, PLLs, and low-noise audio stages), and simple design.
* **Drawback:** Lower efficiency—excess voltage dropped across the pass element turns straight into waste heat: $P_{\text{heat}} = (V_{\text{in}} - V_{\text{out}}) \times I_{\text{load}}$. Dropping 18 V to 12 V at 10 A wastes 60 watts as heat, requiring bulky aluminum heatsinks.

### Inside a Three-Terminal Voltage Regulator IC
Classic integrated circuits such as the **LM7805** (+5 V), **LM7812** (+12 V), **LM7912** (-12 V), and adjustable **LM317** pack an entire closed-loop linear regulator into a single 3-pin package (`IN`, `GND/ADJ`, `OUT`). Despite having only three external pins, **a three-terminal regulator internally contains a voltage reference, error amplifier, sensing resistors and transistors, and a pass element** {{< q "3-22C5" >}}—along with built-in thermal shutdown and short-circuit current limiting!

---

## Switching Electronic Voltage Regulators (SMPS)

When powering a 100-watt transceiver at 13.8 V / 25 A—or running avionics off a 28 V aircraft bus where every ounce of weight and every watt of heat matters—linear regulators become too heavy and hot. Enter the **switching regulator** (buck, boost, or buck-boost converter).

Instead of operating a pass transistor halfway on like a heat-wasting variable resistor, a **switching regulator** drives its control device fully ON and fully OFF at high speed, adjusting the **ON/OFF duty cycle** to track changing line voltage or load demand {{< q "3-22C2" >}} (Pulse-Width Modulation, or PWM, typically running at 50 kHz to several MHz).

Why is a switching regulator so efficient (often 85%–95%)?
- When the transistor switch is **fully OFF**: current is zero $\implies P = V \times 0 = 0\text{ W}$ heat.
- When the transistor switch is **fully ON (saturated)**: voltage drop across it is near zero $\implies P = 0 \times I \approx 0\text{ W}$ heat.
- An output **inductor-capacitor (LC) low-pass filter** and catch (flyback) diode average the high-frequency rectangular pulses into smooth DC. If load current rises or input voltage drops, the feedback loop widens the ON **duty cycle** to pump more energy per cycle into the LC filter.

| Feature | Linear Voltage Regulator | Switching Voltage Regulator |
| :--- | :--- | :--- |
| **Control Element Behavior** | Conduction varied **continuously in proportion** to line/load (`3-22C1`) | Switched **hard ON/OFF**; **duty cycle** varied with line/load (`3-22C2`) |
| **Efficiency** | Low to moderate (30%–65%); excess power burned as heat | High (80%–95%); compact, cool, lightweight |
| **RF Noise / EMI** | Ultra-quiet (ideal for RF oscillators & receiver front ends) | Generates high-frequency switching harmonics (needs good RF filtering/shielding) |

{{< diagram src="diagrams/e3-kt22/linear-vs-switching-regulator.svg" caption="Comparison of a three-terminal linear IC regulator with internal Zener reference, error amp, sensing resistors, and pass element (3-22C1, 3-22C3–3-22C6) vs. a PWM buck switching regulator (3-22C2)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Linear vs. Switching Exact Definitions (`3-22C1`, `3-22C2`):** Look for the two distinguishing phrases:
  - **Linear:** *"conduction of a control element is varied in direct proportion"* (`3-22C1`).
  - **Switching:** *"switches the control device on or off, with the duty cycle proportional"* (`3-22C2`).
- **Three-Terminal Regulator Trap (`3-22C5`):** "Three-terminal" means 3 physical pins (`IN`, `GND`, `OUT`)—it does **NOT** mean "supplies three voltages"! It houses the complete regulator loop (**voltage reference, error amplifier, sensing resistors/transistors, and pass element**).
- **Zener Voltage Range (`3-22C6`):** Remember **2.4 volts to 200 volts and above** (not 1.2–7 V or 3–2000 V).

{{< pool-quiz >}}
