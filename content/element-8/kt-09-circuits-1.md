---
title: "Circuits-1"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 9
weight: 9
status: "fact-checked"
summary: "Blocking oscillators, phantastron linear ramps, magnetron high-voltage safety, microprocessor architecture (Fig. 8A2), and coax termination (Fig. 8A3)."
questions:
  - "8-9A1"
  - "8-9A2"
  - "8-9A3"
  - "8-9A4"
  - "8-9A5"
  - "8-9A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain radar timing circuits, coax termination, and microprocessor architecture)"
---

Radar timing, signal distribution, and digital control circuits tie the transmitter, antenna, and display into one synchronized instrument. **Blocking oscillators** generate sharp trigger pulses for the [Timer - Trigger - Synchronizer Circuits]({{< relref "/element-8/kt-17-timer-trigger-synchronizer-circuits.md" >}}), **phantastron** stages produce linear sweep ramps, and **51-ohm coaxial terminations** prevent pulse reflections along masthead cabling. Alongside these timing and interface circuits, servicing the magnetron requires recognizing that its grounded-anode construction places hazardous negative high voltage directly on the **filament**, while **Fig. 8A2** introduces the radar microprocessor architecture continued in [Circuits-2]({{< relref "/element-8/kt-10-circuits-2.md" >}}).

## Classic Radar Pulse & Ramp Circuits and Magnetron Filament Hazard

### Blocking Oscillators
A **blocking oscillator** uses a tightly coupled regenerative pulse transformer to drive a transistor or tube into a single sharp, high-energy trigger pulse, then charges an RC capacitor into reverse bias so the device blocks itself off until the capacitor discharges through resistor $R$. Because that recovery interval is governed by the RC time constant, **blocking oscillators operate on the formula $T = R \times C$** {{< q "8-9A1" >}}.

### The Phantastron Circuit
Radar variable range markers and precision analog CRT sweeps require a highly uniform voltage ramp synchronized to each master trigger pulse. A **phantastron** (a Miller-integrator-based triggered ramp circuit) sits quiescent until triggered, then sweeps with high linearity; when triggered externally, it **generates a highly linear voltage ramp** {{< q "8-9A3" >}}.

### Magnetron Filament High-Voltage Hazard
In an ordinary vacuum tube, the filament sits near ground ($6.3\text{ V AC}$) while the plate or anode sits at positive high voltage. **Marine radar magnetrons reverse this arrangement.** Because the copper anode block bolts directly to the grounded metal waveguide and cooling fins (keeping the exterior waveguide at ground potential), the radar modulator pulses the **cathode—and the filament/heater tied directly to that cathode—to $-5{,}000\text{ to }-15{,}000\text{ volts negative}$**.

Never assume a magnetron's two low-voltage heater leads are safe to probe while energized: **the filament of the magnetron carries dangerous voltages** {{< q "8-9A6" >}}, requiring the $6.3\text{ V AC}$ filament transformer secondary to be insulated for $15\text{–}20\text{ kV}$ to ground as part of the high-voltage precautions covered in [Safety]({{< relref "/element-8/kt-50-safety.md" >}}).

{{< diagram src="diagrams/e8-kt09/blocking-phantastron-magnetron.svg" caption="Blocking oscillator RC timing spikes (8-9A1), phantastron triggered linear ramp (8-9A3), and grounded-anode magnetron with high-voltage filament warning (8-9A6)." >}}

## Analyzing Official Exam Diagrams: Fig. 8A2 and Fig. 8A3

### Figure 8A2 — RADAR System Microprocessor Block Diagram
**Figure 8A2** maps the internal blocks of a radar control/display microprocessor connected by a shared internal bus (only one unit can drive a shared bus at a time). Check the roles of the primary functional units:
- **Memory and I/O:** Bridge the CPU core to external radar sensors, keypads, displays, and ARPA interfaces; **the Memory and I/O communicate with peripherals** {{< q "8-9A2" >}}.
- **ALU (Arithmetic Logic Unit):** Performs binary addition, subtraction, shifting, and Boolean logic; **the ALU executes arithmetic manipulations** {{< q "8-9A4" >}} rather than address decoding.
- **General Registers:** Hold temporary data and memory address pointers (examined further in [Circuits-2]({{< relref "/element-8/kt-10-circuits-2.md" >}})).

{{< diagram src="figures/element8/fig-8a2.png" caption="Official FCC Figure 8A2: RADAR system microprocessor block diagram showing ALU, general registers, memory, and I/O interfaces (8-9A2, 8-9A4)." >}}

### Figure 8A3 — Coaxial Line-Driver and Line-Receiver Termination
High-speed video echoes and trigger pulses travel between a ship's masthead radar transceiver and the wheelhouse display through long runs of **$50\text{-ohm}$ coaxial cable**. If the receiver end of that cable is left unterminated, fast nanosecond radar pulses reflect back up the line and cause ringing.

To match a standard $50\text{-ohm}$ coaxial line using a standard 5% E24 resistor value ($47\ \Omega, \mathbf{51\ \Omega}, 56\ \Omega$), engineers terminate the line-receiver input across the coax with a **$51\text{-ohm}$ resistor**. In the Line-Driver/Coax/Line-Receiver circuit shown in **Fig. 8A3**, **the component represented by the blank box marked "X" is a 51-ohm resistor** {{< q "8-9A5" >}}.

{{< diagram src="figures/element8/fig-8a3.png" caption="Official FCC Figure 8A3: Line-driver, 50-ohm coaxial cable, and line-receiver schematic with 51-ohm termination resistor 'X' (8-9A5)." >}}

## Quick Exam Checkpoints

- **Blocking Oscillator Formula:** Blocking oscillators operate on **$T = R \times C$** {{< q "8-9A1" >}}.
- **Phantastron Circuit:** A triggered phantastron **generates a highly linear voltage ramp** {{< q "8-9A3" >}}.
- **Magnetron Anode vs. Filament:** The copper anode is grounded (`0 V`), whereas **the filament** (tied to the pulsed cathode) **carries dangerous voltages** {{< q "8-9A6" >}}.
- **Fig. 8A2 Microprocessor Roles:** **Memory and I/O** communicate with peripherals {{< q "8-9A2" >}}, and the **ALU** executes arithmetic manipulations rather than address decoding {{< q "8-9A4" >}}.
- **Fig. 8A3 Coax Termination:** Component **"X"** terminating the $50\text{-}\Omega$ coax at the line receiver is a **$51\text{-ohm}$ resistor** (closest standard 5% value to $50\ \Omega$) {{< q "8-9A5" >}}.

{{< pool-quiz >}}
