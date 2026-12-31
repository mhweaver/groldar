---
title: "Circuits-1"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 9
weight: 9
status: "draft"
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

## Overview & Shipboard Context

Key Topic 9 explores the precision timing, digital control, and high-voltage safety circuits tying a shipboard radar together: **blocking oscillators** that generate needle-sharp trigger pulses, **phantastron** linear sweep-ramp generators, **grounded-anode magnetron filament safety** (a lethal shock hazard that surprises unprepared technicians!), **51-ohm coaxial line termination** (**Fig. 8A3**), and the internal architecture of a **RADAR system microprocessor** (**Fig. 8A2**).

---

## Classic Radar Pulse & Ramp Circuits + Magnetron Filament Hazard

### 1. Blocking Oscillators (`8-9A1`)
A **blocking oscillator** uses a tightly coupled regenerative pulse transformer to snap a transistor or tube into a single razor-sharp, high-energy trigger spike—then charges an RC capacitor so deeply into reverse bias that the device "blocks" itself OFF until the capacitor bleeds back down through resistor $R$! Because that off-time recovery interval is governed by the RC time constant, **blocking oscillators operate on the formula $T = R \times C$** {{< q "8-9A1" >}}.

### 2. The Phantastron Circuit (`8-9A3`)
Radar variable range markers and precision analog CRT sweeps require an extraordinarily straight, uniform voltage ramp synchronized cleanly to each master trigger pulse. A **phantastron** (a precision Miller-integrator-based triggered ramp circuit) sits quiescent until triggered, then sweeps downward/upward with textbook linearity! When triggered externally, it **generates a highly linear voltage ramp** {{< q "8-9A3" >}}.

### 3. Critical Safety Fact: Magnetron Filament Carries Dangerous High Voltage! (`8-9A6`)
In an ordinary vacuum tube, the filament sits safely near ground ($6.3\text{ V AC}$) while the plate/anode sits at high positive voltage. **Marine radar magnetrons flip this completely upside down!** Because the bulky copper anode block bolts directly to the grounded metal waveguide and cooling fins (keeping the exterior waveguide safe to touch at **ground potential**!), the radar modulator pulses the **cathode—and the filament/heater tied directly to that cathode!—to $-5{,}000\text{ to }-15{,}000\text{ volts negative}$!**

Therefore, never assume a magnetron's two low-voltage heater wires are safe to probe while energized: **the filament of the magnetron carries dangerous voltages** {{< q "8-9A6" >}}! *(Its low-voltage 6.3 V AC filament transformer secondary must be heavily insulated for 15–20 kV to ground!)*

{{< diagram src="diagrams/e8-kt09/blocking-phantastron-magnetron.svg" caption="Blocking oscillator RC timing spikes (8-9A1), phantastron triggered linear ramp (8-9A3), and grounded-anode magnetron with high-voltage filament warning (8-9A6)." >}}

---

## Analyzing Official Exam Diagrams: Fig. 8A2 and Fig. 8A3

### 1. Figure 8A2 — RADAR System Microprocessor Block Diagram (`8-9A2`, `8-9A4`, plus `8-10A5`)
**Figure 8A2** maps the internal blocks of a radar control/display microprocessor connected by a shared internal bus (remember: only one block can drive a shared bus at a time—never all units simultaneously!). Check the exact roles of all three tested blocks across Key Topics 9 and 10:
- **Memory and I/O:** Bridge the CPU core to external radar sensors, keypads, displays, and ARPA interfaces—therefore, **the Memory and I/O communicate with peripherals** {{< q "8-9A2" >}}.
- **ALU (Arithmetic Logic Unit):** Performs binary addition, subtraction, shifting, and Boolean logic—therefore, **the ALU executes arithmetic manipulations** {{< q "8-9A4" >}} *(NOT address decoding!)*.
- **General Registers:** Hold temporary data and memory pointers (*covered next in `8-10A5`: address pointers are contained in the general registers!*).

{{< diagram src="figures/element8/fig-8a2.png" caption="Official FCC Figure 8A2: RADAR system microprocessor block diagram showing ALU, general registers, memory, and I/O interfaces (8-9A2, 8-9A4)." >}}

### 2. Figure 8A3 — Coaxial Line-Driver / Line-Receiver Termination (`8-9A5`)
High-speed video echoes and trigger pulses travel between a ship's masthead radar transceiver and the wheelhouse display through long runs of **$50\text{-ohm}$ coaxial cable**. If the far receiver end of that coax is left unterminated (high impedance), sharp nanosecond radar pulses bounce straight back up the cable as ringing ghost reflections!

To match a standard $50\text{-ohm}$ coaxial line cleanly using an off-the-shelf 5% standard resistor value (E24 series: $47\ \Omega, \mathbf{51\ \Omega}, 56\ \Omega$), engineers terminate the coaxial shield-to-center input of the line receiver with a **$51\text{-ohm}$ resistor**! Therefore, **in the Line-Driver/Coax/Line-Receiver circuit shown in Fig. 8A3, the component represented by the blank box marked "X" is a 51-ohm resistor** {{< q "8-9A5" >}}.

{{< diagram src="figures/element8/fig-8a3.png" caption="Official FCC Figure 8A3: Line-driver, 50-ohm coaxial cable, and line-receiver schematic with 51-ohm termination resistor 'X' (8-9A5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Magnetron Anode vs. Filament (`8-9A6`):** The *anode* is grounded (`0 V`) for safety—it is the **filament** (connected to the pulsed cathode!) that **carries dangerous high voltages**!
- **Standard 51-Ohm Termination (`8-9A5`):** $51\ \Omega$ is the closest standard 5% carbon/metal-film resistor to $50\ \Omega$ coax (not $25\ \Omega$ and never an inductor!).
- **Blocking Oscillator Formula (`8-9A1`):** Always **$T = R \times C$**.

{{< pool-quiz >}}
