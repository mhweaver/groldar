---
title: "Semi-conductors"
element: 3
subelement: "A"
subelement_title: "Principles"
key_topic: 5
weight: 5
status: "fact-checked"
summary: "Diode PIV and junction-temperature forward-current limits, Zener MOSFET gate protection, N/P-channel JFETs, BJT configurations, and FET vs. BJT input impedance."
questions:
  - "3-5A1"
  - "3-5A2"
  - "3-5A3"
  - "3-5A4"
  - "3-5A5"
  - "3-5A6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement A, Key Topic 5 — 3-5A1 through 3-5A6)"
  - "U.S. Navy NEETS Module 7: Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179), Diodes, BJTs & FETs"
---

Sitting between metallic conductors and [dielectric insulators]({{< relref "/element-3/kt-03-materials.md" >}}), doped semiconductor junctions enable commercial communications equipment—from marine VHF handsets and aviation transceivers to switching power supplies and RF amplifiers—to rectify, regulate, switch, and amplify signals. Troubleshooting those circuits requires reading diode ratings accurately, understanding why bipolar junction transistors (BJTs) load stages differently than field-effect transistors (FETs), and protecting sensitive MOSFET gates from static discharge.

## Junction Diodes: Ratings and Thermal Limits

A standard P-N junction [diode]({{< relref "/element-3/kt-24-diodes.md" >}}) acts as a one-way electrical valve: when forward-biased (anode positive relative to cathode by roughly $0.7\text{ V}$ for silicon, or $0.3\text{ V}$ for germanium), it conducts readily; when reverse-biased, it blocks current flow.

When selecting a replacement rectifier or general-purpose diode from a datasheet or parts bin, the two most commonly used specifications are **maximum forward current** and **PIV (peak inverse voltage)** {{< q "3-5A1" >}}:
- **Maximum Forward Current ($I_{F(\max)}$):** The highest continuous (or average rectified) forward current the diode can safely carry without overheating. For example, a 1N4007 rectifier is rated for 1 A average forward current.
- **Peak Inverse Voltage (PIV, also called PRV — Peak Reverse Voltage):** The maximum reverse-bias voltage the diode can withstand before suffering reverse avalanche breakdown and shorting out. In a half-wave rectifier with a capacitor input filter, the diode can experience up to *twice* the peak AC transformer voltage ($2 \times V_{\text{peak}}$) during the reverse half-cycle, so technicians always choose a PIV rating with generous safety margin.

What physically sets the upper ceiling on forward current? Even when conducting smoothly, a silicon diode drops roughly $0.7\text{ V}$ to $1.0\text{ V}$ across its junction, dissipating heat equal to $P = V_F \times I_F$. As current increases, internal heat builds up inside the microscopic silicon die. If the silicon gets too hot (typically above $150^\circ\text{C}$–$175^\circ\text{C}$), thermal runaway destroys the crystal structure of the P-N junction. It is **junction temperature** that limits a diode's maximum forward current {{< q "3-5A2" >}}. That is why high-current diodes are mounted in heavy metal stud packages bolted to finned aluminum heatsinks—removing heat lowers the junction temperature and allows higher forward current.

## Field-Effect Transistors: JFETs, MOSFETs, and Gate Protection

Transistors fall into two major architectural families: **Bipolar Junction Transistors (BJTs)** and **Field-Effect Transistors (FETs)**.

### JFET Basic Types
A **Junction Field-Effect Transistor (JFET)** controls current flowing through a solid semiconductor channel (from Source to Drain) by varying the reverse-bias voltage applied to a surrounding P-N junction called the Gate. As reverse bias widens the depletion region, it pinches the channel narrower and restricts drain current—giving JFETs natural *depletion-mode* operation (conducting with zero gate-to-source voltage). Depending on whether that conducting channel is doped with donor impurities (N-type, majority electron carriers) or acceptor impurities (P-type, majority hole carriers), the two basic JFET types are **N-channel and P-channel** {{< q "3-5A4" >}}. An N-channel JFET takes a *negative* gate-to-source voltage ($V_{GS}$) to choke off electron flow, whereas a P-channel JFET uses a *positive* $V_{GS}$ to pinch off hole flow.

### MOSFET Gate Fragility and Built-In Zener Protection
A **MOSFET** (Metal-Oxide-Semiconductor Field-Effect Transistor) takes input isolation even further by separating the metal/polysilicon gate electrode from the semiconductor channel with a microscopically thin layer of silicon dioxide ($\text{SiO}_2$) glass insulation. That insulating oxide gives MOSFETs extraordinarily high DC input resistance (often $10^{12}\ \Omega$ or more), which means even a tiny static charge transferred from a technician's fingertip—invisible and unfelt at just 50 to 100 volts—has nowhere to leak away and can instantly punch a microscopic hole straight through the gate oxide, permanently ruining the transistor.

