---
title: "Power Supplies"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 18
weight: 18
status: "fact-checked"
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

Shipboard radar transmitters depend on two complementary power architectures: **resonant high-voltage charging** for the modulator and **Pulse-Width-Modulated (PWM) switching power supplies** driven by **power MOSFETs** for the supporting rails. Compared with bulky 60 Hz linear supplies, switching supplies deliver high wattage in a compact, cool-running chassis—provided technicians understand how PWM duty cycle responds to changing load impedance and how power MOSFETs operate and fail.

## Resonant Charging and Switching vs. Linear Supply Efficiency

### Advantage of Resonant Charging
As shown in [Pulse Forming Networks Modulation]({{< relref "/element-8/kt-14-pulse-forming-networks-modulation.md" >}}), placing a resonant charging choke between the high-voltage DC power supply and the PFN swings the PFN capacitor voltage up to nearly **twice** the DC supply voltage ($2 \times E_{\text{DC}}$). That voltage doubling cuts the required power-supply transformer voltage, rectifier PIV ratings, and filter-capacitor voltage ratings in half, reducing weight, size, and cost. Resonant charging therefore **lowers HV supply requirements** {{< q "8-18B1" >}}.

### Why Modern RADARs Prefer Switching Over Linear Regulators
The same push for smaller, cooler, lighter shipboard hardware explains why modern radars replace bulky 60 Hz linear supplies with high-frequency **switching regulators**. In a linear voltage regulator, the series pass transistor acts as a variable resistor that dissipates excess voltage drop as continuous heat (often only 35%–55% efficient). In a switching regulator, the pass transistor flips rapidly between full saturation (near-zero voltage drop) and full cutoff (zero current), minimizing heat loss and shrinking transformers to a fraction of 60 Hz size (typically 80%–95% efficient). Switching regulators are chosen over linear designs primarily for their higher **overall efficiency** {{< q "8-18B5" >}}.

## Fixed-Frequency PWM Control and Load-Impedance Response

### Role of the Pulse-Width Modulator
In a fixed-frequency switching power supply (running at roughly 20–100 kHz), the switching frequency stays constant while a closed-loop feedback controller widens or narrows the ON time of each switch pulse. Inside a switching power supply, the **pulse-width modulator** varies the **duty cycle** of the regulator switch to hold the output voltage steady {{< q "8-18B3" >}} (whereas the error amplifier compares the sampled output against a reference voltage).

### How Load Impedance Changes Affect PWM Pulse Width
By Ohm's Law ($I = V / Z_{\text{load}}$), when **load impedance ($Z_{\text{load}}$) decreases**, the radar circuitry draws **more load current** (a heavier load), tending to pull the regulated output voltage down. To deliver more energy per cycle into the output filter and hold output voltage steady, the PWM feedback loop immediately **increases** (widens) the ON pulse width. Conversely, lower load current, higher output voltage, or higher input line voltage causes the PWM to narrow the pulse width. Accordingly, inside a fixed-frequency switching power supply, a decrease in **load impedance** drives the switching pulse width to increase {{< q "8-18B4" >}}.

## Power MOSFET Switches in Modern RADAR Switching Supplies

Modern switching power supplies generally use **power MOSFETs** (Metal-Oxide-Semiconductor Field-Effect Transistors) rather than bipolar transistors because MOSFETs switch faster, avoid secondary-breakdown thermal runaway at high current, and require practically zero steady-state gate drive current:

1. **ON-state vs. OFF-state equivalent model:**
   - When turned fully ON, a power MOSFET's drain-to-source channel has no P-N junction voltage offset (unlike a BJT's $V_{CE(\text{sat})}$) and behaves like a low-value **pure resistor** ($R_{DS(\text{on})}$, often milliohms).
   - When turned fully OFF, the channel pinches open with near-infinite resistance, acting like an open **mechanical relay**.
   - An FET in a modern radar switching supply thus models as a **pure resistor** ON and a **mechanical relay** OFF {{< q "8-18B2" >}}.
2. **Input impedance and failure mode:**
   Because the MOSFET gate is separated from the channel by a thin insulating silicon-dioxide ($\text{SiO}_2$) layer, it presents very **high input impedance**; however, an excessive gate voltage transient or electrostatic discharge (ESD, whose handling precautions are covered in [Safety]({{< relref "/element-8/kt-50-safety.md" >}})) can rupture that thin oxide layer (**gate punch-through**) {{< q "8-18B6" >}} (unlike bipolar transistors, MOSFETs exhibit a positive temperature coefficient of $R_{DS(\text{on})}$ and resist thermal runaway).

{{< diagram src="diagrams/e8-kt18/radar-switching-psu-and-mosfet.svg" caption="Fixed-frequency PWM switching power supply showing duty-cycle increase as load impedance decreases (8-18B3, 8-18B4, 8-18B5), power MOSFET ON/OFF equivalent states and gate punch-through (8-18B2, 8-18B6), and resonant HV charging advantage (8-18B1)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Resonant charging advantage | Doubles PFN voltage, lowering **HV supply requirements** | {{< q "8-18B1" >}} |
| FET switching model | **Pure resistor** when ON; **mechanical relay** when OFF | {{< q "8-18B2" >}} |
| PWM regulator role | Varies switching **duty cycle** at fixed frequency | {{< q "8-18B3" >}} |
| Load impedance drop | Lower $Z_{\text{load}}$ increases current → pulse width **increases** | {{< q "8-18B4" >}} |
| Switching vs. linear supply | Chosen primarily for higher **overall efficiency** | {{< q "8-18B5" >}} |
| Power MOSFET traits | **High input impedance**; fails via **gate punch-through** | {{< q "8-18B6" >}} |

{{< pool-quiz >}}
