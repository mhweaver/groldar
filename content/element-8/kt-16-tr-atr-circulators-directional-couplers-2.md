---
title: "TR - ATR - Circulators - Directional Couplers-2"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 16
weight: 16
status: "ai-reviewed"
summary: "Branch waveguide TR and ATR gas-discharge duplexer operation during transmit and receive intervals, plus the DC keep-alive voltage that partially ionizes the TR tube."
questions:
  - "8-16B1"
  - "8-16B2"
  - "8-16B3"
  - "8-16B4"
  - "8-16B5"
  - "8-16B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

While solid-state [ferrite circulators]({{< relref "/element-8/kt-15-tr-atr-circulators-directional-couplers-1.md" >}}) perform antenna switching in modern radars, classic **gas-discharge TR and ATR waveguide duplexers** (introduced in [Marine RADAR Systems]({{< relref "/element-8/kt-01-marine-radar-systems.md" >}})) remain fundamental to Element 8 because their quarter-wave impedance switching principles govern both legacy gas tubes and modern TR-limiter protection circuits. Tracing how both tubes operate during transmit and receive, along with the role of the DC **keep-alive voltage**, clarifies how a shared waveguide protects the receiver without losing weak echoes.

## TR Tube vs. ATR Tube During Transmit and Receive

In a branch-type waveguide duplexer, two gas-filled spark-gap resonant cavities sit along side branches of the main waveguide connecting the magnetron, antenna, and receiver mixer.

### During the Transmit Pulse
The instant the magnetron sends kilowatts of microwave energy down the main waveguide, intense electric fields strike arcs across *both* gas-filled tubes simultaneously. Thus, when a pulse RADAR is radiating, **both the TR and ATR tubes are energized** {{< q "8-16B2" >}}:
- **TR (Transmit-Receive) tube fires:** Short-circuits the entrance to the receiver branch, reflecting the high-power transmit pulse toward the antenna. Specifically, the **TR box** protects the receiver from strong RADAR pulses and mutes the receiver while the transmitter is on {{< q "8-16B3" >}}.
- **ATR (Anti-Transmit-Receive) tube fires:** Short-circuits the entrance of its quarter-wave cavity so the ATR branch presents a transparent low impedance in series with the main waveguide, allowing full magnetron power to pass unobstructed to the antenna.

### During the Receive Interval
Once the transmit pulse ends, both gas tubes de-ionize back into open circuits:
- **TR tube de-ionizes:** Opens the receiver branch cleanly so faint microvolt target echoes enter the silicon crystal mixer with minimal loss.
- **ATR tube de-ionizes:** Without an ATR tube, a large share of every returning echo would travel down the main waveguide and be absorbed inside the idle magnetron. With the ATR tube extinguished, its shorted quarter-wave cavity reflects a **high-impedance block** between the magnetron and mixer—steering returning echoes into the receiver and preventing them from entering the transmitter {{< q "8-16B1" >}} {{< q "8-16B4" >}}.

## The DC Keep-Alive Voltage on the TR Tube

A cold, un-ionized TR gas tube requires a few nanoseconds to strike an arc when the leading edge of a 25 kW magnetron pulse arrives. During those first nanoseconds, a brief high-voltage leakage spike can slip past the cold gap and damage the delicate silicon crystal mixer.

To make the TR tube fire at the very first instant of every transmit pulse, a continuous negative DC bias (typically $-700\text{ to }-1{,}000\text{ V DC}$ through a high-value current-limiting resistor) is applied to a small auxiliary ignitor electrode inside the TR cavity—called the **keep-alive voltage**. That microamp DC glow maintains a small cloud of free ions continuously inside the TR gap (not enough to short out weak received echoes, yet primed so the tube arcs immediately when transmit energy arrives):
* **Where applied:** Keep-alive bias is supplied exclusively to the **TR tube** {{< q "8-16B5" >}} (never to the ATR tube, crystal detector, or magnetron).
* **Function:** A DC keep-alive potential increases sensitivity and **partially ionizes** the gas inside the TR tube {{< q "8-16B6" >}} (full ionization would permanently short out received echoes).

{{< diagram src="diagrams/e8-kt16/tr-atr-and-keep-alive.svg" caption="Waveguide branch duplexer during transmit (both TR and ATR energized; 8-16B2, 8-16B3) versus receive (ATR blocks magnetron; 8-16B1, 8-16B4), and TR-only DC keep-alive voltage partially ionizing the gas (8-16B5, 8-16B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| ATR box role (general) | Prevents received signals from entering the transmitter | {{< q "8-16B1" >}} |
| State while radiating | **Both** TR and ATR tubes are energized | {{< q "8-16B2" >}} |
| TR box role | Protects and mutes the receiver during transmit | {{< q "8-16B3" >}} |
| Device between magnetron & mixer | ATR box blocks echoes from entering the magnetron | {{< q "8-16B4" >}} |
| Keep-alive destination | Applied exclusively to the **TR tube** | {{< q "8-16B5" >}} |
| Keep-alive ionization level | **Partially ionizes** the gas (never fully) | {{< q "8-16B6" >}} |

{{< pool-quiz >}}
