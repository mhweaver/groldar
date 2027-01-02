---
title: "Power Supplies"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 26
weight: 26
status: "fact-checked"
summary: "Receiver switching power supplies: line isolation safety, buck converter math (89.1 V DC), MOSFET gate swing (>2 V), Fig. 8C10 pulsating DC, and Fig. 8C11 comparator trip points."
questions:
  - "8-26C1"
  - "8-26C2"
  - "8-26C3"
  - "8-26C4"
  - "8-26C5"
  - "8-26C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

Receiver and logic rails inside modern marine radars are powered by compact **off-line switching power supplies (SMPS)** that share the same PWM switching principles and MOSFET drive characteristics introduced for transmitter supplies in [Power Supplies]({{< relref "/element-8/kt-18-power-supplies.md" >}}). Troubleshooting these stages safely and accurately requires line-isolation awareness, buck-converter duty-cycle math, MOSFET gate-drive checks, and waveform analysis on official schematics **Fig. 8C10** and **Fig. 8C11**.

## Off-Line Isolation Safety, Buck Regulation, and MOSFET Gate Drive

### Line Isolation and Grounded Test Equipment
Unlike a traditional 60 Hz linear supply whose mains transformer isolates the entire rectifier from earth ground, an off-line switching supply rectifies the $120\text{ VAC}$ input directly into roughly $165\text{ V DC}$ on the primary side. Its primary-side common bus therefore sits at live AC potential relative to earth. Attaching the grounded reference clip of a bench oscilloscope to that primary common creates a direct short circuit through earth ground.

Before taking live measurements on a switching power supply, confirm its architecture and isolation scheme—as part of standard bench [safety]({{< relref "/element-8/kt-50-safety.md" >}})—because **if the supply lacks a line isolation transformer, grounded test equipment can destroy it** {{< q "8-26C1" >}}. Power the unit through an external AC isolation transformer or use an isolated differential probe whenever probing primary-side nodes.

### Buck Switching Regulator Output Voltage
In a constant-frequency step-down (**buck**) switching regulator, the average DC output voltage equals the raw DC input voltage multiplied by the switch's **duty cycle** ($D = t_{\text{ON}} / T$):

$$V_{\text{out}} = V_{\text{in}} \times D = V_{\text{in}} \times (t_{\text{ON}} \times f_{\text{sw}})$$

Consider a regulator supplied by $V_{\text{in}} = 165\text{ V DC}$ switching at $f_{\text{sw}} = 20\text{ kHz}$ with an ON time of $t_{\text{ON}} = 27\ \mu\text{s}$ into a $1\text{ A}$ load:
1. Switching period:
   $$T = \frac{1}{20{,}000\text{ Hz}} = 50\ \mu\text{s}$$
2. Duty cycle:
   $$D = \frac{27\ \mu\text{s}}{50\ \mu\text{s}} = 0.54 \quad (54\%)$$
3. Regulated DC output voltage:
   $$V_{\text{out}} = 165\text{ V DC} \times 0.54 = \mathbf{89.1\text{ volts DC}}$$ {{< q "8-26C2" >}}

### Power MOSFET Gate-Drive Voltage Swing
Power MOSFETs used in radar switching supplies require a gate-to-source voltage above their $2\text{–}4\text{ V}$ turn-on threshold ($V_{GS(\text{th})}$) and are typically driven to $10\text{–}15\text{ V}$ to keep on-state resistance low without overstressing the gate oxide. When probing the gate of a switching-supply power MOSFET with an oscilloscope, **the gate voltage steps from low to high by greater than 2 volts** {{< q "8-26C5" >}}, rather than remaining at a microvolt level or within a fixed $1\text{–}2\text{ V}$ swing.

{{< diagram src="diagrams/e8-kt26/buck-math-and-isolation.svg" caption="Buck converter duty-cycle math (165 V × 27/50 µs = 89.1 V DC, 8-26C2), line isolation transformer safety warning (8-26C1), and power MOSFET gate drive swing > 2 V (8-26C5)." >}}

## Analyzing Official Exam Schematics: Fig. 8C10 and Fig. 8C11

