---
title: "TR - ATR - Circulators - Directional Couplers-1"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 15
weight: 15
status: "draft"
summary: "Non-reciprocal ferrite circulator duplexers as phase shifters replacing TR cells, cylindrical cavity E/H-field geometry, and -30 dB directional coupler power sampling."
questions:
  - "8-15B1"
  - "8-15B2"
  - "8-15B3"
  - "8-15B4"
  - "8-15B5"
  - "8-15B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles & Module 18 — Radar Principles (public domain)"
  - "Original engineering synthesis (public-domain microwave ferrite circulators, resonant cavities, and directional couplers)"
---

## Overview & Shipboard Context

Older shipboard radars relied on delicate gas-filled TR and ATR spark-gap tubes to share a single antenna between transmitter and receiver—tubes that gradually lost gas pressure, degraded recovery time, and had to be replaced periodically. Modern marine radars replaced bulky branch-guide TR/ATR tube networks with compact, solid-state magnetic **ferrite circulators** (paired with a passive receiver limiter), while using **directional couplers** to sample transmitter power safely for bench testing and **cylindrical resonant cavities** inside echo boxes and microwave wavemeters.

---

## Ferrite Circulators as Solid-State RADAR Duplexers

A **3-port ferrite circulator** is a passive, non-reciprocal microwave junction containing a magnetically biased ferrite cylinder right at the intersection of three waveguide ports (`Port 1 = Magnetron TX`, `Port 2 = Antenna`, `Port 3 = Receiver`):
- Outgoing microwave pulses entering **Port 1** rotate clockwise straight out **Port 2** to the antenna (blocking energy from leaking into Port 3!).
- Returning target echoes entering **Port 2** from the antenna continue clockwise straight out **Port 3** into the receiver (preventing echoes from wasting into the silent magnetron at Port 1!).

How does the magnetized ferrite cylinder steer microwaves strictly one way around the junction without any moving parts or power supply? Through **non-reciprocal Faraday rotation / differential phase shifting**: microwave waves traveling in one direction experience a different phase shift through the magnetized ferrite than waves traveling in the reverse direction, creating constructive interference at the desired exit port and destructive cancellation at the isolated port!

Master all four Element 8 circulator questions:
1. **Physical Role of the Ferrite Material (`8-15B1`):** **The ferrite material in a circulator is used as a phase shifter** {{< q "8-15B1" >}}.
2. **Where It Lives in the RADAR (`8-15B3`):** **A ferrite circulator is most commonly used in the duplexer portion of a RADAR system** {{< q "8-15B3" >}}.
3. **What Legacy Component It Replaces (`8-15B4`):** **In the RF section of a RADAR system, a circulator replaces the TR cell and functions as a duplexer** {{< q "8-15B4" >}} (usually teamed with a solid-state TR limiter diode to clamp the tiny ~20 dB leakage spike!).
4. **Core Definition (`8-15B6`):** **The purpose or function of the RADAR duplexer/circulator is as an electronic switch that allows the use of one antenna for both transmission and reception** {{< q "8-15B6" >}}.

---

## Cylindrical Resonant Cavities & Directional Coupler Power Math

### 1. E-Field and H-Field Geometry in a Circular Resonant Cavity (`8-15B2`)
In a fundamental-mode cylindrical (pillbox) resonant microwave cavity with flat circular end walls (such as a tunable microwave wavemeter or echo box operating in the $\text{TM}_{010}$ mode):
- Electric field lines (**E-lines**) always terminate at exact $90^\circ$ right angles on conductive metal surfaces—running straight lengthwise from one flat circular end wall across to the opposite flat end wall! Therefore, **in a circular resonant cavity with flat ends, the E-lines are perpendicular to the end walls** {{< q "8-15B2" >}}.
- Magnetic field lines (**H-lines**) wrap in closed concentric circles around the central axis, *parallel* to the flat end walls and parallel to the curved side wall!

### 2. Measuring High-Power Line Wattage With a `-30 dB` Directional Coupler (`8-15B5`)
You can never plug a sensitive 100-milliwatt microwave power meter or spectrum analyzer directly into a 100-watt average / 25 kW peak radar waveguide without blowing it to smithereens! Instead, technicians bolt a calibrated **directional coupler** into the waveguide that samples a known tiny fraction (e.g., **$-30\text{ dB}$**) of forward power out a side test port.

Recall the exact decibel power rule: every $10\text{ dB}$ is a factor of $10\times$, so **$-30\text{ dB}$ is an exact $1{,}000:1$ power attenuation** ($10^{30/10} = 10^3 = 1{,}000$)!

**Worked Exam Problem (`8-15B5`):** A directional coupler has an attenuation of **$-30\text{ dB}$**. A measurement of **$100\text{ milliwatts}$** ($0.100\text{ W}$) at the coupler test port indicates the actual power on the main waveguide line is:

$$P_{\text{line}} = 0.100\text{ W} \times 1{,}000 = \mathbf{100\text{ watts}}$$ {{< q "8-15B5" >}}

{{< diagram src="diagrams/e8-kt15/circulator-cavity-and-coupler.svg" caption="3-port ferrite circulator duplexer (8-15B1, 8-15B3, 8-15B4, 8-15B6), circular resonant cavity E-lines perpendicular to flat end walls (8-15B2), and -30 dB directional coupler power calculation (8-15B5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Ferrite = Phase Shifter (`8-15B1`):** Do not pick "electric switch" for the *ferrite material itself*—while the *circulator assembly* acts as an electronic switch (`8-15B6`), the **ferrite material** inside it operates physically as a **phase shifter** (`8-15B1`)!
- **Milliwatts vs. Watts in `8-15B5`:** Convert $100\text{ mW} = 0.1\text{ W}$ FIRST before multiplying by $1{,}000$ ($-30\text{ dB}$) $\implies 0.1 \times 1{,}000 = \mathbf{100\text{ watts}}$ (not `10,000 watts`!).

{{< pool-quiz >}}
