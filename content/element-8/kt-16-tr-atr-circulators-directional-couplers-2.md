---
title: "TR - ATR - Circulators - Directional Couplers-2"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 16
weight: 16
status: "draft"
summary: "Branch waveguide TR and ATR gas-discharge duplexer operation during transmit and receive intervals, plus the DC keep-alive voltage that partially ionizes the TR tube."
questions:
  - "8-16B1"
  - "8-16B2"
  - "8-16B3"
  - "8-16B4"
  - "8-16B5"
  - "8-16B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain gas-discharge TR/ATR radar duplexers)"
---

## Overview & Shipboard Context

Key Topic 16 zooms straight into the classic **gas-discharge TR and ATR waveguide duplexer**—still tested heavily on Element 8 because its quarter-wave impedance switching principles govern both legacy tubes and modern TR-limiter circuits! Understanding what **both tubes** do during the microsecond of transmit, what each tube does during receive, and why a steady DC **keep-alive voltage** sits continuously on the TR tube makes all six questions crystal-clear.

---

## TR Tube vs. ATR Tube During Transmit and Receive

In a branch-type waveguide duplexer, two gas-filled spark-gap resonant cavities sit along side branches of the main waveguide connecting Magnetron, Antenna, and Receiver Mixer:

### During the TRANSMIT Pulse (High-Power Magnetron Burst)
The instant the magnetron blasts kilowatts of microwave energy down the main waveguide, intense electric fields strike arcs across **BOTH** gas-filled tubes simultaneously! Thus, **when a pulse RADAR is radiating, BOTH the TR and ATR tubes are energized (ionized/fired)** {{< q "8-16B2" >}}:
- **TR (Transmit-Receive) Tube Fires:** Short-circuits the entrance to the receiver branch, reflecting the massive transmit pulse cleanly toward the antenna! Specifically, **the TR box protects the receiver from the strong RADAR pulses AND mutes the receiver when the transmitter is on** {{< q "8-16B3" >}}.
- **ATR (Anti-Transmit-Receive) Tube Fires:** Short-circuits its quarter-wave stub so the ATR branch looks like a transparent open circuit to the main waveguide, letting 100% of the magnetron power sail unobstructed out to the antenna!

### During the RECEIVE Interval (Listening for Faint Echoes)
The instant the transmit pulse ends, both gas tubes extinguish (de-ionize) back into open circuits:
- **TR Tube De-ionizes:** Opens the path cleanly so faint microvolt target echoes enter the silicon crystal mixer with minimal loss.
- **ATR Tube De-ionizes:** Without an ATR tube, half of every faint returning target echo would travel down the main waveguide and be absorbed inside the cold, silent magnetron! With the ATR tube extinguished, its quarter-wave stub reflects a **high-impedance block** right across the magnetron branch, steering 100% of the weak received echo straight into the receiver!
  - **The ATR box prevents the received signal from entering the transmitter** {{< q "8-16B1" >}}.
  - **The ATR tube is the device located between the magnetron and the mixer that prevents received signals from entering the magnetron** {{< q "8-16B4" >}}.

---

## The DC Keep-Alive Voltage on the TR Tube (`8-16B5` & `8-16B6`)

Wait—there is one razor-thin vulnerability in a cold gas-filled TR tube: it takes a few precious nanoseconds for a completely un-ionized gas gap to strike an arc when the leading edge of a 25 kW magnetron pulse hits it! During those first nanoseconds, a brief needle-sharp "leakage spike" can slip past the cold TR gap and punch straight into the delicate 3 mA silicon crystal mixer, burning it out!

How do engineers make the TR tube fire instantaneously at the very first nanosecond of every transmit pulse? By applying a continuous steady negative DC bias (typically $-700\text{ to }-1{,}000\text{ V DC}$ through a high-value current-limiting resistor) to a tiny auxiliary ignitor electrode inside the TR cavity—called the **keep-alive voltage**!

That tiny microamp DC glow keeps a small cloud of free ions hovering constantly inside the TR gap (not enough to short out weak received echoes, yet primed like a pilot light so the instant a strong transmit pulse arrives, the TR tube arcs instantly!).

Check both keep-alive exam questions verbatim:
* **Where Applied:** **Technicians supply the keep-alive bias exclusively to the TR tube** {{< q "8-16B5" >}} *(NEVER the ATR tube, crystal detector, or magnetron!)*.
* **What It Does:** **A DC keep-alive potential is applied to a TR tube to make it more sensitive AND partially ionizes the gas in a TR tube** {{< q "8-16B6" >}} *(note: **partially** ionizes—if it *fully* ionized the gas, the TR tube would permanently short out all received echoes!)*.

{{< diagram src="diagrams/e8-kt16/tr-atr-and-keep-alive.svg" caption="Waveguide branch duplexer during transmit (both TR and ATR energized; 8-16B2, 8-16B3) versus receive (ATR blocks magnetron; 8-16B1, 8-16B4), and TR-only DC keep-alive voltage partially ionizing the gas (8-16B5, 8-16B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **TR vs. ATR Exact Distinction (`8-16B1`, `B3`, `B4`):**
  - **TR box** = **protects AND mutes the receiver** during transmit (`8-16B3`), AND gets the **DC keep-alive voltage** (`8-16B5`, `8-16B6`).
  - **ATR box** = **prevents the received signal from entering the transmitter/magnetron** (`8-16B1`, `8-16B4`).
- **Keep-Alive = *PARTIALLY* Ionizes (`8-16B6`):** Pick Choice D (*applied to TR tube to make it more sensitive AND partially ionizes the gas*)—never pick "fully ionizes"!

{{< pool-quiz >}}
