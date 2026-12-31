---
title: "Technology"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 56
weight: 56
status: "draft"
summary: "Transmitter ferrite isolators blocking IMD, push-pull even-harmonic cancellation, neutralization, and spread spectrum modulation."
questions:
  - "3-56G1"
  - "3-56G2"
  - "3-56G3"
  - "3-56G4"
  - "3-56G5"
  - "3-56G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

Mount two VHF marine repeaters, airport tower transmitters, or shipboard antennas onto the same mast, and a subtle RF nightmare often erupts: the signal from Transmitter B pours backwards *down* Transmitter A's antenna cable right into Transmitter A's nonlinear final power amplifier, where both signals mix together and radiate illegal phantom frequencies across the band! Subelement G closes with four high-value commercial transmitter engineering practices: curing **transmitter intermodulation interference** with **ferrite isolators / terminated circulators**, stopping **parasitic oscillations** via **neutralization**, canceling **even-order harmonics** with **push-pull amplifiers**, and understanding modern **spread-spectrum communications**.

---

## Transmitter Intermodulation Interference & Ferrite Isolators

### What Causes Transmitter Intermodulation (Tx IMD)?
At a crowded mountaintop repeater site, harbor radio tower, or ship superstructure, antennas sit mere feet apart. When Transmitter 2 keys up, strong RF energy induces current onto Transmitter 1's antenna, travels *backward* down Transmitter 1's coax, and enters Transmitter 1's final RF amplifier stage. Because RF power amplifiers (especially Class C FM finals) are nonlinear, the intruding signal mixes with Transmitter 1's own carrier to radiate nasty sum and difference products ($2f_1 - f_2$, $2f_2 - f_1$, $f_1 \pm f_2$, etc.) straight back out the antenna!

Formally, **intermodulation interference is the name of the condition that occurs when the signals of two transmitters in close proximity mix together in one or both of their final amplifiers, generating unwanted signals at the sum and difference frequencies of the original transmissions** {{< q "3-56G3" >}}.

### The Hardware Fix: Terminated Circulator (Ferrite Isolator)
Why don't ordinary low-pass or band-pass filters fix transmitter IMD between two nearby channels in the *same* VHF band (say 156.4 MHz and 156.8 MHz)? Because both frequencies sit inside the exact same passband!

Instead, commercial repeater technicians install a non-reciprocal magnetic one-way RF valve called a **ferrite isolator**—which is simply a **3-port circulator with a 50-ohm dummy load terminating Port 3**!
- Forward RF power from Transmitter 1 (Port 1 $\rightarrow$ Port 2) sails smoothly out to the duplexer and antenna with less than 0.5 dB loss.
- Intruding reverse RF energy coming *back* down the feedline from Transmitter 2 (Port 2 $\rightarrow$ Port 3) gets magnetically steered straight into the 50-ohm dummy-load termination resistor and turned harmlessly into heat—never reaching Transmitter 1's final amplifier!

Accordingly, **intermodulation interference between two transmitters in close proximity can often be reduced or eliminated by installing a terminated circulator or ferrite isolator in the feed line to the transmitter and duplexer** {{< q "3-56G1" >}}.

---

## Clean Amplifier Design: Neutralization & Push-Pull Harmonic Cancellation

### 1. Eliminating Parasitic Oscillations via Neutralization
Just as you saw in Key Topic 20 (`Figure 3C4`), unwanted internal capacitance between a power amplifier's output and input can feed RF energy back in phase, erupting into destructive **parasitic oscillations** (self-oscillation on unintended frequencies that can blow transistors and blast illegal interference). Feeding back an equal-and-opposite $180^\circ$ canceling signal eliminates that stray feedback. Therefore, **parasitic oscillations can be eliminated in a power amplifier by neutralization** {{< q "3-56G2" >}}.

### 2. Canceling Even-Order Harmonics With a Push-Pull Amplifier
A single-ended RF amplifier processes positive and negative half-cycles asymmetrically, generating both **even-order harmonics** ($2f, 4f, 6f, \dots$) and odd-order harmonics ($3f, 5f, 7f, \dots$).

Now place two identical amplifying transistors (or vacuum tubes) back-to-back in a balanced **push-pull amplifier** driven $180^\circ$ out of phase and combined through a center-tapped output transformer! Because the two halves are exact mirror images, the asymmetric **even-order harmonics** generated in both devices flow in *opposite* (canceling) directions in the output transformer core and cancel each other out!

Therefore, **even-order harmonics can be reduced or prevented in transmitter amplifier design by using a push-pull amplifier** {{< q "3-56G5" >}}. *(Fun contrast: A **push-push** frequency doubler wires the outputs in parallel *specifically* to cancel the fundamental and *boost* the 2nd harmonic! Never pick "push-push" when trying to suppress even harmonics!)*

---

## Spread-Spectrum Communications

Traditional narrowband marine and aviation radios park all their transmit power on one narrow fixed channel (2.4 kHz for SSB, 16 kHz for FM)—making them vulnerable to narrowband interference, multipath fading, or jamming.

**Spread-spectrum** systems intentionally spread the transmitted RF energy across a **wide bandwidth** (many times wider than the raw message bandwidth!) by varying the carrier according to a shared **pseudorandom / predetermined sequence** known to both transmitter and receiver:
- **Frequency-Hopping Spread Spectrum (FHSS):** Rapidly hops one carrier across dozens or hundreds of channels in a predetermined pseudorandom sequence (used in Bluetooth, tactical radios, and ISM telemetry).
- **Direct-Sequence Spread Spectrum (DSSS) / Multi-Carrier (OFDM):** Spreads data across a wide band using a high-speed spreading code or spreads across multiple simultaneous subcarriers (used in GPS, Wi-Fi, and CDMA).

Both Element 3 questions reinforce these exact definitions:
- **Spread-spectrum communication is the term that describes a wide-bandwidth communications system in which the RF carrier varies according to some pre-determined sequence** {{< q "3-56G4" >}}.
- **Spread spectrum is the modulation type that can be a frequency hopping of one carrier or multiple simultaneous carriers** {{< q "3-56G6" >}}.

{{< diagram src="diagrams/e3-kt56/tx-imd-isolator-pushpull-ss.svg" caption="Ferrite isolator blocking TX intermodulation, push-pull even-harmonic cancellation, neutralization, and spread spectrum hopping (3-56G1–3-56G6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Push-Pull vs. Push-Push (`3-56G5`):** **Push-pull** reduces/cancels **even-order harmonics** (push-push *amplifies* even harmonics to act as a frequency doubler!).
- **Tx IMD Fix (`3-56G1`):** Choose **terminated circulator or ferrite isolator**—NOT a low-pass or band-pass filter!
- **Spread Spectrum Pair (`3-56G4`, `3-56G6`):** Wide-bandwidth predetermined sequence (`3-56G4`) AND frequency hopping / multiple simultaneous carriers (`3-56G6`) both define **Spread Spectrum**.

{{< pool-quiz >}}
