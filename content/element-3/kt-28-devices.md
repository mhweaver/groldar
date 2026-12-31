---
title: "Devices"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 28
weight: 28
status: "draft"
summary: "Forward-biased diode impedance, CMOS acronym and ESD handling, electromechanical relays, the piezoelectric effect, and the Pierce crystal oscillator."
questions:
  - "3-28C1"
  - "3-28C2"
  - "3-28C3"
  - "3-28C4"
  - "3-28C5"
  - "3-28C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 28 — 3-28C1 through 3-28C6)"
  - "Original engineering synthesis (public-domain semiconductor, electromechanical, and crystal oscillator fundamentals)"
---

## Overview & Commercial Radio Context

Subelement C wraps up with six foundational component concepts every bench technician encounters daily: **forward-biased diode impedance**, **CMOS architecture and ESD handling precautions**, **electromechanical relays**, the **piezoelectric effect in quartz crystals**, and the **Pierce crystal oscillator** that clocks virtually every digital frequency synthesizer, microcontroller, and marine VHF transceiver on the water.

---

## Forward-Biased Diode Impedance & ESD Sensitivity of FET/CMOS

### Forward-Biased Diode = Low Impedance
When a P-N diode junction is **reverse-biased**, the depletion layer widens into an insulator, presenting a very *high* impedance (virtually an open circuit). Flip the polarity to **forward bias** (anode positive relative to cathode above the ~0.7 V silicon barrier), and the depletion barrier collapses—letting current surge freely. Therefore, **a diode junction that is forward biased is described as a low impedance** {{< q "3-28C1" >}}. *(This simple high-Z vs. low-Z diode switch behavior is why bench technicians test diodes rapidly using a multimeter's Diode Check or Ohmmeter function: low impedance forward, high/open reverse.)*

### CMOS Acronym and Electrostatic Discharge (ESD) Handling
Digital logic, microcontrollers, and low-power memory ICs inside modern marine and aviation transceivers are built almost universally in **CMOS** technology. **The initials CMOS stand for Complementary Metal-Oxide Semiconductor** {{< q "3-28C3" >}}—*"complementary"* because each logic gate pairs an N-channel MOSFET with a complementary P-channel MOSFET so practically zero steady-state DC current flows except during the nanosecond of switching, slashing battery drain!

Just as you learned in Key Topic 5 for discrete MOSFETs, the insulating silicon-dioxide gate layer in FET and CMOS devices is only nanometers thick and has ultra-high input resistance. Walking across a synthetic carpet or sliding out of an upholstered bench chair can charge a technician's body to several thousand volts—far below the ~3,000 V threshold a human fingertip can even feel, yet 50× more than enough to blow a microscopic crater straight through a gate oxide! Therefore, **special precautions are necessary in handling FET and CMOS devices because they are susceptible to damage from static charges** {{< q "3-28C2" >}}. Standard shop discipline includes wearing a grounded ESD wrist strap (with a built-in current-limiting resistor for shock safety), working on a static-dissipative mat, storing ICs in conductive foam or anti-static bags, and using grounded-tip soldering irons.

---

## Electromechanical Relays

Often a low-power microprocessor pin (5 V at 10 mA) or a cockpit/helm push-to-talk (PTT) switch needs to control a heavy 12 V / 30 A power rail or switch a 150-watt RF antenna line located inside a remote trunk-mounted transceiver chassis. **An electrical relay is a remotely controlled switching device** {{< q "3-28C5" >}}.

Inside an electromechanical relay, energizing a small electromagnet coil pulls a spring-loaded ferromagnetic armature, mechanically opening or closing heavy isolated switch contacts (NO = Normally Open, NC = Normally Closed, COM = Common). Because the coil circuit and the switched contact circuit are electrically isolated from each other, a low-current control wire run from the ship's helm or aircraft cockpit can safely command high-current DC or high-voltage RF circuits mounted yards away near the antenna or battery bank.

---

## The Piezoelectric Effect and the Pierce Crystal Oscillator

How does a commercial VHF marine radio or aviation transceiver stay locked within $\pm 5\text{ ppm}$ of its assigned channel across freezing winter harbors and scorching desert tarmacs? An ordinary inductor-capacitor (LC) oscillator drifts far too easily with temperature and vibration. Instead, radios rely on **quartz crystal resonators** governed by the **piezoelectric effect**.

### The Piezoelectric Effect
Certain asymmetric crystalline solids—most famously precisely sliced **quartz ($\text{SiO}_2$)** wafers—couple mechanical stress directly to electric charge:
- Squeezing or flexing the crystal generates a measurable voltage across its faces (used in crystal microphones, ultrasonic transducers, and sonar elements).
- Conversely, applying an AC voltage across electrodes plated onto the crystal faces causes the crystal lattice to physically flex and vibrate at an extraordinarily sharp mechanical resonant frequency ($Q$ factors of 10,000 to 100,000+, compared to ~100 for a typical LC coil!).

Formally, **the piezoelectric effect is the mechanical vibration of a crystal by the application of a voltage** {{< q "3-28C4" >}}.

### The Pierce Crystal Oscillator
Among the three classic radio oscillator families:
- **Hartley oscillator:** LC feedback oscillator using a *tapped inductor*.
- **Colpitts oscillator:** LC feedback oscillator using a *tapped capacitive divider* (commonly used for tunable VFOs).
- **Pierce oscillator:** A crystal-controlled derivative of the Colpitts topology in which a **quartz crystal** directly replaces the tank inductor (connected between the active device's input and output alongside two small load capacitors to ground).

Therefore, when asked **in which oscillator circuit you would find a quartz crystal, the answer is the Pierce oscillator** {{< q "3-28C6" >}}. Because it requires no bulky hand-wound inductors, starts reliably, and pairs effortlessly with a single CMOS inverter gate inside a microcontroller or PLL synthesizer IC, the Pierce circuit is by far the most widely deployed crystal oscillator on Earth!

{{< diagram src="diagrams/e3-kt28/piezo-relay-pierce.svg" caption="Four-panel summary of Key Topic 28 devices: forward-biased low-impedance diode and CMOS ESD protection (3-28C1–3-28C3), electromechanical relay (3-28C5), piezoelectric crystal vibration (3-28C4), and Pierce quartz crystal oscillator (3-28C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **CMOS Acronym Trap (`3-28C3`):** **Complementary Metal-Oxide Semiconductor**—watch out for look-alike distractors swapping *Semiconductor* with *Substrate* or *Metal* with *Mica*!
- **Piezoelectric = Voltage, NOT Magnetic Field (`3-28C4`):** Mechanical vibration of a crystal by an applied **voltage** (magnetic deformation is *magnetostriction*, not piezoelectricity!).
- **Crystal Oscillator (`3-28C6`):** Although Colpitts and Hartley *can* sometimes be adapted with crystals in advanced texts, the FCC Element 3 exam specifically tests the **Pierce** oscillator as the quartz crystal oscillator circuit.

{{< pool-quiz >}}
