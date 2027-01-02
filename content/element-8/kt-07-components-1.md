---
title: "Components-1"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 7
weight: 7
status: "fact-checked"
summary: "Microwave front-end block diagram (Fig. 8A1), sample-and-hold circuits, silicon crystal diode handling, and TTL vs. CMOS active pull-up."
questions:
  - "8-7A1"
  - "8-7A2"
  - "8-7A3"
  - "8-7A4"
  - "8-7A5"
  - "8-7A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain microwave crystal diodes, sample-and-hold circuits, and TTL/CMOS outputs)"
---

Inside the marine radar transceiver chassis, the microwave front end bridges high-power transmit waveguide plumbing and sensitive milliwatt receiver stages. Classic X-band and S-band front ends rely on the five-block layout of **Fig. 8A1** and delicate **silicon point-contact crystal diodes**, while modern digital signal-processing stages add **sample-and-hold** analog front ends and **TTL** or **CMOS** logic gates—a hardware survey continued in [Components-2]({{< relref "/element-8/kt-08-components-2.md" >}}).

## Official Exam Diagram: Fig. 8A1 (Blocks 46–50)

**Figure 8A1** maps the five core blocks of a classic marine radar microwave front end (`46` through `50`), linking the transmit-receive switch and AFC attenuator covered here to the [Mixers]({{< relref "/element-8/kt-20-mixers.md" >}}) and [Local Oscillators]({{< relref "/element-8/kt-21-local-oscillators.md" >}}) examined in Subelement C:

| Block # in Fig. 8A1 | RADAR Front-End Component | Signal Role |
| :---: | :--- | :--- |
| **46** | **TR Box (Transmit-Receive Tube)** | Protects the main signal receiver mixer from the high-power magnetron transmit burst |
| **47** | **RF Attenuator** | Steps down a tiny sample of the magnetron transmit pulse so it safely feeds the AFC crystal mixer |
| **48** | **Klystron (Local Oscillator)** | Generates the microwave LO injection frequency feeding both the main signal mixer and the AFC mixer |
| **49** | **Crystal Detector (AFC Mixer)** | Mixes the attenuated magnetron sample (from block 47) with the klystron LO to produce the AFC IF |
| **50** | **Discriminator** | Compares the AFC IF against center IF frequency to produce a DC error voltage steering the klystron repeller |

* **In Fig. 8A1, block 46 represents the TR box** {{< q "8-7A1" >}}.
* **In Fig. 8A1, block 47 represents the RF Attenuator** {{< q "8-7A6" >}}.

{{< diagram src="figures/element8/fig-8a1.png" caption="Official FCC Figure 8A1: Marine RADAR microwave front-end block diagram (blocks 46 through 50). Identify the block referenced by 8-7A1 and 8-7A6 directly from the transmit/duplexer/mixer signal path." >}}

## Silicon Crystal Mixer/Detector Diodes

In classic shipboard radars, microwave echoes arriving out of the waveguide feed directly into a cartridge **silicon point-contact crystal diode** (such as a 1N21 or 1N23) that converts 9.4 GHz microwave energy down to a 30 or 60 MHz IF. Because the semiconductor whisker contact inside a microwave crystal diode is microscopic:

1. **Handling and Operating Fragility:** **Silicon crystals are very sensitive to static electric charges, should be wrapped in conductive lead foil for storage** (shorting both metal end-caps together so static cannot arc across the junction), **and tolerate very low operating currents** {{< q "8-7A4" >}}. Technicians ground themselves to the metal waveguide chassis before pulling or inserting a radar mixer crystal.
2. **Typical Operating Crystal Current:** Under normal local-oscillator drive, **typical current for a silicon crystal used in a RADAR mixer or detector circuit is 3 mA** {{< q "8-7A5" >}} (commonly $0.5\text{–}3\text{ mA}$; exceeding roughly $10\text{–}15\text{ mA}$ can burn out the crystal).

## Sample-and-Hold Circuits & TTL vs. CMOS NAND Gates

### Sample-and-Hold Circuit Architecture
Before a modern digital radar's Analog-to-Digital Converter (ADC) quantizes a fast-changing radar video echo into binary numbers, a **sample-and-hold (S/H)** circuit holds the instantaneous analog voltage steady during the conversion window. A complete sample-and-hold stage requires:
- An **input buffer** (prevents loading the preceding video amplifier),
- An **analog switch** (closes briefly to sample, then opens to hold),
- A low-leakage **holding capacitor** (stores the sampled voltage),
- **Internal amplifiers and output buffer** (very high input impedance so the holding capacitor does not discharge while driving the ADC).

Accordingly, a basic **sample-and-hold circuit combines an analog switch, a holding capacitor, internal amplifiers, and input and output buffers** {{< q "8-7A2" >}}.

### Comparing TTL and CMOS NAND Gates
Standard `74xx` **TTL** NAND gates use a **totem-pole** dual-transistor output stage (an active upper transistor pulls the output high and an active lower transistor pulls it low), while **CMOS** NAND gates use complementary P-channel (active pull-up to $+V_{DD}$) and N-channel (active pull-down to ground) MOSFETs. Thus, **both TTL and CMOS NAND gates share active pull-up output stages** {{< q "8-7A3" >}}. By contrast, standard NAND gates have two active output states rather than a tri-state output; CMOS draws negligible DC input current compared with TTL; and Schottky—not Schmitt—clamping diodes speed up 74S/74LS TTL variants only.

{{< diagram src="diagrams/e8-kt07/sample-hold-and-crystals.svg" caption="Sample-and-hold circuit chain (buffers, switch, holding capacitor, 8-7A2), microwave silicon crystal diode precautions and 3 mA typical current (8-7A4, 8-7A5), and TTL vs. CMOS active pull-up outputs (8-7A3)." >}}

## Quick Exam Checkpoints

- **Fig. 8A1 Blocks 46 and 47:** Block **46** is the **TR box** in the main receiver path {{< q "8-7A1" >}}, and block **47** is the **RF Attenuator** protecting the AFC crystal {{< q "8-7A6" >}}.
- **Sample-and-Hold Elements:** A basic sample-and-hold circuit includes all four parts: an **analog switch, capacitor, amplifiers, and input and output buffers** {{< q "8-7A2" >}}.
- **TTL vs. CMOS NAND Outputs:** Both families feature **active pull-up** output stages {{< q "8-7A3" >}}.
- **Silicon Crystal Care and Current:** Silicon crystals require **static protection, conductive lead-foil storage, and low current operation** {{< q "8-7A4" >}}, with a typical mixer/detector operating current of **3 mA** {{< q "8-7A5" >}}.

{{< pool-quiz >}}
