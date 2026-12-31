---
title: "Components"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 91
weight: 91
status: "draft"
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

## Overview & Commercial Radio Context

A marine radar system packs a multi-kilowatt microwave transmitter and a hyper-sensitive picowatt microwave receiver behind **one single rotating antenna**, switching seamlessly between transmitting and listening up to 2,000 times every second—with zero moving mechanical relay contacts! This Key Topic walks through the six workhorse hardware blocks inside a shipboard radar: the **magnetron**, **duplexer / circulator**, **ATR box**, **synchro bearing link**, **echo box performance tester**, and **DSP target processing**.

---

## High-Power Generation & Antenna Sharing: Magnetron, Duplexer, and ATR Box

1. **The Magnetron — Microwave Power Generator (`3-91O6`):**
   Driven by crisp high-voltage DC pulses from the radar modulator, a crossed-field microwave vacuum oscillator tube called a **magnetron** uses resonant copper cavities and a powerful permanent magnet to burst out 4 kW to 50+ kW of 3 GHz or 9.4 GHz RF pulses! That tube is the **transmitter's RF power source** {{< q "3-91O6" >}}. *(Contrast: A reflex **klystron** was historically used as a low-power local oscillator, while a **thyratron** or **SCR** acts as the modulator switch—not the microwave RF generator!)*

2. **The RADAR Duplexer / Circulator — Single-Antenna Electronic Switch (`3-91O2`):**
   To share one rotating antenna between a 25,000-watt magnetron and a delicate front-end receiver diode/LNA without instantly vaporizing the receiver during every transmit pulse, radars install an ultra-fast microwave routing switch called a **duplexer** (modern units use a magnetic **ferrite circulator** paired with a receiver limiter). Formally, **the purpose or function of the RADAR duplexer/circulator is as an electronic switch that allows the use of one antenna for both transmission and reception** {{< q "3-91O2" >}}.

3. **The ATR (Anti-Transmit-Receive) Box vs. TR Box (`3-91O1`):**
   Classic waveguide branch-type duplexers use two gas-discharge spark-gap cavities:
   - **TR (Transmit-Receive) Box:** Fires during the transmit pulse to short-circuit the receiver waveguide branch, protecting the receiver from the magnetron blast.
   - **ATR (Anti-Transmit-Receive) Box:** During *receive* (when the magnetron is silent), the dead magnetron cavity looks like an impedance sink that would swallow half of your faint returning target echo! The **ATR box** de-ionizes after the transmit pulse and transforms an open/short impedance across the transmitter waveguide stub so incoming echoes bounce cleanly away from the silent transmitter and straight into the receiver!
   - Memorize the exact distinction: **the ATR box prevents the received signal from entering the transmitter** {{< q "3-91O1" >}}. *(Watch out for distractor D "All of the above"—Choices B and C describe the TR box, NOT the ATR box!)*

---

## Antenna Rotation Sync, Sea Performance Testing, and Radar DSP

### 1. Synchro Transmitter and Receiver (`3-91O4`)
How does the radar screen down in the wheelhouse know the *exact* compass angle the rotating radar scanner up on the mast is pointing at every millisecond, so buoys and coastlines paint on the right bearing? An electromechanical angular-position transducer pair—a **synchro transmitter** geared directly to the rotating mast antenna shaft wired to a **synchro receiver** in the bridge display—tracks rotation continuously to a fraction of a degree! Formally, **the purpose of a synchro transmitter and receiver is to transmit the angular position of the antenna to the indicator unit** {{< q "3-91O4" >}}.

### 2. Testing Radar Overall Performance at Sea: The Echo Box (`3-91O3`)
Out in the middle of the Pacific Ocean with no coastlines or ships within 100 miles, how can a radar technician tell whether the magnetron output has weakened or the receiver front end has gone deaf? Using a high-$Q$, precision-tuned resonant microwave cavity called an **echo box** (performance monitor)! Each magnetron pulse excites the echo box cavity, making it "ring" like a struck tuning fork for several microseconds and radiating a decaying artificial microwave echo back into the radar receiver—producing a measurable radial spoke ("ring time") on the PPI display! Shorter ring time immediately alerts the tech to degraded transmitter power or receiver sensitivity. Therefore, **an echo box is the device that can be used to determine the performance of a RADAR system at sea** {{< q "3-91O3" >}}.

### 3. Digital Signal Processing (DSP) in Modern Radar (`3-91O5`)
Modern commercial shipboard radars digitize returning video echoes and run real-time pulse-to-pulse integration, sea-clutter suppression, and noise correlation in a **Digital Signal Processor (DSP)**. Compared to raw analog phosphor sweeps, **Digital Signal Processing (DSP) of RADAR signals causes improved weak signal or target enhancement** {{< q "3-91O5" >}}—pulling faint wooden fishing boats and tiny fiberglass buoys cleanly out of choppy ocean wave clutter!

{{< diagram src="diagrams/e3-kt91/radar-system-components.svg" caption="Shipboard RADAR block architecture: magnetron, ATR box, duplexer/circulator, echo box, synchro bearing link, and DSP target enhancement (3-91O1–3-91O6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **ATR Box vs. TR Box (`3-91O1`):** Do **NOT** pick "All of the above"! **TR** protects the receiver during transmit; **ATR** **prevents the received signal from entering the transmitter** during receive!
- **Synchro Purpose (`3-91O4`):** Transmits **antenna angular position** to the indicator unit—do NOT confuse "synchro" with the radar *synchronizer* (which controls pulse timing!).
- **DSP Advantage (`3-91O5`):** Look for **improved weak signal or target enhancement** (not just "improved display graphics"!).

{{< pool-quiz >}}
