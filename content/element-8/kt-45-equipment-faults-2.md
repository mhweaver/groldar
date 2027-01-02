---
title: "Equipment Faults-2"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 45
weight: 45
status: "fact-checked"
summary: "Fig. 8F12 4-bit binary-weighted inverting summing DAC diagnostics plus AFC crystal pie sections, nearby-ship spoking, TR damage, and range-ring oscillator error."
questions:
  - "8-45F1"
  - "8-45F2"
  - "8-45F3"
  - "8-45F4"
  - "8-45F5"
  - "8-45F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

This second troubleshooting chapter pairs circuit-card diagnostics on **Fig. 8F12**—the final official schematic in the Element 8 pool—with four shipboard system faults: AFC crystal failure, nearby-ship spoking interference, TR-tube damage to the receiver, and range-ring calibration errors.

## Analyzing Official Exam Schematic: Fig. 8F12

**Figure 8F12** is a **4-bit binary-weighted inverting [operational amplifier]({{< relref "/element-3/kt-30-op-amps.md" >}}) summing Digital-to-Analog Converter (DAC)** with feedback resistor $R_f = 10\text{ k}\Omega$ and four binary-weighted input resistors connected to inputs `A`, `B`, `C`, and `D`:
- $R_A = 200\text{ k}\Omega$ (gain $-10\text{ k} / 200\text{ k} = -0.05$)
- $R_B = 100\text{ k}\Omega$ (gain $-10\text{ k} / 100\text{ k} = -0.10$)
- $R_C = 50\text{ k}\Omega$ (gain $-10\text{ k} / 50\text{ k} = -0.20$)
- $R_D = 25\text{ k}\Omega$ (gain $-10\text{ k} / 25\text{ k} = -0.40$)

Because the op-amp's inverting (`-`) input sits at virtual ground, each input contributes current $I = V_{\text{in}} / R_{\text{in}}$, and the output voltage at **Point E** is:

$$V_E = -R_f \left(\frac{V_A}{R_A} + \frac{V_B}{R_B} + \frac{V_C}{R_C} + \frac{V_D}{R_D}\right)$$

This single transfer equation solves both normal operation and component-fault problems on Fig. 8F12.

### 1. Normal Operation Check
**Given:** $V_B = 5\text{ V}$, $V_C = 5\text{ V}$, and $V_A = V_D = 0\text{ V}$. Find $V_E$:
$$V_E = -10\text{ k}\Omega \left(\frac{5\text{ V}}{100\text{ k}\Omega} + \frac{5\text{ V}}{50\text{ k}\Omega}\right) = -5\text{ V}\,(0.10 + 0.20) = -5\text{ V} \times 0.30 = \mathbf{-1.5\text{ Volts}}$$ {{< q "8-45F4" >}}

### 2. Spare Circuit Card Fault Diagnosis
**Given:** A spare circuit card is installed and **all four inputs** `A, B, C, D` are set to $+5\text{ V}$:
- First find what a **healthy** card outputs at Point E:
  $$V_{E(\text{normal})} = -5\text{ V}\,(0.05 + 0.10 + 0.20 + 0.40) = -5\text{ V} \times 0.75 = -3.75\text{ V}$$
- The spare card instead measures **`-4.75 Volts`**, which is **$1.00\text{ V}$ too negative**.
- Replacing the **$50\text{ k}\Omega$** resistor (which normally contributes $-1.00\text{ V}$) with a **$25\text{ k}\Omega$** resistor (which contributes $-2.00\text{ V}$, an extra gain magnitude of $+0.20$) shifts the total from $-3.75\text{ V}$ to:
  $$V_{E(\text{faulty})} = -5\text{ V}\,(0.05 + 0.10 + \mathbf{0.40} + 0.40) = -5\text{ V} \times 0.95 = \mathbf{-4.75\text{ Volts}}$$

Accordingly, the fault on the spare circuit card in Fig. 8F12 is that the **50 K resistor has been mistakenly replaced with a 25 K resistor** {{< q "8-45F1" >}}.

{{< diagram src="figures/element8/fig-8f12.png" caption="Official FCC Figure 8F12: 4-bit binary-weighted inverting op-amp summing DAC with 200 K, 100 K, 50 K, and 25 K inputs and 10 K feedback resistor. Normal B=C=5 V yields −1.5 V at point E (8-45F4); all 5 V reading −4.75 V indicates the 50 K resistor was replaced with a 25 K resistor (8-45F1)." >}}

## Four Shipboard Bridge Fault Diagnostics

1. **Defective AFC crystal symptom:** When the AFC mixer crystal fails, the [Automatic Frequency Control (AFC)]({{< relref "/element-8/kt-24-automatic-frequency-control-afc.md" >}}) discriminator loses frequency lock and hunts erratically across the klystron's repeller mode as the antenna rotates, sweeping the receiver rapidly in and out of tune. Visually, a **defective AFC crystal** produces **bright flashing pie sections on the PPI** {{< q "8-45F2" >}}.
2. **Sectors of solid video (spoking):** Radial wedges or spokes of solid interference flashing across the screen—especially in crowded harbors or shipping lanes—occur when other ships transmit unsynchronized pulses in the same band. When a display shows sectors of solid video (**spoking**), first check for **interference from nearby ships** {{< q "8-45F3" >}} *(engaging the radar's interference-rejection circuit, described in [Interference Issues]({{< relref "/element-8/kt-27-interference-issues.md" >}}), confirms and suppresses asynchronous pulses)*.
3. **TR tube malfunction consequence:** Because the [TR tube]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}}) shorts the receiver waveguide branch during each high-power transmit pulse to protect the delicate silicon mixer diode, a **TR tube malfunction** allows excessive RF energy down the receiver branch, meaning **the receiver might be damaged** {{< q "8-45F5" >}}.
4. **Inaccurate distance reading to a known lighthouse:** If chart fixes confirm a lighthouse's true range while the radar's rings disagree, brightness and clutter controls (video amplifier, STC, FTC) are not responsible. An inaccurate indicated distance to a known target points to drift in the **[range-ring oscillator]({{< relref "/element-8/kt-32-fixed-range-markers.md" >}})** {{< q "8-45F6" >}}.

{{< diagram src="diagrams/e8-kt45/afc-spoking-tr-and-range-error.svg" caption="RADAR Faults-2 matrix: defective AFC crystal flashing pie sections (8-45F2), nearby-ship spoking interference (8-45F3), TR malfunction receiver damage (8-45F5), and range-ring oscillator error (8-45F6)." >}}

## Quick Exam Checkpoints

- **Fig. 8F12 sign and values:** Because the stage is an **inverting** summing op-amp, positive $+5\text{ V}$ inputs *always* produce a **negative** output at Point E: $V_B = V_C = 5\text{ V}$ gives **`-1.5 Volts`** {{< q "8-45F4" >}}; all four inputs at $+5\text{ V}$ yielding **`-4.75 Volts`** (instead of $-3.75\text{ V}$) means the **50 K resistor was replaced with a 25 K resistor** {{< q "8-45F1" >}}.
- **AFC crystal vs. spoking:** A **defective AFC crystal** causes **bright flashing pie sections on the PPI** {{< q "8-45F2" >}}, whereas **sectors of solid video (spoking)** indicate checking first for **interference from nearby ships** {{< q "8-45F3" >}}.
- **TR failure and range calibration:** A malfunctioning TR tube can **damage the receiver** {{< q "8-45F5" >}}, and an inaccurate distance reading to a known lighthouse implicates the **range-ring oscillator** {{< q "8-45F6" >}}.

{{< pool-quiz >}}
