---
title: "Voltage, Current and Power Relationships"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 64
weight: 64
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"

---

Along a resonant half-wave wire antenna, RF voltage and current are not uniform from end to end—they form spatial standing waves that dictate where high-voltage end insulators must be placed to prevent RF arcs or burns. On the [transmission line]({{< relref "/element-3/kt-66-transmission-lines.md" >}}) feeding that antenna, directional wattmeters measure forward and reflected power so technicians can evaluate standing wave ratio (SWR), compute line current from [radiation resistance]({{< relref "/element-3/kt-63-antenna-theory.md" >}}) and characteristic impedance, and verify harmonic suppression in decibels.

## Voltage and Current Distribution Along a Half-Wave Antenna

Consider a center-fed **half-wave ($\lambda/2$) dipole** suspended in free space. Because the two outer tips terminate in open air, RF current cannot flow past the ends; **current drops to a minimum (near zero) at the tips** and reaches its maximum at the center feedpoint.

Conversely, alternating electric charge accumulates at the open ends on each half-cycle, so **voltage reaches its maximum at the tips** (hundreds or thousands of volts on a high-power HF dipole, creating an RF burn hazard) and drops to a minimum at the center feedpoint.

| Location on Half-Wave Dipole | RF Current ($I$) | RF Voltage ($E$) | Impedance ($Z = E / I$) |
| :--- | :---: | :---: | :--- |
| **Center Feedpoint** | **Maximum** | **Minimum** | Low (~$73\ \Omega$ in free space) |
| **Outer Wire Ends (Tips)** | **Minimum** (near zero) | **Maximum** (RF burn hazard) | Very High (~$2{,}000\text{–}4{,}000\ \Omega$) |

At the ends of a half-wave antenna, therefore, maximum voltage and minimum current exist compared to the rest of the element {{< q "3-64J4" >}}.

## The Receive Side: Reciprocity and Induced Voltage

Antennas obey reciprocity: the same physical dipole geometry that radiates energy on transmit captures energy on receive. As a passing electromagnetic wave's electric field (measured in microvolts per meter, $\mu\text{V/m}$) sweeps past the conductor, it drives free electrons back and forth to develop an AC voltage at the feedpoint. Doubling the electric field doubles the terminal voltage, so induced voltage on a receiving antenna scales directly with received field strength {{< q "3-64J2" >}}.

## Impedance Match & Power Balance

When a load impedance matches a transmission line's characteristic impedance ($Z_L = Z_0$, such as a $50\ \Omega$ antenna on $50\ \Omega$ coax), no energy reflects toward the transmitter and voltage and current amplitudes remain uniform along the line. That ideal match corresponds to an SWR of **$1:1$**, the best standing wave ratio {{< q "3-64J3" >}}; higher ratios such as `1.5:1`, `3:1`, or `4:1` indicate progressively greater mismatches.

When a mismatch does exist, a directional RF wattmeter reads both forward power ($P_{\text{fwd}}$) traveling toward the antenna and reflected power ($P_{\text{ref}}$) returning toward the transmitter. Neglecting feedline attenuation, the net RF power accepted and radiated by the antenna is their difference ($P_{\text{radiated}} = P_{\text{forward}} - P_{\text{reflected}}$). For example, if a $30\text{-watt}$ transmitter feeds a mismatched antenna that reflects $5\text{ watts}$ back down the line:

$$P_{\text{radiated}} = 30\text{ W} - 5\text{ W} = \mathbf{25\text{ watts}}$$ {{< q "3-64J6" >}}

On a matched line of characteristic impedance $Z_0$ carrying RF power $P$, RMS current follows the RF equivalent of DC power ($P = I^2 R$):

$$I = \sqrt{\frac{P}{Z_0}}$$

For a $52\ \Omega$ coaxial line carrying $1{,}872\text{ watts}$ of input power, the RF line current is:

$$I = \sqrt{\frac{1{,}872\text{ W}}{52\ \Omega}} = \sqrt{36} = \mathbf{6\text{ amps}}$$ {{< q "3-64J1" >}}

## Spectral Purity in Decibels

Beyond moving carrier power to the antenna, commercial stations must suppress unwanted harmonics. Decibels express power ratios logarithmically via $\text{dB} = 10 \log_{10}(P_1 / P_2)$, so powers of 10 convert directly without a calculator: $10:1 = 10\text{ dB}$, $100:1 = 20\text{ dB}$, $1{,}000:1 = 30\text{ dB}$, and $10{,}000:1 = 40\text{ dB}$.

If an antenna radiates a $500\text{-watt}$ fundamental alongside a $0.5\text{-watt}$ second harmonic, the power ratio is $500 / 0.5 = 1{,}000 = 10^3$, giving a harmonic attenuation of:

$$\text{Attenuation} = 10 \log_{10}(1{,}000) = 10 \times 3 = \mathbf{30\text{ dB}}$$ {{< q "3-64J5" >}}

{{< diagram src="diagrams/e3-kt64/halfwave-vi-and-swr-power.svg" caption="Half-wave dipole voltage and current standing-wave curves alongside worked line current, SWR/net power, and harmonic attenuation examples (3-64J1–3-64J6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| RF line current | $I = \sqrt{P/Z_0} = \sqrt{1{,}872 / 52} = 6\text{ A}$ | {{< q "3-64J1" >}} |
| Receiving induced voltage | Proportional to received field strength ($\mu\text{V/m}$) | {{< q "3-64J2" >}} |
| Best SWR | Ideal matched line gives a $1:1$ standing wave ratio | {{< q "3-64J3" >}} |
| Half-wave dipole ends | Maximum RF voltage, minimum RF current | {{< q "3-64J4" >}} |
| Harmonic attenuation in dB | $500\text{ W} / 0.5\text{ W} = 1{,}000 \implies 30\text{ dB}$ | {{< q "3-64J5" >}} |
| Net radiated power | Subtract reflected from forward: $30\text{ W} - 5\text{ W} = 25\text{ W}$ | {{< q "3-64J6" >}} |

{{< pool-quiz >}}