### Figure 8C10 — Switching Supply Secondary Rectifier and Choke Junction
In **Fig. 8C10**, the high-frequency step-down transformer (operating at $20\text{–}100\text{ kHz}$, well above the 60 Hz AC mains) drives dual rectifier diodes `CR6` and `CR7`, whose cathodes join at the input of series filter choke `L1`:
- *After* `L1` and the shunt filter capacitor, the output is smooth filtered DC.
- *Before* `L1`, at the junction of `CR6`, `CR7`, and `L1`, the inductor has not yet smoothed the switched pulses.

Probing from the junction of `CR6`, `CR7`, and `L1` to ground in **Fig. 8C10** therefore displays **pulsating DC at a frequency much higher than the AC line frequency** {{< q "8-26C3" >}}.

{{< diagram src="figures/element8/fig-8c10.png" caption="Official FCC Figure 8C10: Switching power supply output stage showing rectifiers CR6/CR7 feeding choke L1. The junction exhibits high-frequency pulsating DC well above the AC line frequency (8-26C3)." >}}

### Figure 8C11 — Inverting Hysteresis Comparator (Schmitt Trigger)
**Figure 8C11** shows an operational amplifier configured as an inverting **Schmitt-trigger comparator** (building on comparator principles from [Op-Amps]({{< relref "/element-3/kt-30-op-amps.md" >}})) with a sinusoidal input applied to the inverting (`-`) terminal and symmetric $\pm 4.5\text{ V}$ output saturation levels:
1. **Upper and lower trip points:** Positive feedback through the $5\text{ k}\Omega$ / $2\text{ k}\Omega$ resistive divider returns a fraction $\beta = \frac{2\text{ k}\Omega}{5\text{ k}\Omega + 2\text{ k}\Omega} = \frac{2}{7} \approx 0.2857$ of the $\pm 4.5\text{ V}$ output voltage to the non-inverting (`+`) reference input:
   $$\text{UTP / LTP} = \pm \left(4.5\text{ V} \times \frac{2}{7}\right) \approx \mathbf{\pm 1.2857\text{ volts}}$$
   With a nominal high output of $4.5\text{ V}$ in **Fig. 8C11**, **the upper trip point is $+1.285\text{ V}$ and the lower trip point is $-1.285\text{ V}$** (truncated to three decimal places in the exam pool) {{< q "8-26C6" >}}.
2. **Input-to-output phase relationship:** Because the sinusoid drives the *inverting* (`-`) input, the output stays low during the positive half-cycle and transitions high—producing the **leading rising edge** of the output waveform—only after the input crosses downward past the negative-going threshold, **$180^\circ$ after the positive-going zero crossing of the input waveform** {{< q "8-26C4" >}}.

{{< diagram src="figures/element8/fig-8c11.png" caption="Official FCC Figure 8C11: Hysteresis comparator (Schmitt trigger) with sinusoidal input and ±4.5 V output. Trip points are ±1.285 V (8-26C6) and the inverted output leading edge occurs 180° after the positive zero crossing (8-26C4)." >}}

## Quick Exam Checkpoints

- **Bench isolation safety:** Always verify whether a switching supply uses a **line isolation transformer** before making live measurements; grounded test equipment can destroy an unisolated supply {{< q "8-26C1" >}}.
- **Buck regulator math:** Multiply input voltage by duty cycle ($165\text{ V} \times 27\ \mu\text{s} / 50\ \mu\text{s} = \mathbf{89.1\text{ V DC}}$) {{< q "8-26C2" >}}; a step-down buck stage never outputs higher voltage than its input.
- **MOSFET gate drive:** Power MOSFET gate voltage steps from low to high by **greater than 2 volts** {{< q "8-26C5" >}}.
- **Fig. 8C10 waveform:** The junction of `CR6`, `CR7`, and `L1` sits ahead of the LC filter and shows **pulsating DC much higher than line frequency** {{< q "8-26C3" >}}.
- **Fig. 8C11 comparator:** The output leading edge occurs **$180^\circ$ after the positive zero crossing** {{< q "8-26C4" >}}, with trip points at **$+1.285\text{ V}$ and $-1.285\text{ V}$** {{< q "8-26C6" >}}.

{{< pool-quiz >}}
