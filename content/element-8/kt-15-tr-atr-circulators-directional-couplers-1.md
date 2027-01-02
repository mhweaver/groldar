---
title: "TR - ATR - Circulators - Directional Couplers-1"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 15
weight: 15
status: "fact-checked"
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

As introduced in [Marine RADAR Systems]({{< relref "/element-8/kt-01-marine-radar-systems.md" >}}), a single-antenna radar relies on a **duplexer** to route high-power transmit pulses to the scanner while protecting the sensitive receiver front end. Whereas older shipboard radars used gas-filled TR and ATR spark-gap tubes that gradually lost gas pressure and recovery speed, modern radars replace bulky branch-guide tube networks with passive magnetic **ferrite circulators** (paired with solid-state receiver limiters), while using **directional couplers** to sample transmitter power for bench testing and **cylindrical resonant cavities** inside echo boxes and microwave wavemeters.

## Ferrite Circulators as Solid-State RADAR Duplexers

A **3-port ferrite circulator** is a passive, non-reciprocal microwave junction containing a magnetically biased ferrite cylinder at the intersection of three waveguide ports (`Port 1 = Magnetron TX`, `Port 2 = Antenna`, `Port 3 = Receiver`):
- Outgoing microwave pulses entering **Port 1** rotate clockwise out **Port 2** to the antenna while isolating Port 3.
- Returning target echoes entering **Port 2** from the antenna continue clockwise out **Port 3** into the receiver, preventing echoes from wasting into the silent magnetron at Port 1.

The magnetized ferrite cylinder steers microwaves in one direction without moving parts or a power supply through **non-reciprocal differential phase shifting** (counter-rotating mode splitting in a 3-port Y-junction, or Faraday rotation in a 4-port waveguide circulator): waves traveling in one direction experience a different phase shift through the magnetized ferrite than waves traveling in the reverse direction, producing constructive interference at the desired exit port and cancellation at the isolated port.

Four core duplexer principles follow from this architecture:
1. **Role of the ferrite material:** The **ferrite material** in a circulator is used as a **phase shifter** {{< q "8-15B1" >}}.
2. **System location:** A **ferrite circulator** is most commonly used in the **duplexer** portion of a RADAR system {{< q "8-15B3" >}}.
3. **Legacy component replaced:** In the RF section of a RADAR system, a circulator replaces the **TR cell** (covered in [TR - ATR - Circulators - Directional Couplers-2]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}})) and functions as a duplexer {{< q "8-15B4" >}}, usually teamed with a solid-state TR limiter diode to clamp residual leakage.
4. **Core duplexer function:** The **RADAR duplexer/circulator** acts as an electronic switch that allows the use of one antenna for both transmission and reception {{< q "8-15B6" >}}.

## Cylindrical Resonant Cavities and Directional Coupler Power Math

### E-Field and H-Field Geometry in a Circular Resonant Cavity
In a fundamental-mode cylindrical (pillbox) resonant microwave cavity with flat circular end walls (such as a tunable microwave wavemeter or echo box operating in the $\text{TM}_{010}$ mode):
- Electric field lines (**E-lines**) always terminate at right angles ($90^\circ$) on conductive metal surfaces, running straight lengthwise from one flat circular end wall across to the opposite flat end wall. Thus, in a circular resonant cavity with flat ends, the **E-lines** are **perpendicular to the end walls** {{< q "8-15B2" >}}.
- Magnetic field lines (**H-lines**) wrap in closed concentric circles around the central axis, parallel to the flat end walls and parallel to the curved side wall.

### Measuring High-Power Line Wattage With a -30 dB Directional Coupler
Connecting a sensitive 100-milliwatt microwave power meter or spectrum analyzer directly to a 100-watt average (25 kW peak) radar waveguide would destroy the test instrument. Instead, technicians install a calibrated **directional coupler** in the waveguide that samples a known small fraction (such as **$-30\text{ dB}$**) of forward power out a side test port.

Every $10\text{ dB}$ corresponds to a power factor of $10$, so **$-30\text{ dB}$ represents an exact $1{,}000:1$ power attenuation** ($10^{30/10} = 10^3 = 1{,}000$).

**Worked calculation:** A directional coupler has an attenuation of **$-30\text{ dB}$**. A measurement of **$100\text{ milliwatts}$** ($0.100\text{ W}$) at the coupler test port indicates that the actual power on the main waveguide line is:

$$P_{\text{line}} = 0.100\text{ W} \times 1{,}000 = \mathbf{100\text{ watts}}$$ {{< q "8-15B5" >}}

{{< diagram src="diagrams/e8-kt15/circulator-cavity-and-coupler.svg" caption="3-port ferrite circulator duplexer (8-15B1, 8-15B3, 8-15B4, 8-15B6), circular resonant cavity E-lines perpendicular to flat end walls (8-15B2), and -30 dB directional coupler power calculation (8-15B5)." >}}

## Quick Exam Checkpoints

- **Ferrite material vs. circulator assembly:** While the **circulator assembly** functions as an electronic switch (the **duplexer**, replacing the TR cell), the **ferrite material** inside it acts physically as a **phase shifter**.
- **Circular resonant cavity fields:** In a circular resonant cavity with flat ends, **E-lines** run **perpendicular** to the end walls.
- **Milliwatts vs. watts with a -30 dB coupler:** Convert $100\text{ mW} = 0.100\text{ W}$ first before multiplying by $1{,}000$ ($-30\text{ dB}$) to get **$100\text{ watts}$** (not $10{,}000\text{ watts}$).

{{< pool-quiz >}}
