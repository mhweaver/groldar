---
title: "SSB Transmitters"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 55
weight: 55
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

Single-Sideband Suppressed-Carrier (SSB, emission `J3E`) is the standard voice mode for long-range marine HF and oceanic aviation links because it concentrates transmitter output power into a single narrow 2.4 kHz voice sideband instead of dividing energy between a steady carrier and a duplicate sideband. Achieving that reach requires **canceling** the carrier and **filtering** the unwanted sideband (further analyzed with block diagrams and two-tone tests in [SSB Modulation]({{< relref "/element-3/kt-58-ssb-modulation.md" >}})), amplifying the finished envelope exclusively through **linear** stages, and measuring output power in **Peak Envelope Power (PEP)** rather than ordinary average power.

## Generating & Linearly Amplifying SSB

### 1. Cancel the Carrier, Filter the Unwanted Sideband
In the two-stage filter method introduced in [Oscillators & Modulators]({{< relref "/element-3/kt-53-oscillators-modulators.md" >}}):
1. The **balanced modulator** balances opposing RF currents to **cancel** the carrier, leaving double-sideband suppressed-carrier (DSB-SC).
2. A steep **crystal or mechanical bandpass filter** passes one sideband and **filters** out the unwanted opposite sideband.

Thus, producing a single-sideband suppressed-carrier transmission requires **canceling** the carrier and **filtering** the unwanted sideband {{< q "3-55G2" >}}. (On the receiving end, a [product detector]({{< relref "/element-3/kt-48-detectors.md" >}}) reinserts the missing carrier so the sideband translates back into intelligible audio.)

### 2. Why SSB Demands a Linear Amplifier
Because an SSB signal's RF amplitude fluctuates continuously from zero (between spoken words) up to full peak power (on loud vocal syllables), every amplifier stage *after* the balanced modulator and sideband filter must be **linear** (Class A or push-pull Class AB/B).

Feeding an SSB voice signal into a **non-linear amplifier** (such as a Class C FM amplifier, or an overdriven Class AB amplifier whose peaks clip flat) flattens the envelope and generates intermodulation splatter across adjacent channels. Therefore, when a non-linear amplifier is used with a single-sideband phone transmitter, **distortion** occurs {{< q "3-55G1" >}}.

## Peak Envelope Power (PEP) vs. Average Power in Human Speech

Unlike FM or unmodulated CW—where transmitter power stays steady at 100% while keyed—an SSB transmitter outputs *zero* RF during silence, low power during soft consonants, and brief crests of maximum power on loud vowel peaks.

* **Peak Envelope Power (PEP):** The average RF power supplied to the antenna during *one single RF cycle at the highest crest* of the modulation envelope.
* **What Governs the PEP-to-Average Power Ratio:** Because individual voices and speech-processing characteristics vary in syllable cadence, vowel-to-consonant balance, and pauses, **the speech characteristics** determine the PEP-to-average power ratio in a single-sideband phone signal {{< q "3-55G3" >}}.
* **Standard Benchmark Ratio:** During normal, unprocessed human voice modulation peaks, average RF power sits well below peak power—specifically, the approximate ratio of peak envelope power to average power during a normal voice modulation peak in an SSB signal is **2.5 to 1** {{< q "3-55G4" >}} (meaning a 100 W PEP SSB transmitter averages roughly 40 W during normal talking peaks, and less over longer pauses).

## Measuring RF Power & Dummy-Load Voltage on the Bench

Two bench calculations connect oscilloscope peak-to-peak readings, RMS voltage, and dummy-load wattage directly:

### 1. Computing PEP From an Oscilloscope Display
Suppose an oscilloscope connected across a **$50\text{-ohm}$ resistive dummy load** shows a clean **$200\text{ volts peak-to-peak}$** RF envelope at the modulation crest. Following the three-step peak-to-RMS conversion:
1. **Peak-to-Peak $\rightarrow$ Peak:** $V_{\text{peak}} = \frac{200\text{ V}_{pp}}{2} = 100\text{ V}_{\text{peak}}$
2. **Peak $\rightarrow$ RMS:** $V_{\text{RMS}} = 100\text{ V} \times 0.7071 = 70.71\text{ V}_{\text{RMS}}$
3. **Power ($P = V_{\text{RMS}}^2 / R$):**
   $$\text{PEP} = \frac{(70.71\text{ V})^2}{50\ \Omega} = \frac{5{,}000}{50} = \mathbf{100\text{ watts}}$$ {{< q "3-55G5" >}}

**Combined Oscilloscope PEP Formula:** Combining all three steps gives:
$$\text{PEP} = \frac{V_{pp}^2}{8 \times R} = \frac{200^2}{8 \times 50} = \frac{40{,}000}{400} = \mathbf{100\text{ W}}$$

### 2. Computing RMS RF Voltage Across a High-Power Dummy Load
For a **$50\text{-ohm}$ dummy load** dissipating **$1{,}200\text{ watts}$** (such as a shipboard or base-station linear amplifier under full-power bench test), the RMS voltage across the load is:

$$E_{\text{RMS}} = \sqrt{P \times R} = \sqrt{1{,}200\text{ W} \times 50\ \Omega} = \sqrt{60{,}000} = 244.95\text{ V} \approx \mathbf{245\text{ volts}}$$ {{< q "3-55G6" >}}

*(Note the voltage conventions: $346\text{ V}$ is the **peak** voltage, $245 \times 1.414$, and $692\text{ V}$ is the **peak-to-peak** voltage, $2 \times 346$. Whenever a specification asks for the voltage without stating peak or peak-to-peak, it means **RMS voltage**: **$245\text{ volts}$**.)*

{{< diagram src="diagrams/e3-kt55/ssb-pep-and-scope-measurement.svg" caption="SSB carrier-cancel and sideband-filter flow, 2.5:1 voice PEP-to-average ratio, and 50 Ω dummy load power math (3-55G1–3-55G6)." >}}

## Quick Exam Checkpoints

- **SSB Generation Sequence:** First **cancel** the carrier in the balanced modulator, then **filter** the unwanted sideband in the crystal or mechanical filter (never the reverse order).
- **Linearity and Voice Power Ratio:** Non-linear amplification of SSB produces **distortion**; **speech characteristics** govern the PEP-to-average ratio, which is approximately **2.5 to 1** during normal voice modulation peaks.
- **Oscilloscope PEP Formula:** Divide $V_{pp}^2$ by **$8 R$** rather than $R$ or $2R$ so the peak-to-peak-to-RMS conversion is included: $200^2 / (8 \times 50) = \mathbf{100\text{ W}}$.
- **Dummy-Load Voltage:** Solve $E_{\text{RMS}} = \sqrt{1{,}200 \times 50} \approx \mathbf{245\text{ V}}$ directly without multiplying by $\sqrt{2}$ to convert to peak.

{{< pool-quiz >}}
