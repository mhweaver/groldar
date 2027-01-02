---
title: "Devices"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 28
weight: 28
status: "fact-checked"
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

Practical radio maintenance and circuit design draw on a diverse group of foundational components beyond standard amplifiers and rectifiers: the low-impedance behavior of a forward-biased diode junction, **Complementary Metal-Oxide Semiconductor (CMOS)** logic and its static-discharge vulnerabilities, **electromechanical relays**, the **piezoelectric effect** in quartz resonators, and the **Pierce crystal oscillator** that clocks frequency synthesizers and digital controllers.

## Forward-Biased Diode Impedance & ESD Sensitivity of FET/CMOS

### Forward-Biased Diode = Low Impedance
When a P-N diode junction is **reverse-biased**, the depletion layer widens into an insulator, presenting a very *high* impedance (virtually an open circuit). Flip the polarity to **forward bias** (anode positive relative to cathode above the ~0.7 V silicon barrier), and the depletion barrier collapses, letting current flow freely. Therefore, **a diode junction that is forward biased is described as a low impedance** {{< q "3-28C1" >}}. *(This contrast between low impedance in forward bias and high or open impedance in reverse bias is the basis for bench diode testing and tracing current through diode steering networks in [Schematics]({{< relref "/element-3/kt-32-schematics.md" >}}).)*

### CMOS Acronym and Electrostatic Discharge (ESD) Handling
Digital logic, microcontrollers, and low-power memory ICs inside modern marine and aviation transceivers are built largely in **CMOS** technology. **The initials CMOS stand for Complementary Metal-Oxide Semiconductor** {{< q "3-28C3" >}}—*"complementary"* because each logic gate pairs an N-channel MOSFET with a complementary P-channel MOSFET so practically zero steady-state DC current flows except during the nanosecond of switching, substantially reducing battery drain.

As with the discrete MOSFETs and Zener gate protection introduced in [Semi-conductors]({{< relref "/element-3/kt-05-semi-conductors.md" >}}), the insulating silicon-dioxide gate layer in FET and CMOS devices is only nanometers thick and has ultra-high input resistance. Walking across a synthetic carpet or sliding out of an upholstered bench chair can charge a technician's body to several thousand volts—below the ~3,000 V threshold a human fingertip can feel, yet more than enough to puncture a microscopic hole through a gate oxide. Therefore, **special precautions are necessary in handling FET and CMOS devices because they are susceptible to damage from static charges** {{< q "3-28C2" >}}. Standard shop practice includes wearing a grounded ESD wrist strap (with a built-in current-limiting resistor for shock safety), working on a static-dissipative mat, storing ICs in conductive foam or anti-static bags, and using grounded-tip soldering irons.

## Electromechanical Relays

Often a low-power microprocessor pin (5 V at 10 mA) or a cockpit/helm push-to-talk (PTT) switch needs to control a heavy 12 V / 30 A power rail or switch a 150-watt RF antenna line located inside a remote trunk-mounted transceiver chassis. **An electrical relay is a remotely controlled switching device** {{< q "3-28C5" >}}.

Inside an electromechanical relay, energizing a small electromagnet coil pulls a spring-loaded ferromagnetic armature, mechanically opening or closing heavy isolated switch contacts (NO = Normally Open, NC = Normally Closed, COM = Common). Because the coil circuit and the switched contact circuit are electrically isolated from each other, a low-current control wire run from the ship's helm or aircraft cockpit can safely command high-current DC or high-voltage RF circuits mounted near the antenna or battery bank.

## The Piezoelectric Effect and the Pierce Crystal Oscillator

To keep a commercial VHF marine radio or aviation transceiver locked within $\pm 5\text{ ppm}$ of its assigned channel across wide temperature swings, an ordinary inductor-capacitor (LC) oscillator drifts too easily with temperature and vibration. Instead, radios rely on **quartz crystal resonators** governed by the **piezoelectric effect**.

### The Piezoelectric Effect
Certain asymmetric crystalline solids—most famously precisely cut **quartz ($\text{SiO}_2$)** wafers—couple mechanical stress directly to electric charge:
- Squeezing or flexing the crystal generates a measurable voltage across its faces (used in crystal microphones, ultrasonic transducers, and sonar elements).
- Conversely, applying an AC voltage across electrodes plated onto the crystal faces causes the crystal lattice to physically flex and vibrate at an extraordinarily sharp mechanical resonant frequency ($Q$ factors of 10,000 to 100,000+, compared to ~100 for a typical LC coil).

Formally, **the piezoelectric effect is the mechanical vibration of a crystal by the application of a voltage** {{< q "3-28C4" >}}.

### The Pierce Crystal Oscillator
Among the three classic radio [oscillator]({{< relref "/element-3/kt-43-oscillators.md" >}}) families:
- **Hartley oscillator:** LC feedback oscillator using a *tapped inductor*.
- **Colpitts oscillator:** LC feedback oscillator using a *tapped capacitive divider* (commonly used for tunable VFOs).
- **Pierce oscillator:** A crystal-controlled derivative of the Colpitts topology in which a **quartz crystal** directly replaces the tank inductor (connected between the active device's input and output alongside two small load capacitors to ground).

Therefore, when asked **in which oscillator circuit you would find a quartz crystal, the answer is the Pierce oscillator** {{< q "3-28C6" >}}. Because it requires no hand-wound inductors, starts reliably, and pairs directly with a single CMOS inverter gate inside a microcontroller or PLL synthesizer IC, the Pierce circuit is one of the most widely deployed crystal oscillators in modern electronics.

{{< diagram src="diagrams/e3-kt28/piezo-relay-pierce.svg" caption="Four-panel summary of Key Topic 28 devices: forward-biased low-impedance diode and CMOS ESD protection (3-28C1–3-28C3), electromechanical relay (3-28C5), piezoelectric crystal vibration (3-28C4), and Pierce quartz crystal oscillator (3-28C6)." >}}

## Quick Exam Checkpoints

- **Forward-Biased Diode Impedance:** A forward-biased diode junction is described as a **low impedance** {{< q "3-28C1" >}}.
- **CMOS Acronym & ESD Sensitivity:** **CMOS** stands for **Complementary Metal-Oxide Semiconductor** (not substrate or mica) {{< q "3-28C3" >}}, and FET/CMOS devices require special handling because they are susceptible to **static charges** {{< q "3-28C2" >}}.
- **Electromechanical Relay:** An electrical relay is a **remotely controlled switching device** {{< q "3-28C5" >}}.
- **Piezoelectric Effect:** Mechanical vibration of a crystal is produced by an applied **voltage** {{< q "3-28C4" >}} (magnetic deformation is *magnetostriction*, not piezoelectricity).
- **Crystal Oscillator:** Although Colpitts and Hartley circuits can be adapted with crystals in some designs, the **Pierce** oscillator is the quartz-crystal oscillator circuit tested here {{< q "3-28C6" >}}.

{{< pool-quiz >}}
