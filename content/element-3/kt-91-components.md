---
title: "Components"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 91
weight: 91
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain marine radar hardware architecture)"
---

A marine radar system places a multi-kilowatt microwave transmitter and a sensitive microwave receiver behind a single rotating antenna, switching between transmitting and listening up to 2,000 times per second with no mechanical relay contacts. Six core hardware stages form that shipboard radar loop: the **magnetron**, **duplexer / circulator**, **ATR box**, **synchro bearing link**, **echo box performance monitor**, and **DSP target processor**.

## High-Power Generation & Antenna Sharing: Magnetron, Duplexer, and ATR Box

1. **The Magnetron — Microwave Power Generator:**
   Driven by high-voltage DC pulses from the radar modulator, a crossed-field microwave vacuum oscillator tube called a **magnetron** uses resonant copper cavities and a strong permanent magnet to generate 4 kW to 50+ kW bursts of 3 GHz or 9.4 GHz RF energy (examined in [Magnetrons]({{< relref "/element-8/kt-12-magnetrons.md" >}})). The magnetron serves as the **transmitter's RF power source** {{< q "3-91O6" >}}. *(By contrast, a reflex **klystron** or Gunn diode serves as a low-power [local oscillator]({{< relref "/element-8/kt-21-local-oscillators.md" >}}), while a thyratron or SCR acts as the modulator switch.)*

2. **The RADAR Duplexer / Circulator — Single-Antenna Electronic Switch:**
   To share one rotating antenna between a high-power magnetron and a delicate front-end receiver diode or low-noise amplifier without damaging the receiver during each transmit pulse, radars use an ultra-fast microwave routing switch called a **duplexer** (modern units pair a magnetic **ferrite circulator** with a receiver limiter). The RADAR **duplexer/circulator** acts as an **electronic switch that allows the use of one antenna for both transmission and reception** {{< q "3-91O2" >}}.

3. **The ATR (Anti-Transmit-Receive) Box vs. TR Box:**
   Classic waveguide branch-type duplexers (detailed further in [TR, ATR, Circulators & Directional Couplers]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}})) use two gas-discharge spark-gap cavities:
   - **TR (Transmit-Receive) Box:** Ionizes during the transmit pulse to short-circuit the receiver waveguide branch, protecting the receiver from the magnetron output.
   - **ATR (Anti-Transmit-Receive) Box:** During *receive*, when the magnetron is off, the cold magnetron cavity would otherwise act as an impedance sink that absorbs a substantial share of the returning target echo. The **ATR box** de-ionizes after the transmit pulse and presents a reflective impedance across the transmitter waveguide stub so incoming echoes bypass the idle transmitter and route directly into the receiver.
   - Accordingly, the **ATR box** **prevents the received signal from entering the transmitter** {{< q "3-91O1" >}}, whereas the TR box protects the receiver during transmission.

## Antenna Rotation Sync, Sea Performance Testing, and Radar DSP

### 1. Synchro Transmitter and Receiver
To paint buoys and coastlines on the wheelhouse display at their true compass bearings, the indicator must track the exact angle of the rotating mast scanner continuously. An electromechanical angular-position transducer pair—a **synchro transmitter** geared directly to the rotating mast antenna shaft wired to a **synchro receiver** in the bridge display—tracks rotation to a fraction of a degree. The purpose of a **synchro transmitter and receiver** is to **transmit the angular position of the antenna to the indicator unit** {{< q "3-91O4" >}}.

### 2. Testing Radar Overall Performance at Sea: The Echo Box
Out on open ocean with no coastlines or vessels nearby, a radar technician can verify overall transmitter output and receiver sensitivity using a high-$Q$, precision-tuned resonant microwave cavity called an **echo box** (performance monitor). Each magnetron pulse excites the echo box cavity, causing it to ring for several microseconds and radiate a decaying artificial microwave echo back into the receiver—producing a measurable radial spoke ("ring time") on the PPI display. A shortened ring time alerts the technician to degraded transmitter power or receiver sensitivity. An **echo box** is therefore the device used to **determine the performance of a RADAR system at sea** {{< q "3-91O3" >}}.

### 3. Digital Signal Processing (DSP) in Modern Radar
Modern commercial shipboard radars digitize returning video echoes and run real-time pulse-to-pulse integration, sea-clutter suppression, and noise correlation in a **Digital Signal Processor (DSP)**. Compared with raw analog phosphor sweeps, **Digital Signal Processing (DSP)** of RADAR signals provides **improved weak signal or target enhancement** {{< q "3-91O5" >}}, pulling small wooden boats and buoys cleanly out of choppy sea clutter.

{{< diagram src="diagrams/e3-kt91/radar-system-components.svg" caption="Shipboard RADAR block architecture: magnetron, ATR box, duplexer/circulator, echo box, synchro bearing link, and DSP target enhancement (3-91O1–3-91O6)." >}}

## Quick Exam Checkpoints

- **Magnetron vs. Local Oscillator:** The **magnetron** is the transmitter's high-power RF source; reflex klystrons and Gunn diodes serve as low-power local oscillators.
- **Duplexer/Circulator and ATR vs. TR:** The **duplexer/circulator** is the electronic switch allowing one antenna to serve both transmission and reception. The **TR box** protects the receiver during transmit, while the **ATR box** **prevents the received signal from entering the transmitter** during reception.
- **Synchro vs. Synchronizer:** A **synchro transmitter and receiver** transmits **antenna angular position** to the indicator unit (do not confuse *synchro* with the radar *synchronizer*, which controls pulse timing).
- **Echo Box and DSP:** An **echo box** determines RADAR system performance at sea; **DSP** yields **improved weak signal or target enhancement**.

{{< pool-quiz >}}
