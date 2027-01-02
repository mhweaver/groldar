---
title: "Components"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 91
weight: 91
status: "ai-reviewed"
summary: "Shipboard RADAR subsystems: magnetron, ATR box, duplexer/circulator, echo box testing, synchro bearing link, and DSP."
questions:
  - "3-91O1"
  - "3-91O2"
  - "3-91O3"
  - "3-91O4"
  - "3-91O5"
  - "3-91O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "47 CFR Part 80 (§ 80.169 — Operators required to adjust transmitters or radar)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

A marine radar system places a multi-kilowatt microwave transmitter and a sensitive microwave receiver behind a single rotating antenna, switching between transmitting and listening up to 2,000 times per second with no mechanical relay contacts. Six core hardware stages form that shipboard radar loop: the **magnetron**, **duplexer / circulator**, **ATR box**, **synchro bearing link**, **echo box performance monitor**, and **DSP target processor**.

## High-Power Generation & Antenna Sharing: Magnetron, Duplexer, and ATR Box

1. **The Magnetron — Microwave Power Generator:**
   Driven by high-voltage DC pulses from the radar modulator, a crossed-field microwave vacuum oscillator tube called a **magnetron** uses resonant copper cavities and a strong permanent magnet to generate 4 kW to 50+ kW bursts of 3 GHz or 9.4 GHz RF energy (examined in [Magnetrons]({{< relref "/element-8/kt-12-magnetrons.md" >}})). It serves as the transmitter's **RF power source** {{< q "3-91O6" >}}.

2. **The RADAR Duplexer / Circulator — Single-Antenna Electronic Switch:**
   Sharing one rotating antenna between a high-power magnetron and a sensitive front-end receiver diode or low-noise amplifier requires an ultra-fast microwave routing switch. Modern units pair a magnetic **ferrite circulator** with a receiver limiter. That **duplexer/circulator** acts as an **electronic switch** allowing one antenna to handle both transmission and reception {{< q "3-91O2" >}}.

3. **The ATR (Anti-Transmit-Receive) Box vs. TR Box:**
   Classic waveguide branch-type duplexers (detailed in [TR, ATR, Circulators & Directional Couplers]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}})) use two gas-discharge spark-gap cavities. During transmit, the **TR box** ionizes to short-circuit the receiver branch and protect the front end from the magnetron pulse. During *receive*, when the magnetron is off, the cold magnetron cavity would otherwise absorb returning echoes; the **ATR box** de-ionizes and presents a reflective impedance across the transmitter stub so incoming echoes route straight to the receiver instead of **entering the transmitter** {{< q "3-91O1" >}}.

## Antenna Rotation Sync, Sea Performance Testing, and Radar DSP

Once the transmit-receive core sends pulses up the mast and recovers returning echoes, three supporting subsystems keep the bridge picture accurate, verifiable, and readable.

To paint buoys and coastlines at their true compass bearings, the bridge indicator must follow the rotating mast scanner continuously. An electromechanical angular-position pair—a **synchro transmitter** geared to the antenna shaft wired to a **synchro receiver** in the display—tracks rotation to a fraction of a degree, sending **antenna angular position** to the indicator unit {{< q "3-91O4" >}}.

Out on open ocean with no coastlines or nearby ships to serve as reference targets, technicians test overall system health with an **echo box** (performance monitor)—a high-$Q$, precision-tuned resonant microwave cavity. Each magnetron pulse rings the cavity for several microseconds, radiating a decaying artificial echo back into the receiver as a measurable radial spoke on the display. A shortened ring time warns of degraded transmitter power or receiver sensitivity, allowing the crew to check **radar performance at sea** {{< q "3-91O3" >}}.

Finally, modern commercial radars digitize returning video echoes and run real-time pulse-to-pulse integration, sea-clutter suppression, and noise correlation inside a **Digital Signal Processor (DSP)**. Compared with raw analog phosphor sweeps, DSP delivers **weak-target enhancement** {{< q "3-91O5" >}}, pulling small wooden boats and buoys cleanly out of choppy sea clutter.

{{< diagram src="diagrams/e3-kt91/radar-system-components.svg" caption="Shipboard RADAR block architecture: magnetron, ATR box, duplexer/circulator, echo box, synchro bearing link, and DSP target enhancement (3-91O1–3-91O6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| ATR box | Prevents received echoes from **entering the transmitter** | {{< q "3-91O1" >}} |
| Duplexer / circulator | **Electronic switch** letting TX & RX share one antenna | {{< q "3-91O2" >}} |
| Echo box | Tests overall **radar performance at sea** | {{< q "3-91O3" >}} |
| Synchro TX/RX | Sends **antenna angular position** to indicator (not *synchronizer*) | {{< q "3-91O4" >}} |
| Radar DSP | Improves **weak-target enhancement** in clutter | {{< q "3-91O5" >}} |
| Magnetron | Transmitter's high-power **RF power source** | {{< q "3-91O6" >}} |

{{< pool-quiz >}}

