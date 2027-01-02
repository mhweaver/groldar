---
title: "Technology"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 56
weight: 56
status: "fact-checked"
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

When multiple VHF marine repeaters, airport tower transmitters, or shipboard antennas share a mast, strong RF energy from one transmitter can couple backward down a neighbor's coaxial feedline and mix inside its final amplifier, radiating spurious sum and difference frequencies. Preventing this **transmitter intermodulation interference** with **ferrite isolators / terminated circulators**, suppressing **parasitic oscillations** via **neutralization**, canceling **even-order harmonics** with **push-pull amplifiers**, and distributing energy across wide bandwidths through **spread-spectrum** modulation are key engineering techniques in commercial transmitter design.

## Transmitter Intermodulation Interference & Ferrite Isolators

### What Causes Transmitter Intermodulation (Tx IMD)?
At a crowded mountaintop repeater site, harbor radio tower, or ship superstructure, antennas sit only feet apart. When Transmitter 2 keys up, strong RF energy induces current onto Transmitter 1's antenna, travels *backward* down Transmitter 1's coax, and enters Transmitter 1's final RF amplifier stage. Because RF power amplifiers (especially Class C FM finals) are nonlinear, the intruding signal mixes with Transmitter 1's own carrier to radiate spurious sum and difference products ($2f_1 - f_2$, $2f_2 - f_1$, $f_1 \pm f_2$) back out the antenna.

When signals from two nearby transmitters mix in one or both final amplifiers to generate unwanted sum and difference frequencies, the condition is called **intermodulation interference** {{< q "3-56G3" >}}.

### The Hardware Fix: Terminated Circulator (Ferrite Isolator)
Ordinary low-pass or band-pass filters cannot eliminate transmitter IMD between two nearby channels in the *same* VHF band (for example, 156.4 MHz and 156.8 MHz), because both frequencies sit inside the same passband.

Instead, commercial repeater technicians install a non-reciprocal magnetic one-way RF device called a **ferrite isolator**, which is a **3-port circulator with a 50-ohm dummy load terminating Port 3**:
- Forward RF power from Transmitter 1 (Port 1 $\rightarrow$ Port 2) passes out to the duplexer and antenna with less than 0.5 dB of loss.
- Reverse RF energy traveling back down the feedline from Transmitter 2 (Port 2 $\rightarrow$ Port 3) is steered magnetically into the 50-ohm dummy-load termination resistor and dissipated as heat rather than reaching Transmitter 1's final amplifier.

Installing a **terminated circulator or ferrite isolator** in the feedline to the transmitter and duplexer therefore reduces or eliminates intermodulation interference between transmitters in close proximity {{< q "3-56G1" >}}.

## Clean Amplifier Design: Neutralization & Push-Pull Harmonic Cancellation

### 1. Eliminating Parasitic Oscillations via Neutralization
As shown in Figure 3C4 of [Capacitors]({{< relref "/element-3/kt-20-capacitors.md" >}}), internal inter-electrode capacitance between a power amplifier's output and input can feed RF energy back in phase, producing destructive **parasitic oscillations**—unintended self-oscillation that overstresses active devices and radiates spurious interference. Feeding back an equal-and-opposite $180^\circ$ canceling signal cancels that stray feedback; accordingly, parasitic oscillations in a power amplifier are eliminated by **neutralization** {{< q "3-56G2" >}}.

### 2. Canceling Even-Order Harmonics With a Push-Pull Amplifier
A single-ended RF amplifier processes positive and negative half-cycles asymmetrically, generating both **even-order harmonics** ($2f, 4f, 6f, \dots$) and odd-order harmonics ($3f, 5f, 7f, \dots$).

Placing two matched amplifying transistors or vacuum tubes in a balanced **push-pull amplifier**—driven $180^\circ$ out of phase (commonly in the Class AB or Class B configurations covered in [Amplifiers-2]({{< relref "/element-3/kt-52-amplifiers-2.md" >}})) and combined through a center-tapped output transformer—causes the symmetric halves' **even-order harmonics** to flow in opposite directions in the output transformer core and cancel each other out.

Therefore, even-order harmonics are reduced or prevented in transmitter amplifier design by using a **push-pull amplifier** {{< q "3-56G5" >}}. *(By contrast, a **push-push** frequency doubler wires the outputs in parallel specifically to cancel the fundamental and emphasize the 2nd harmonic.)*

## Spread-Spectrum Communications

Traditional narrowband marine and aviation radios concentrate their transmit power on a single fixed channel (2.4 kHz for SSB, 16 kHz for FM), leaving them susceptible to narrowband interference, multipath fading, or jamming.

Implemented across modern digital and software-defined platforms (explored further in [Signal Processing, Software and Codes]({{< relref "/element-3/kt-84-signal-processing-software-and-codes.md" >}})), **spread-spectrum** systems distribute transmitted RF energy across a **wide bandwidth**—many times wider than the raw message bandwidth—by varying the carrier according to a shared **predetermined sequence** known to both transmitter and receiver:
- **Frequency-Hopping Spread Spectrum (FHSS):** Rapidly hops one carrier across dozens or hundreds of channels in a predetermined pseudorandom sequence.
- **Direct-Sequence Spread Spectrum (DSSS) / Multi-Carrier (OFDM):** Spreads data across a wide band using a high-speed spreading code or distributes it across multiple simultaneous subcarriers.

Both pool definitions reflect these characteristics: **spread-spectrum communication** describes a wide-bandwidth communications system in which the RF carrier varies according to a predetermined sequence {{< q "3-56G4" >}}, and **spread spectrum** is the modulation type that can use frequency hopping of one carrier or multiple simultaneous carriers {{< q "3-56G6" >}}.

{{< diagram src="diagrams/e3-kt56/tx-imd-isolator-pushpull-ss.svg" caption="Ferrite isolator blocking TX intermodulation, push-pull even-harmonic cancellation, neutralization, and spread spectrum hopping (3-56G1–3-56G6)." >}}

## Quick Exam Checkpoints

- **Push-Pull vs. Push-Push:** A **push-pull** amplifier reduces or prevents **even-order harmonics**, whereas a push-push stage reinforces even harmonics for frequency doubling.
- **Transmitter IMD Fix:** Install a **terminated circulator or ferrite isolator** in the feedline to the transmitter and duplexer rather than a low-pass or band-pass filter, which cannot block adjacent in-band carriers.
- **Parasitic Oscillations:** Eliminated in a power amplifier by **neutralization**.
- **Spread-Spectrum Definitions:** Identified both as a wide-bandwidth system whose RF carrier varies according to a predetermined sequence and as modulation using frequency hopping of one carrier or multiple simultaneous carriers.

{{< pool-quiz >}}
