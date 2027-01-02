---
title: "Subelement D: Circuits"
element: 3
subelement: "D"
subelement_title: "Circuits"
weight: 4
status: "fact-checked"
summary: "How resonant RLC tanks, negative-feedback op-amps, PLL/VCO/DDS synthesizers, and mixers combine discrete components into reusable radio circuit blocks—and how to trace faults on real schematics."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement D: Key Topics 29–32)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 9 — Introduction to Wave-Generation and Wave-Shaping Circuits (NAVEDTRA 14181)"
---

Subelement D is the hinge point of Element 3: it is where the individual parts you met in [Subelement C]({{< relref "/element-3/subelement-c/_index.md" >}}) stop acting as standalone components and assemble into reusable **functional circuit blocks**. Almost every receiver, transmitter, and test instrument in the second half of this guide is built by combining the four circuit families covered in **Key Topics 29 through 32**.

## How the Pieces Connect

Before diving into the schematics and equations below, look at the distinct problem each circuit family solves inside a commercial radio:

### 1. Selecting One Frequency Out of Many — R-L-C Resonance (KT 29)
In [Subelement A]({{< relref "/element-3/subelement-a/_index.md" >}}), you saw that inductive reactance rises with frequency while capacitive reactance falls. Putting $L$ and $C$ together creates a single **resonant frequency ($f_r$)** where those two opposite reactances cancel completely, bringing circuit voltage and current back into phase ([R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}})). Depending on how you wire the pair, you get opposite—and equally useful—tools: a **series R-L-C circuit** drops to minimum impedance at $f_r$ (passing one frequency while building resonant voltage rise across its elements), while a **parallel R-L-C tank** peaks at maximum impedance at $f_r$ with high circulating current inside the loop. Every RF preselector, IF transformer, and transmitter output tuning network you study later is an application of this exact cancellation.

### 2. Precision Analog Control — Operational Amplifiers (KT 30)
Discrete transistor stages drift with temperature and part tolerances. An **operational amplifier** starts with enormous open-loop gain—ideal when left unrestrained as a sharp voltage **comparator**, but far too sensitive for linear amplification ([Op Amps]({{< relref "/element-3/kt-30-op-amps.md" >}})). Applying **negative feedback** trades that excess gain for rock-solid predictability: closed-loop gain (and 180° phase inversion in an inverting stage) depends purely on external resistor ratios, letting engineers build clean active audio filters and signal-conditioning stages without bulky audio inductors (illustrated in official FCC Figure 3D6).

### 3. Agile Frequency Generation — PLLs, VCOs, DDS, and Mixers (KT 31)
Early commercial radios needed a separate quartz crystal for every channel. Modern synthesized radios replace racks of crystals with a single crystal reference and a **Phase-Locked Loop (PLL)** that steers a varactor-tuned **Voltage-Controlled Oscillator (VCO)**—or generate agile waveforms numerically using a **Direct Digital Synthesizer (DDS)** ([PLL, VCO, and Mixer Circuits]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}})). Those synthesized carriers then feed **mixers** to translate signals up or down in frequency. Understanding why an unfiltered mixer outputs multiple sum and difference products—and how broadband **phase noise** differs from discrete **spurs**—explains how clean channels are created and why a faulty synthesizer can splatter interference across neighboring marine or aviation frequencies.

### 4. Reading Complete Circuit Diagrams Under Fault Conditions (KT 32)
Knowing how ideal circuit blocks work is only half the job; a licensed technician must trace real schematics when something fails. [Schematics]({{< relref "/element-3/kt-32-schematics.md" >}}) brings the preceding topics together across official FCC **Figures 3D7 through 3D11**, showing how a single open coupling capacitor, shorted bias component, or stage fault ripples through DC operating points and AC signal paths.

## What to Keep in Mind While Studying

Treat Subelement D as a visual pattern library. When you look at a schematic later in [Subelement F (Receivers)]({{< relref "/element-3/subelement-f/_index.md" >}}) or [Subelement G (Transmitters)]({{< relref "/element-3/subelement-g/_index.md" >}}), train yourself to spot these blocks immediately: a parallel tank tuning a collector load, a feedback network around an op-amp, a varactor-tuned VCO locked to a PLL, or a coupling capacitor separating DC bias between stages.
