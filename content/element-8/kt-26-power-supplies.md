---
title: "Power Supplies"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 26
weight: 26
status: "draft"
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

## Overview & Shipboard Context

Servicing a modern radar's **off-line switching power supply (SMPS)** is one of the highest-stakes tasks on a marine electronics bench—one careless clip of a grounded oscilloscope probe onto a "hot" primary side blows up the power supply and vaporizes the probe tip in a shower of sparks! Key Topic 26 combines critical **line-isolation bench safety**, exact **buck-regulator duty-cycle voltage calculation**, **MOSFET gate-drive diagnostics**, and schematic analysis of two official FCC Element 8 circuits: **Fig. 8C10** (switching output rectifier/inductor) and **Fig. 8C11** (Schmitt-trigger hysteresis comparator).

---

## Off-Line Switching Supply Safety, Buck Math & MOSFET Gate Drive

### 1. The Grounded-Probe Blow-Up Hazard (`8-26C1`)
Unlike vintage linear power supplies whose heavy 60 Hz mains transformer immediately isolates the entire circuit from Earth ground, an **off-line switching power supply** rectifies the $120\text{ VAC}$ wall line *directly* into ~$165\text{ V DC}$ right at the primary input—meaning its primary-side "common" rail rides live at full AC line potential! Clip the earth-grounded alligator clip of a standard bench oscilloscope directly onto that hot primary common, and you create a dead short from AC Hot straight to Earth ground!

Therefore, **prior to making "power-on" measurements on a switching power supply, you must be familiar with the supply because if it does not use a line isolation transformer, you may destroy the supply with grounded test equipment** {{< q "8-26C1" >}}. *(Always power an off-line SMPS through an AC **isolation transformer**—or use a differential/isolated probe—before clipping an oscilloscope ground lead to its primary!)*

### 2. Buck Switching Regulator Output Voltage Calculation (`8-26C2`)
In a step-down (**buck**) constant-frequency switching regulator, the smoothed DC output voltage across the load equals the raw DC input voltage multiplied directly by the switch's **Duty Cycle** ($D = t_{\text{ON}} / T_{\text{period}}$):

$$V_{\text{out}} = V_{\text{in}} \times \text{Duty Cycle} = V_{\text{in}} \times (t_{\text{ON}} \times f_{\text{sw}})$$

**Worked Exam Problem (`8-26C2`):** Input voltage $V_{\text{in}} = 165\text{ V DC}$, switching frequency $f_{\text{sw}} = 20\text{ kHz}$, ON-time $t_{\text{ON}} = 27\ \mu\text{s}$ (supplying 1 A to the load):
1. Switching period:
   $$T = \frac{1}{20{,}000\text{ Hz}} = 50\ \mu\text{s}$$
2. Duty cycle:
   $$D = \frac{27\ \mu\text{s}}{50\ \mu\text{s}} = 0.54 \quad (54\%)$$
3. Regulated DC output voltage:
   $$V_{\text{out}} = 165\text{ V DC} \times 0.54 = \mathbf{89.1\text{ volts DC}}$$ {{< q "8-26C2" >}}

### 3. Power MOSFET Gate-Drive Voltage Swing (`8-26C5`)
Standard N-channel power MOSFETs used in switching power supplies have a gate-source turn-on threshold ($V_{GS(\text{th})}$) around $2\text{ to }4\text{ V}$ and are typically driven hard to $10\text{–}15\text{ V}$ to minimize $R_{DS(\text{on})}$ losses (without exceeding their $\pm 20\text{ V}$ gate-oxide breakdown limit!). Therefore, **when monitoring the gate voltage of a power MOSFET in a modern RADAR switching power supply, you expect to see the gate voltage change from "low" to "high" by greater than 2 volts** {{< q "8-26C5" >}}.

{{< diagram src="diagrams/e8-kt26/buck-math-and-isolation.svg" caption="Buck converter duty-cycle math (165 V × 27/50 µs = 89.1 V DC, 8-26C2), line isolation transformer safety warning (8-26C1), and power MOSFET gate drive swing > 2 V (8-26C5)." >}}

---

## Analyzing Official Exam Schematics: Fig. 8C10 and Fig. 8C11

