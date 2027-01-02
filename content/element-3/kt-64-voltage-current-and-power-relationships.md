---
title: "Voltage, Current and Power Relationships"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 64
weight: 64
status: "fact-checked"
summary: "Half-wave dipole voltage and current standing waves, SWR and net radiated power, line current math, and harmonic attenuation in dB."
questions:
  - "3-64J1"
  - "3-64J2"
  - "3-64J3"
  - "3-64J4"
  - "3-64J5"
  - "3-64J6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

Along a resonant half-wave wire antenna, RF voltage and current are not uniform from end to end—they form spatial standing waves that dictate where high-voltage end insulators must be placed to prevent RF arcs or burns. On the [transmission line]({{< relref "/element-3/kt-66-transmission-lines.md" >}}) feeding that antenna, directional wattmeters measure forward and reflected power so technicians can evaluate standing wave ratio (SWR), compute line current from [radiation resistance]({{< relref "/element-3/kt-63-antenna-theory.md" >}}) and characteristic impedance, and verify harmonic suppression in decibels.

## Voltage and Current Distribution Along a Half-Wave Antenna

Consider a center-fed **half-wave ($\lambda/2$) dipole** suspended in free space. Because the two outer tips terminate in open air, RF current cannot flow past the ends; **current drops to a minimum (near zero) at the tips** and reaches its maximum at the center feedpoint.

Conversely, alternating electric charge accumulates at the open ends on each half-cycle, so **voltage reaches its maximum at the tips** (hundreds or thousands of volts on a high-power HF dipole, creating an RF burn hazard) and drops to a minimum at the center feedpoint.

| Location on Half-Wave Dipole | RF Current ($I$) | RF Voltage ($E$) | Impedance ($Z = E / I$) |
| :--- | :---: | :---: | :--- |
| **Center Feedpoint** | **Maximum** | **Minimum** | Low (~$73\ \Omega$ in free space) |
| **Outer Wire Ends (Tips)** | **Minimum** (near zero) | **Maximum** (RF burn hazard) | Very High (~$2{,}000\text{–}4{,}000\ \Omega$) |

At the ends of a half-wave antenna, therefore, **maximum voltage and minimum current** exist compared to the rest of the element {{< q "3-64J4" >}}.

### Receiving Antenna Induced Voltage
On receive, a passing electromagnetic wave's electric field (measured in microvolts per meter, $\mu\text{V/m}$) drives free electrons along the conductor. Doubling the field strength doubles the induced voltage across the terminals—induced terminal voltage scales directly with **received field strength** {{< q "3-64J2" >}}.

## Standing Wave Ratio (SWR), Forward/Reflected Power, and Bench Calculations

### 1. Best Possible Standing Wave Ratio (SWR)
When a load impedance matches the transmission line's characteristic impedance ($Z_L = Z_0$, such as a $50\ \Omega$ antenna on $50\ \Omega$ coax), no power reflects toward the transmitter and voltage and current amplitudes remain uniform along the line. That ideal match corresponds to an SWR of **$1:1$**, which represents the **best standing wave ratio** {{< q "3-64J3" >}}; ratios such as `1:1.5`, `1:3`, or `1:4` (often written `1.5:1`, `3:1`, or `4:1`) indicate progressively greater mismatches.

### 2. Net Radiated Power With Reflected Power
When an impedance mismatch exists between a transmitter and an antenna, a directional RF wattmeter reads both **forward power ($P_{\text{fwd}}$)** traveling toward the antenna and **reflected power ($P_{\text{ref}}$)** returning toward the transmitter. Neglecting feedline attenuation, the net RF power accepted and radiated by the antenna is their difference:

$$P_{\text{radiated}} = P_{\text{forward}} - P_{\text{reflected}}$$

**Worked Example:** If a $30\text{-watt}$ transmitter feeds a mismatched antenna that reflects $5\text{ watts}$ back down the line, the net radiated power is:
$$P_{\text{radiated}} = 30\text{ W} - 5\text{ W} = \mathbf{25\text{ watts}}$$ {{< q "3-64J6" >}}

### 3. RF Current on a Transmission Line
Analogous to DC power ($P = I^2 R$), the RMS RF current on a matched transmission line of characteristic impedance $Z_0$ carrying RF power $P$ is:

$$I = \sqrt{\frac{P}{Z_0}}$$

**Worked Example:** For a **$52\ \Omega$** coaxial line carrying an input power of **$1{,}872\text{ watts}$**, the RF line current is:
$$I = \sqrt{\frac{1{,}872\text{ W}}{52\ \Omega}} = \sqrt{36} = \mathbf{6\text{ amps}}$$ {{< q "3-64J1" >}}

### 4. Harmonic Attenuation in Decibels
Decibels express power ratios logarithmically via $\text{dB} = 10 \log_{10}(P_1 / P_2)$. Powers of 10 convert directly without a calculator:
- Ratio of $10:1$ ($10^1$) $= \mathbf{10\text{ dB}}$
- Ratio of $100:1$ ($10^2$) $= \mathbf{20\text{ dB}}$
- Ratio of $1{,}000:1$ ($10^3$) $= \mathbf{30\text{ dB}}$
- Ratio of $10{,}000:1$ ($10^4$) $= \mathbf{40\text{ dB}}$

**Worked Example:** Suppose an antenna radiates a **$500\text{-watt}$** fundamental signal alongside a **$0.5\text{-watt}$** second harmonic. To find the harmonic attenuation:
1. Compute the power ratio:
   $$\frac{P_{\text{primary}}}{P_{\text{2nd}}} = \frac{500\text{ W}}{0.5\text{ W}} = 1{,}000 = 10^3$$
2. Convert to decibels:
   $$\text{Attenuation} = 10 \log_{10}(1{,}000) = 10 \times 3 = \mathbf{30\text{ dB}}$$ {{< q "3-64J5" >}}

{{< diagram src="diagrams/e3-kt64/halfwave-vi-and-swr-power.svg" caption="Half-wave dipole voltage and current standing-wave curves alongside worked line current, SWR/net power, and harmonic attenuation examples (3-64J1–3-64J6)." >}}

## Quick Exam Checkpoints

- **Ends vs. center of a half-wave dipole:** At the open ends, current drops to a **minimum** and voltage peaks at a **maximum** {{< q "3-64J4" >}}.
- **Induced receiving voltage:** Terminal voltage on a receiving antenna tracks **received field strength** directly in proportion {{< q "3-64J2" >}}.
- **Best SWR and net power:** A **$1:1$** ratio represents the ideal impedance match {{< q "3-64J3" >}}; subtract reflected power from forward power ($30\text{ W} - 5\text{ W} = 25\text{ W}$) rather than adding them {{< q "3-64J6" >}}.
- **Line current and harmonic dB:** Use $I = \sqrt{P/Z_0}$ for line current ($6\text{ A}$ for $1{,}872\text{ W}$ on $52\ \Omega$) {{< q "3-64J1" >}}, and count the zeros in a power-of-10 ratio ($500 / 0.5 = 1{,}000 \implies 30\text{ dB}$) {{< q "3-64J5" >}}.

{{< pool-quiz >}}
