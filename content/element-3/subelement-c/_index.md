---
title: "Subelement C: Components"
element: 3
subelement: "C"
subelement_title: "Components"
weight: 3
status: "fact-checked"
summary: "How real passive, magnetic, optical, power-control, and semiconductor components are built, biased, and selected for specific roles inside commercial radio hardware."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement C: Key Topics 19–28)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
---

Principles and equations describe ideal circuit behavior, but a radio chassis is populated with real physical parts—each chosen because its internal construction solves a specific electrical, thermal, optical, or frequency problem. Subelement C (**Key Topics 19 through 28**) bridges raw physics and full circuit schematics by explaining *what* each commercial component family does, *why* engineers choose one part over another, and *how* to recognize its role on a schematic.

## Four Functional Component Families

Think of the ten Key Topics in Subelement C as four functional toolkits that appear inside nearly every transmitter, receiver, and power supply:

### 1. Coupling, Isolation, and Power Regulation (KT 20, KT 21, KT 22, KT 23)
Every electronic system must route AC signals where they belong while delivering clean, stable DC power to every stage. [**Capacitors** (KT 20)]({{< relref "/element-3/kt-20-capacitors.md" >}}) handle signal-and-power separation at the stage level—blocking DC while passing AC as coupling elements, or shunting unwanted AC straight to ground as bypass elements (demonstrated in official FCC Figures 3C4 and 3C5). [**Transformers** (KT 21)]({{< relref "/element-3/kt-21-transformers.md" >}}) couple AC power magnetically across insulated windings, stepping voltages by turns ratio, feeding full-wave rectifiers (which double the ripple frequency), and reflecting load impedance back to the primary.

Raw rectified DC sags and ripples, so [**voltage regulators** (KT 22)]({{< relref "/element-3/kt-22-voltage-regulators-zener-diodes.md" >}}) step in next: Zener diodes provide steady reference voltages for linear series-pass and three-terminal IC regulators, while PWM switching regulators achieve much higher efficiency by chopping power instead of burning excess voltage as heat. When a system must switch or vary AC power directly, latching thyristors—unidirectional **SCRs** and bidirectional [**TRIACs** (KT 23)]({{< relref "/element-3/kt-23-scrs-triacs.md" >}})—control heavy loads with tiny gate trigger pulses.

### 2. Specialty RF Diodes and Optical Isolation (KT 19, KT 24, KT 27)
A basic P-N junction rectifies power, but altering its doping profile or physical structure unlocks specialized radio functions ([KT 24]({{< relref "/element-3/kt-24-diodes.md" >}})). **PIN diodes** act as clean, low-distortion RF switches and attenuators; **hot-carrier (Schottky) diodes** eliminate minority-carrier storage delay for microwave mixing; **varactors** turn reverse bias voltage into a tunable capacitance for VCOs and PLLs; and **tunnel diodes** exhibit negative resistance for high-frequency oscillators.

Extending semiconductor physics to light creates an equally useful toolkit. [**Light Emitting Diodes** (KT 27)]({{< relref "/element-3/kt-27-light-emitting-diodes.md" >}}) convert forward current into bandgap-determined wavelengths (requiring a series current-limiting resistor to prevent burnout), while [**photoconductive devices** (KT 19)]({{< relref "/element-3/kt-19-photoconductive-devices.md" >}}) drop resistance when illuminated. Pairing an LED and a photodetector inside a sealed **optoisolator** bridges control signals across high-voltage or noisy ground boundaries with complete galvanic isolation.

### 3. Transistors: Turning Bias Into Gain or Switching (KT 25, KT 26)
Bipolar junction transistors are the workhorses of analog amplification and switching, and Subelement C splits them into two complementary views. First come the device metrics and operating boundaries ([KT 25]({{< relref "/element-3/kt-25-transistors-1.md" >}})): emitter, base, and collector current ratios ($\alpha$ and $\beta$), the $-3\text{ dB}$ beta cutoff frequency where high-frequency gain rolls off, full saturation, and the distinct three-terminal structure of the unijunction transistor (UJT). Next comes *how you bias and wire a BJT to do useful work* ([KT 26]({{< relref "/element-3/kt-26-transistors-2.md" >}})): overcoming the ~0.7 V silicon base-emitter barrier, setting junction bias states for cutoff, linear Class A active operation, or saturation, and choosing between common-base, common-emitter, and common-collector (emitter-follower) configurations based on whether you need voltage gain, current gain, or impedance buffering.

### 4. Practical Chassis Hardware and Frequency References (KT 28)
The closing Key Topic ([KT 28]({{< relref "/element-3/kt-28-devices.md" >}})) ties together everyday parts that sit alongside diodes and transistors on real boards: low-impedance forward-biased junctions, static-sensitive **CMOS** logic requiring disciplined ESD handling, electromechanical **relays** for heavy switching, and **piezoelectric quartz crystals**—such as in the Pierce oscillator—that lock radio transmitters to tight legal frequencies.

## Reading Parts by Circuit Role

As you read Key Topics 19–28, keep asking *what job this part does in a signal chain*. A varactor in KT 24 becomes the heart of a VCO in [Subelement D]({{< relref "/element-3/subelement-d/_index.md" >}}); a BJT's bias states in KT 26 become amplifier Classes A, AB, B, and C in [Subelement G]({{< relref "/element-3/subelement-g/_index.md" >}}); and a Zener reference in KT 22 ties straight back to the midpoint-bias math you practiced in [Subelement B]({{< relref "/element-3/subelement-b/_index.md" >}}).