### 1. Figure 8C10 — Switching Supply Secondary Rectifier & Choke Junction (`8-26C3`)
In **Fig. 8C10**, the high-frequency step-down switching transformer (running at ~20–100 kHz, *far* higher than 60 Hz AC line frequency!) drives dual fast-recovery rectifier diodes **`CR6`** and **`CR7`** whose cathodes meet right ahead of the series output filter inductor **`L1`** (followed by the output filter capacitor to ground).
- **After `L1` and the filter capacitor:** Clean, smooth **filtered DC**.
- **At the junction of `CR6`, `CR7`, and `L1` (BEFORE the LC filter!):** Raw rectified high-frequency switching pulses swinging up and down at the supply's high switching rate!

Therefore, **measuring from the junction of `CR6`, `CR7`, and `L1` to ground with an oscilloscope in Fig. 8C10 displays pulsating DC much higher than line frequency** {{< q "8-26C3" >}}.

{{< diagram src="figures/element8/fig-8c10.png" caption="Official FCC Figure 8C10: Switching power supply output stage showing rectifiers CR6/CR7 feeding choke L1. The junction exhibits high-frequency pulsating DC well above the AC line frequency (8-26C3)." >}}

### 2. Figure 8C11 — Inverting Hysteresis Comparator (Schmitt Trigger) (`8-26C4` & `8-26C6`)
**Figure 8C11** depicts an inverting **comparator with positive-feedback hysteresis** (a Schmitt trigger!) whose output swings symmetrically between **$\pm 4.5\text{ V}$** (nominal high output $= 4.5\text{ V}$), feeding back through a resistor divider (producing a fractional feedback ratio $\beta = \frac{R_1}{R_1 + R_2} \approx \frac{1.285}{4.5} = \frac{2}{7} \approx 0.2857$) onto the non-inverting (`+`) reference input while a sinusoid drives the inverting (`-`) input!

Check both official Fig. 8C11 questions carefully:
1. **Hysteresis Upper & Lower Trip Points (`8-26C6`):** Because the resistive divider feeds $\frac{2}{7}$ of the $\pm 4.5\text{ V}$ output voltage back to the `+` input, the two symmetric switching thresholds (Upper Trip Point, UTP, and Lower Trip Point, LTP) sit at:
   $$\text{UTP / LTP} = \pm \left(4.5\text{ V} \times \frac{2}{7}\right) = \mathbf{\pm 1.285\text{ volts}}$$
   Accordingly, **for Fig. 8C11 with nominal output high of 4.5 volts, the upper trip point is +1.285 volts and the lower trip point is -1.285 volts** {{< q "8-26C6" >}}.
2. **Input-to-Output Phase Relationship (`8-26C4`):** Because the input sinusoid feeds the **inverting (`-`)** input, the comparator snaps LOW during the positive half-cycle and snaps HIGH (its **leading rising edge**) right as the sinusoid crosses downward into the negative half-cycle—**$180^\circ$ after the positive-going zero crossing**! Accordingly, **for Fig. 8C11, the leading edge of the output waveform occurs 180 degrees after the positive zero crossing of the input waveform** {{< q "8-26C4" >}}.

{{< diagram src="figures/element8/fig-8c11.png" caption="Official FCC Figure 8C11: Hysteresis comparator (Schmitt trigger) with sinusoidal input and ±4.5 V output. Trip points are ±1.285 V (8-26C6) and the inverted output leading edge occurs 180° after the positive zero crossing (8-26C4)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Buck Formula (`8-26C2`):** $165\text{ V} \times (27\ \mu\text{s} / 50\ \mu\text{s}) = \mathbf{89.1\text{ V DC}}$ (don't invert duty cycle to get $305.55\text{ V}$—a buck regulator ALWAYS steps voltage DOWN!).
- **Before vs. After `L1` (`8-26C3`):** The junction of `CR6`, `CR7`, and `L1` sits *before* the LC smoothing filter, so you see **pulsating DC much higher than line frequency** (NOT smooth filtered DC and NOT 60 Hz line frequency!).
- **Fig. 8C11 Pair (`8-26C4`, `8-26C6`):** Leading edge = **180° after positive zero crossing**; Trip points = **+1.285 V and -1.285 V**.

{{< pool-quiz >}}
