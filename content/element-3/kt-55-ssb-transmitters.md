---
title: "SSB Transmitters"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 55
weight: 55
status: "ai-reviewed"
summary: "SSB transmitter carrier cancellation and sideband filtering, linear PA requirements, 2.5:1 voice PEP-to-average ratio, and 50 Ω power math."
questions:
  - "3-55G1"
  - "3-55G2"
  - "3-55G3"
  - "3-55G4"
  - "3-55G5"
  - "3-55G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Single-Sideband Suppressed-Carrier (SSB, emission `J3E`) is the standard voice mode for long-range marine HF and oceanic aviation links because it concentrates transmitter output power into a single narrow 2.4 kHz voice sideband instead of dividing energy between a steady carrier and a duplicate sideband. Achieving that reach requires **canceling** the carrier and **filtering** the unwanted sideband (further analyzed with block diagrams and two-tone tests in [SSB Modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}})), amplifying the finished envelope exclusively through **linear** stages, and measuring output power in **Peak Envelope Power (PEP)** rather than ordinary average power.

## Generating & Linearly Amplifying SSB

### Cancel the Carrier, Filter the Unwanted Sideband
As walked through in [Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}}), the filter method builds an SSB suppressed-carrier signal in two distinct operations: first **canceling** the carrier inside the balanced modulator, then **filtering** away the unwanted opposite sideband {{< q "3-55G2" >}}. (On the receiving end, a [product detector]({{< relref "/element-3/kt-48-detectors.md" >}}) reinserts the missing carrier so the sideband translates back into intelligible audio.)

### Why SSB Demands a Linear Amplifier
Because an SSB signal's RF amplitude fluctuates continuously from zero (between spoken words) up to full peak power (on loud vocal syllables), every amplifier stage *after* the balanced modulator and sideband filter must be **linear** (Class A or push-pull Class AB/B).

Feeding an SSB voice signal into a non-linear stage (such as a Class C FM amplifier, or an overdriven Class AB amplifier whose peaks clip flat) flattens the envelope and generates intermodulation splatter across adjacent channels—resulting in **distortion** {{< q "3-55G1" >}}.

## Peak Envelope Power (PEP) vs. Average Power in Human Speech

Unlike FM or unmodulated CW—where transmitter power stays steady at 100% while keyed—an SSB transmitter outputs *zero* RF during silence, low power during soft consonants, and brief crests of maximum power on loud vowel peaks. **Peak Envelope Power (PEP)** is the average RF power supplied to the antenna during one single RF cycle at the highest crest of the modulation envelope.

Because individual voices and speech-processing characteristics vary in syllable cadence, vowel-to-consonant balance, and pauses, **speech characteristics** determine the PEP-to-average power ratio in an SSB phone signal {{< q "3-55G3" >}}. During normal, unprocessed voice modulation peaks, average RF power sits well below peak power, yielding an approximate PEP-to-average ratio of 2.5 to 1 {{< q "3-55G4" >}} (meaning a 100 W PEP SSB transmitter averages roughly 40 W during normal talking peaks, and less over longer pauses).

## Measuring RF Power & Dummy-Load Voltage on the Bench

On the test bench, two complementary $50\ \Omega$ dummy-load calculations convert between oscilloscope peak-to-peak readings, RMS voltage, and RF output wattage.

Suppose an oscilloscope connected across a $50\ \Omega$ resistive dummy load shows a clean $200\text{ V}_{pp}$ RF envelope at the modulation crest. Converting peak-to-peak to peak ($V_{\text{peak}} = 200 / 2 = 100\text{ V}_{\text{peak}}$) and then to RMS ($V_{\text{RMS}} = 100 \times 0.7071 = 70.71\text{ V}_{\text{RMS}}$) yields:

$$\text{PEP} = \frac{(70.71\text{ V})^2}{50\ \Omega} = \frac{5{,}000}{50} = \mathbf{100\text{ watts}}$$ {{< q "3-55G5" >}}

In one combined step, the same relationship simplifies to $\text{PEP} = V_{pp}^2 / (8R) = 200^2 / (8 \times 50) = 100\text{ W}$.

Working in the opposite direction—finding RMS voltage from known power—a $50\ \Omega$ dummy load dissipating $1{,}200\text{ watts}$ (such as a shipboard or base-station linear amplifier at full bench test) develops:

$$E_{\text{RMS}} = \sqrt{P \times R} = \sqrt{1{,}200\text{ W} \times 50\ \Omega} = \sqrt{60{,}000} = 244.95\text{ V} \approx \mathbf{245\text{ volts}}$$ {{< q "3-55G6" >}}

*(Note: Unqualified RF voltage specifications always mean RMS voltage—here $245\text{ V}$, rather than $346\text{ V}$ peak or $692\text{ V}$ peak-to-peak.)*

{{< diagram src="diagrams/e3-kt55/ssb-pep-and-scope-measurement.svg" caption="SSB carrier-cancel and sideband-filter flow, 2.5:1 voice PEP-to-average ratio, and 50 Ω dummy load power math (3-55G1–3-55G6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Non-linear SSB stage | Clipping creates distortion and adjacent-channel splatter | {{< q "3-55G1" >}} |
| SSB creation steps | Cancel the carrier, then filter the unwanted sideband | {{< q "3-55G2" >}} |
| PEP-to-average driver | Speech characteristics set the crest-to-average ratio | {{< q "3-55G3" >}} |
| Typical voice PEP ratio | Roughly 2.5 to 1 on normal modulation peaks | {{< q "3-55G4" >}} |
| Scope PEP formula | $V_{pp}^2 / (8R)$ gives $100\text{ W}$ for $200\text{ V}_{pp}$ across $50\ \Omega$ | {{< q "3-55G5" >}} |
| Dummy-load RMS voltage | $E_{\text{RMS}} = \sqrt{P \times R} \approx 245\text{ V}$ at $1{,}200\text{ W}$, $50\ \Omega$ | {{< q "3-55G6" >}} |

{{< pool-quiz >}}
