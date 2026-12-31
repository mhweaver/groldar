---
title: "Power Supplies"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 18
weight: 18
status: "draft"
summary: "Modern RADAR switching power supplies, PWM duty-cycle response to load impedance, high efficiency vs. linear regulators, power MOSFET switching and gate punch-through, and resonant charging benefits."
questions:
  - "8-18B1"
  - "8-18B2"
  - "8-18B3"
  - "8-18B4"
  - "8-18B5"
  - "8-18B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain PWM switching power supplies, power MOSFETs, and resonant charging)"
---

## Overview & Shipboard Context

Subelement B finishes with the electrical backbone powering both the kilovolt modulator and the low-voltage digital/analog radar boards: **resonant HV charging** and **modern Pulse-Width-Modulated (PWM) switching power supplies** driven by **power MOSFETs**. Compared to bulky, heat-belching 60 Hz linear supplies, switching supplies pack high wattage into compact, cool-running marine radar chassis—provided technicians understand how PWM duty cycle responds to changing load impedance and how power MOSFETs behave and fail.

---

## Resonant Charging & Switching vs. Linear Supply Efficiency

### 1. Advantage of Resonant Charging (`8-18B1`)
As you saw in Key Topic 14 (`8-14B1`), inserting a resonant charging choke between the HV DC power supply and the PFN swings the PFN capacitor voltage up to nearly **twice** the DC supply voltage ($2 \times E_{\text{DC}}$)! That cuts the required power-supply transformer voltage, rectifier PIV ratings, and filter-capacitor voltage ratings cleanly in half—slashing weight, bulk, and cost! Therefore, **a key payoff of resonant charging is that it lowers the high-voltage power supply requirements** {{< q "8-18B1" >}}.

### 2. Why Modern RADARs Prefer Switching Over Linear Regulators (`8-18B5`)
In a linear voltage regulator, the series pass transistor acts like a variable resistor burning off all excess voltage drop as continuous waste heat (often only 35%–55% efficient). In a **switching regulator**, the pass transistor snaps completely ON (near-zero voltage drop) or completely OFF (zero current), minimizing heat loss and shrinking transformers to a fraction of 60 Hz size (typically 80%–95% efficient!). Therefore, **a major consideration for using a switching regulator power supply over a linear regulator is that the overall efficiency of a switching regulator is much higher than a linear power supply** {{< q "8-18B5" >}}.

---

## Fixed-Frequency PWM Control & Load-Impedance Response

### 1. Role of the Pulse-Width Modulator (`8-18B3`)
In a fixed-frequency switching power supply (running at say 20–100 kHz), the switching frequency stays locked constant while a closed-loop feedback controller widens or narrows the ON-time of each switch pulse. Formally, **inside a switching power supply, the pulse-width modulator adjusts the regulator switch's duty cycle to hold the output voltage steady** {{< q "8-18B3" >}}. *(Watch out for distractor B "vary the frequency" and distractor D "compare reference with sample"—the error amplifier compares voltages, whereas the **PWM** specifically **varies the duty cycle**!)*

### 2. What Makes PWM Pulse Width INCREASE? (`8-18B4`)
Think carefully through Ohm's Law ($I = V / Z_{\text{load}}$)!
- When **load impedance ($Z_{\text{load}}$) DECREASES**, the radar circuitry draws **MORE load current** (a heavier load!), trying to pull the regulated output voltage *down*!
- To pump more energy per cycle into the output filter inductor/capacitor and hold output voltage rock-steady, the PWM feedback loop immediately **INCREASES (widens) the ON pulse width**!
- Conversely, if load current *decreases*, output voltage *increases*, or input line voltage *increases*, the PWM *narrows* (decreases) the pulse width!

Accordingly, **inside a fixed-frequency switching power supply, a drop in load impedance drives the switching pulse width wider** {{< q "8-18B4" >}}.

---

## Power MOSFET Switches in Modern RADAR Switching Supplies

Modern switching power supplies almost universally use **power MOSFETs** (Metal-Oxide-Semiconductor Field-Effect Transistors) rather than bipolar transistors because MOSFETs switch faster, suffer no secondary breakdown/thermal runaway at high current, and require practically zero steady-state gate drive current:

1. **ON-State vs. OFF-State Equivalent Model (`8-18B2`):**
   - When turned fully **ON**, a power MOSFET's drain-to-source channel has no P-N junction voltage offset (unlike a BJT's $V_{CE(\text{sat})}$)—it behaves cleanly like a tiny **pure resistor** ($R_{DS(\text{on})}$, often milliohms!).
   - When turned fully **OFF**, its channel pinches completely open with near-infinite resistance, mimicking an open **mechanical relay**!
   - Therefore, **the characteristics of an FET used in a modern RADAR switching power supply compare as follows: "On" state compares to a pure resistor; "Off" state compares to a mechanical relay** {{< q "8-18B2" >}}.
2. **Input Impedance & Classic Failure Mode (`8-18B6`):**
   Because the MOSFET gate is separated from the channel by a microscopically thin insulating silicon-dioxide ($\text{SiO}_2$) layer, it presents an extraordinarily **high input impedance**—yet an excessive gate voltage transient or static discharge (ESD) can blast a microscopic short right through that thin oxide layer (**gate punch-through**)!
   - Therefore, **true characteristics of a power MOSFET used in a RADAR switching supply are: high input impedance; failure mode can be gate punch-through** {{< q "8-18B6" >}}. *(Note why Choice C fails: MOSFETs have a positive temperature coefficient of $R_{DS(\text{on})}$, making them naturally resistant to bipolar-style thermal runaway!)*

{{< diagram src="diagrams/e8-kt18/radar-switching-psu-and-mosfet.svg" caption="Fixed-frequency PWM switching power supply showing duty-cycle increase as load impedance decreases (8-18B3, 8-18B4, 8-18B5), power MOSFET ON/OFF equivalent states and gate punch-through (8-18B2, 8-18B6), and resonant HV charging advantage (8-18B1)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Load Impedance DOWN = Heavier Load = Wider Pulse (`8-18B4`):** Don't confuse *impedance* with *current*! Lower load impedance draws *more* current, forcing PWM pulse width to **increase**!
- **MOSFET Failure Mode (`8-18B6`):** **High input impedance** and **gate punch-through** (NOT thermal runaway—that's a classic BJT failure mode!).
- **FET Switching Analogy (`8-18B2`):** **"On" = pure resistor**; **"Off" = mechanical relay**.

{{< pool-quiz >}}