To defend against this vulnerability, many discrete RF and switching MOSFETs include a built-in **Zener diode** across the gate to guard against static charges and excessive voltages {{< q "3-5A3" >}} (often wired as back-to-back integrated Zeners between gate and source). Under normal operating signal voltages, the Zener stays non-conductive and invisible to the circuit; if an electrostatic discharge (ESD) spike or voltage transient hits the gate, the Zener breaks down cleanly and shunts the excess voltage safely to the source before the oxide ruptures. Even with internal gate-protection Zeners, technicians still use grounded ESD wrist straps and anti-static mats when handling MOSFET and CMOS parts.

{{< diagram src="diagrams/e3-kt05/diode-ratings-mosfet-gate.svg" caption="Figure 1. Left: Junction diode I–V curve highlighting maximum forward current (limited by junction temperature) and reverse PIV breakdown. Right: Internal back-to-back Zener diodes protecting a MOSFET gate oxide from ESD (3-5A1, 3-5A2, 3-5A3)." >}}

## FET vs. BJT Input Impedance and BJT Amplifier Topologies

### Input Impedance: FET vs. Bipolar Transistor
One of the most important practical differences between the two transistor families is how they are controlled—and how heavily they load the preceding circuit stage:
- A **Bipolar Junction Transistor (BJT)** is a *current-controlled* device. Its base-emitter junction must be forward-biased so a continuous base current can flow, presenting a relatively **low input impedance** (typically hundreds to a few thousand ohms).
- A **Field-Effect Transistor (FET)** is a *voltage-controlled* device. A JFET's gate junction is reverse-biased, and a MOSFET's gate is insulated by silicon dioxide, so practically zero gate current flows. Compared with a bipolar transistor, an FET offers **high input impedance**, whereas a BJT has **low input impedance** {{< q "3-5A6" >}}.

This high input impedance makes FETs ideal for RF receiver preamplifiers, tuned-circuit buffers (where low input impedance would heavily load and broaden an LC resonant tank), and high-impedance test probes.

### Comparing Common-Emitter, Common-Collector, and Common-Base Amplifiers
A bipolar transistor has three terminals (Base, Collector, Emitter), so it can be wired in three fundamental amplifier configurations depending on which terminal is common (AC-grounded) to both input and output:

| Configuration | Input → Output | Voltage Gain | Current Gain | Power Gain | Input Z / Output Z | Phase Inversion |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Common Emitter (CE)** | Base → Collector | **High** | **High** | **Highest** | Medium / Medium-High | Yes ($180^\circ$) |
| **Common Collector (CC / Emitter Follower)** | Base → Emitter | **< 1 (Unity)** | **Highest** | Moderate | **High** / **Low** | No ($0^\circ$) |
| **Common Base (CB)** | Emitter → Collector | **High** | **< 1** | Moderate | **Very Low** / **High** | No ($0^\circ$) |

Notice how this table resolves amplifier comparisons (further examined across biasing in [Transistors-2]({{< relref "/element-3/kt-26-transistors-2.md" >}}) and operating classes in [Amplifiers-1]({{< relref "/element-3/kt-51-amplifiers-1.md" >}})): because a common-collector (emitter-follower) stage has a voltage gain slightly less than 1 (trading voltage gain for impedance matching and high current gain), a **common-emitter stage** delivers higher voltage gain than a common-collector stage {{< q "3-5A5" >}}. The common-emitter configuration is the workhorse general-purpose amplifier in radio circuits precisely because it delivers *both* substantial voltage gain and substantial current gain, giving the highest overall power gain of the three configurations.

{{< diagram src="diagrams/e3-kt05/bjt-vs-fet-comparison.svg" caption="Figure 2. Top: Common-emitter vs. common-collector BJT gain comparison. Bottom: FET high input impedance vs. BJT low input impedance alongside N-channel and P-channel JFET symbols (3-5A4, 3-5A5, 3-5A6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Primary diode ratings | **Maximum forward current** and **PIV** (peak inverse voltage) | {{< q "3-5A1" >}} |
| Forward current limit | **Junction temperature** (excess heat destroys the P-N die) | {{< q "3-5A2" >}} |
| MOSFET gate ESD protection | Integrated **Zener diode** clamping gate-to-source spikes | {{< q "3-5A3" >}} |
| Basic JFET types | **N-channel** and **P-channel** (depletion-mode channels) | {{< q "3-5A4" >}} |
| Common-emitter advantage | Higher voltage gain than common-collector; highest power gain | {{< q "3-5A5" >}} |
| FET vs. BJT input impedance | **FET = high Z** (voltage-controlled); **BJT = low Z** (current-controlled) | {{< q "3-5A6" >}} |

{{< pool-quiz >}}
