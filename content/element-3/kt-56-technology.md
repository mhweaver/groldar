---
title: "Technology"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 56
weight: 56
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Modern commercial transmitters solve three distinct engineering problems beyond basic modulation: keeping the amplifier itself **stable and spectrally clean** (`neutralization` and `push-pull` cancellation), protecting co-located radios from **multi-transmitter site interference** (`ferrite isolators / terminated circulators`), and improving resilience against interference or fading through **wideband spread-spectrum modulation**.

## Amplifier Stability and Spectral Linearity

### Eliminating Parasitic Oscillations via Neutralization
As shown in Figure 3C4 of [Capacitors]({{< relref "/element-3/kt-20-capacitors.md" >}}), internal inter-electrode capacitance between a power amplifier's output and input can feed RF energy back in phase, producing destructive **parasitic oscillations**—unintended self-oscillation that overstresses active devices and radiates spurious energy. Feeding back an equal-and-opposite $180^\circ$ canceling signal cancels that stray path; in power amplifier design, parasitic oscillations are eliminated by **neutralization** {{< q "3-56G2" >}}.

### Canceling Even-Order Harmonics With a Push-Pull Amplifier
A single-ended RF amplifier processes positive and negative half-cycles asymmetrically, generating both even-order harmonics ($2f, 4f, 6f, \dots$) and odd-order harmonics ($3f, 5f, 7f, \dots$). Placing two matched amplifying devices in a balanced **push-pull amplifier**—driven $180^\circ$ out of phase (commonly in the Class AB or Class B configurations from [Amplifiers-2]({{< relref "/element-3/kt-52-amplifiers-2.md" >}})) and combined through a center-tapped output transformer—causes the even-order harmonics from the two halves to oppose and cancel in the output core {{< q "3-56G5" >}}. *(By contrast, a push-push frequency doubler wires the outputs in parallel specifically to cancel the fundamental and reinforce the 2nd harmonic.)*

## Multi-Transmitter Site Interference and Ferrite Isolators

At a crowded mountaintop repeater site, harbor radio tower, or ship superstructure, antennas sit only feet apart. When Transmitter 2 keys up, strong RF energy induces current onto Transmitter 1's antenna, travels *backward* down Transmitter 1's coax, and enters Transmitter 1's final RF amplifier. Because RF power amplifiers (especially Class C FM finals) are nonlinear, the intruding signal mixes with Transmitter 1's own carrier to radiate unwanted sum and difference products ($2f_1 - f_2$, $2f_2 - f_1$, $f_1 \pm f_2$). That unwanted mixing of nearby transmitter signals inside one or both final amplifiers is **intermodulation interference** {{< q "3-56G3" >}}.

Ordinary low-pass or band-pass filters cannot stop transmitter IMD between two nearby channels inside the *same* VHF band (such as 156.4 MHz and 156.8 MHz), because both pass straight through. Commercial repeater sites therefore install a non-reciprocal magnetic one-way device called a **ferrite isolator**—a three-port circulator with a $50\ \Omega$ dummy load terminating Port 3. Forward RF power from Transmitter 1 (Port 1 → Port 2) exits to the duplexer and antenna with less than 0.5 dB of loss, while reverse RF energy traveling back down the feedline (Port 2 → Port 3) is steered magnetically into the $50\ \Omega$ load and dissipated as heat. Placing a terminated circulator or ferrite isolator in the feedline to the transmitter and duplexer reduces or eliminates intermodulation interference between closely spaced transmitters {{< q "3-56G1" >}}.

## Wideband Modulation: Spread-Spectrum Systems

Traditional narrowband marine and aviation radios concentrate transmit power inside one fixed channel (2.4 kHz for SSB, 16 kHz for FM), leaving them vulnerable to narrowband interference, multipath fading, or jamming. Implemented across modern digital and software-defined platforms (explored further in [Signal Processing, Software and Codes]({{< relref "/element-3/kt-84-signal-processing-software-and-codes.md" >}})), **spread-spectrum** modulation distributes transmitted RF energy across a bandwidth many times wider than the message itself.

- **Predetermined Carrier Variation:** In a spread-spectrum link, the RF carrier varies across a wide bandwidth according to a predetermined sequence shared by transmitter and receiver {{< q "3-56G4" >}}.
- **Hopping or Multi-Carrier Spreading:** Depending on the implementation, spread spectrum can rapidly hop a single carrier across many channels (**Frequency-Hopping Spread Spectrum, FHSS**) or spread data across multiple simultaneous subcarriers (**OFDM / multi-carrier**) or a high-speed spreading code (**DSSS**) {{< q "3-56G6" >}}.

{{< diagram src="diagrams/e3-kt56/tx-imd-isolator-pushpull-ss.svg" caption="Ferrite isolator blocking TX intermodulation, push-pull even-harmonic cancellation, neutralization, and spread spectrum hopping (3-56G1–3-56G6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Transmitter IMD hardware fix | Terminated circulator / ferrite isolator absorbs reverse RF | {{< q "3-56G1" >}} |
| Parasitic oscillation cure | Neutralization cancels stray inter-electrode feedback | {{< q "3-56G2" >}} |
| Multi-TX mixing fault | Nearby carriers mixing in finals cause intermodulation | {{< q "3-56G3" >}} |
| Spread-spectrum sequence | Wideband carrier varied by a predetermined sequence | {{< q "3-56G4" >}} |
| Even-harmonic reduction | Push-pull stages cancel even-order harmonics in phase opposition | {{< q "3-56G5" >}} |
| Spread-spectrum forms | Frequency hopping of one carrier or multiple simultaneous carriers | {{< q "3-56G6" >}} |

{{< pool-quiz >}}
