---
title: "Equipment Faults-2"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 45
weight: 45
status: "draft"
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

## Overview & Shipboard Context

Key Topic 45 blends classic board-level analog/digital troubleshooting—centered on **Fig. 8F12**, the final official schematic drawing in the entire Element 8 exam pool!—with four real-world bridge diagnostics: **defective AFC crystals**, **spoking interference from nearby ships**, **TR tube failure damaging the receiver**, and **lighthouse distance errors** caused by a drifted **range-ring oscillator**.

---

## Analyzing Official Exam Schematic: Fig. 8F12 (`8-45F4` & `8-45F1`)

**Figure 8F12** is a classic **4-bit binary-weighted inverting operational amplifier summing Digital-to-Analog Converter (DAC)** with feedback resistor $R_f = 10\text{ k}\Omega$ and four binary-weighted input resistors connected to inputs `A`, `B`, `C`, and `D`:
- $R_A = 200\text{ k}\Omega$ (gain $-10\text{ k} / 200\text{ k} = -0.05$)
- $R_B = 100\text{ k}\Omega$ (gain $-10\text{ k} / 100\text{ k} = -0.10$)
- $R_C = 50\text{ k}\Omega$ (gain $-10\text{ k} / 50\text{ k} = -0.20$)
- $R_D = 25\text{ k}\Omega$ (gain $-10\text{ k} / 25\text{ k} = -0.40$)

Because the op-amp's inverting (`-`) input sits at virtual ground, each input contributes current $I = V_{\text{in}} / R_{\text{in}}$, and the output voltage at **Point E** is simply:

$$V_E = -R_f \left(\frac{V_A}{R_A} + \frac{V_B}{R_B} + \frac{V_C}{R_C} + \frac{V_D}{R_D}\right)$$

Watch how cleanly that single formula nails *both* Fig. 8F12 exam questions to the exact hundredth of a volt!

### 1. Normal Operation Check (`8-45F4`)
**Given:** $V_B = 5\text{ V}$, $V_C = 5\text{ V}$, and $V_A = V_D = 0\text{ V}$. Find $V_E$:
$$V_E = -10\text{ k}\Omega \left(\frac{5\text{ V}}{100\text{ k}\Omega} + \frac{5\text{ V}}{50\text{ k}\Omega}\right) = -5\text{ V}\,(0.10 + 0.20) = -5\text{ V} \times 0.30 = \mathbf{-1.5\text{ Volts}}$$ {{< q "8-45F4" >}}

### 2. Spare Circuit Card Fault Diagnosis (`8-45F1`)
**Given:** You plug in a spare circuit card and set **all four inputs** `A, B, C, D` to $+5\text{ V}$:
- First check what a **healthy** card *should* output at Point E:
  $$V_{E(\text{normal})} = -5\text{ V}\,(0.05 + 0.10 + 0.20 + 0.40) = -5\text{ V} \times 0.75 = -3.75\text{ V}$$
- Yet your spare card reads **`-4.75 Volts`**—exactly **$1.00\text{ V}$ too negative**!
- Which single resistor swap adds an extra $-1.00\text{ V}$ (an extra gain magnitude of $+0.20$) when fed by $5\text{ V}$? Replacing the **$50\text{ k}\Omega$** resistor (which normally adds $-1.00\text{ V}$) with a **$25\text{ k}\Omega$** resistor (which adds $-2.00\text{ V}$!) jumps the total cleanly from $-3.75\text{ V}$ to:
  $$V_{E(\text{faulty})} = -5\text{ V}\,(0.05 + 0.10 + \mathbf{0.40} + 0.40) = -5\text{ V} \times 0.95 = \mathbf{-4.75\text{ Volts}}$$!

Therefore, **the problem on the spare circuit card in Fig. 8F12 is that the 50 K resistor has been mistakenly replaced with a 25 K resistor** {{< q "8-45F1" >}}!

{{< diagram src="figures/element8/fig-8f12.png" caption="Official FCC Figure 8F12: 4-bit binary-weighted inverting op-amp summing DAC with 200 K, 100 K, 50 K, and 25 K inputs and 10 K feedback resistor. Normal B=C=5 V yields −1.5 V at point E (8-45F4); all 5 V reading −4.75 V indicates the 50 K resistor was replaced with a 25 K resistor (8-45F1)." >}}

---

## Four Essential Shipboard Bridge Fault Diagnostics

1. **Defective AFC Crystal Symptom (`8-45F2`):** When the AFC crystal mixer diode fails, the AFC discriminator loses lock and its sweep/search circuit hunts erratically across the klystron's repeller mode, slamming the receiver in and out of tune as the antenna spins! Visually on the PPI display, **a failed AFC crystal diode causes bright flashing pie sections on the PPI** {{< q "8-45F2" >}}.
2. **Sectors of Solid Video ("Spoking") (`8-45F3`):** When radial spokes or wedges of solid interference flash across the radar screen—especially in crowded harbors or shipping lanes where other ships are transmitting on the exact same 9.4 GHz X-band frequency!—**the first thing to check when the RADAR display has sectors of solid video (spoking) is for interference from nearby ships** {{< q "8-45F3" >}} *(flipping on the radar's Interference Rejection [IR] dual-sweep correlator immediately confirms and clears nearby ship radar interference!)*.
3. **TR Tube Malfunction Consequence (`8-45F5`):** Remember the TR tube's primary mission is shorting out the receiver branch during every 25 kW transmit pulse so the delicate 3 mA silicon mixer diode isn't vaporized! Therefore, **if the TR tube malfunctions, the receiver might be damaged** {{< q "8-45F5" >}}.
4. **Inaccurate Distance Reading to a Known Lighthouse (`8-45F6`):** Suppose a chart and GPS prove a coastal lighthouse sits dead-on `6.0 NM` ahead, yet your radar's range rings place it at `5.2 NM` or `6.8 NM`! Because the video amplifier, STC, and FTC affect *brightness/clutter* rather than nautical-mile calibration, **when the indicated distance from your own vessel to a lighthouse is found to be in error, you should suspect the range ring oscillator** {{< q "8-45F6" >}}.

{{< diagram src="diagrams/e8-kt45/afc-spoking-tr-and-range-error.svg" caption="RADAR Faults-2 matrix: defective AFC crystal flashing pie sections (8-45F2), nearby-ship spoking interference (8-45F3), TR malfunction receiver damage (8-45F5), and range-ring oscillator error (8-45F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **AFC Crystal vs. Spoking (`8-45F2` vs. `8-45F3`):**
  - **Defective AFC crystal** $\rightarrow$ **Bright flashing pie sections on the PPI** (`8-45F2`).
  - **Sectors of solid video (spoking)** $\rightarrow$ Check first for **interference from nearby ships** (`8-45F3`).
- **Fig. 8F12 Sign Check (`8-45F4`):** It is an **inverting** op-amp summing stage, so positive $+5\text{ V}$ inputs ALWAYS yield a **negative** output voltage at E (**`-1.5 Volts`**)!

{{< pool-quiz >}}
