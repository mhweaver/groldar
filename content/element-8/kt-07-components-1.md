---
title: "Components-1"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 7
weight: 7
status: "draft"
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

## Overview & Shipboard Context

Key Topic 7 moves inside the radar transceiver chassis—introducing the famous five-block microwave front-end diagram (**Fig. 8A1**, which reappears repeatedly across Element 8!), examining the ultra-delicate **silicon crystal mixer/detector diodes** used in classic X-band and S-band receivers, breaking down the **sample-and-hold** analog-to-digital front-end circuit in modern digital radars, and comparing **TTL vs. CMOS NAND gate** output stages.

---

## Mastering Official Exam Diagram: Fig. 8A1 (Blocks 46–50)

**Figure 8A1** is one of the highest-value diagrams in all of Element 8—it is tested five separate times across Subelements A and C! Memorize all five numbered blocks (`46` through `50`) together right now and you lock in five exam questions at once:

| Block # in Fig. 8A1 | RADAR Front-End Component | Signal Role | Tested In |
| :---: | :--- | :--- | :---: |
| **46** | **TR Box (Transmit-Receive Tube)** | Protects the main signal receiver mixer from the high-power magnetron transmit burst | **`8-7A1`** |
| **47** | **RF Attenuator** | Steps down a tiny sample of the magnetron's massive transmit pulse so it safely feeds the AFC crystal mixer without burning it out! | **`8-7A6`** |
| **48** | **Klystron (Local Oscillator)** | Generates the microwave LO injection frequency feeding both the main signal mixer and the AFC mixer | `8-21C3` |
| **49** | **Crystal Detector (The Mixer)** | Mixes incoming microwave target echoes with the klystron LO to produce the 30/60 MHz IF | `8-20C5` |
| **50** | **Discriminator** | Compares the AFC IF against center IF frequency to produce a DC error voltage steering the klystron repeller | `8-24C6` |

Check the two Key Topic 7 questions directly:
* **In Fig. 8A1, block 46 represents the TR box** {{< q "8-7A1" >}}.
* **In Fig. 8A1, block 47 represents the RF Attenuator** {{< q "8-7A6" >}}.

{{< diagram src="figures/element8/fig-8a1.png" caption="Official FCC Figure 8A1: Marine RADAR microwave front-end block diagram (blocks 46 through 50). Identify the block referenced by 8-7A1 and 8-7A6 directly from the transmit/duplexer/mixer signal path." >}}

---

## Silicon Crystal Mixer/Detector Diodes: Delicate Microwave Jewels

In classic shipboard radars, microwave echoes arriving straight out of the waveguide feed directly into a tiny cartridge **silicon point-contact crystal diode** (such as a 1N21 or 1N23) that converts 9.4 GHz microwave energy down to a 30 or 60 MHz IF! Because the semiconductor whisker contact inside a microwave crystal diode is microscopic:

1. **Handling & Operating Fragility (`8-7A4`):** **Silicon crystals are very sensitive to static electric charges, should be wrapped in lead (conductive) foil for storage** (shorting both metal end-caps together so static can never arc across the junction!), **and tolerate very low currents**—so choose **All of these** {{< q "8-7A4" >}}! *(Always ground yourself and touch the metal waveguide chassis with your hand before pulling or inserting a radar mixer crystal!)*
2. **Typical Operating Crystal Current (`8-7A5`):** Even under normal full local-oscillator drive, **typical current for a silicon crystal used in a RADAR mixer or detector circuit is 3 mA** {{< q "8-7A5" >}} (typically $0.5\text{–}3\text{ mA}$—exceeding ~10–15 mA quickly ruins or burns out the crystal!).

---

## Sample-and-Hold Circuits & TTL vs. CMOS NAND Gates

### 1. Sample-and-Hold Circuit Architecture (`8-7A2`)
Before a modern digital radar's Analog-to-Digital Converter (ADC) can quantize a fast-changing radar video echo cleanly into binary numbers, a **sample-and-hold (S/H)** circuit freezes the instantaneous analog voltage rock-steady during the conversion window! A complete practical sample-and-hold stage requires:
- An **input buffer** (prevents loading the preceding video amplifier),
- An **analog switch** (closes briefly to sample, then opens to hold),
- A precision low-leakage **holding capacitor** (stores the sampled voltage),
- **Amplifiers / output buffer** (very high input impedance so the holding capacitor doesn't drain away while feeding the ADC!).

Accordingly, a standard **sample-and-hold stage combines an analog switch, a holding capacitor, internal amplifiers, and input/output buffers** {{< q "8-7A2" >}}.

### 2. Comparing TTL and CMOS NAND Gates (`8-7A3`)
Standard `74xx` **TTL** NAND gates use a **totem-pole** dual-transistor output stage (an active upper transistor pulls the output HIGH, an active lower transistor pulls it LOW), while **CMOS** NAND gates use complementary P-channel (active pull-up to $+V_{DD}$) and N-channel (active pull-down to ground) MOSFETs! Thus, **both TTL and CMOS NAND gates share active pull-up output stages** {{< q "8-7A3" >}}. *(Notice why the other choices fail: standard NAND gates have 2 output states, not 3-state tri-state outputs; CMOS draws practically zero DC input current compared to TTL; and Schottky—not "Schmitt"—diodes speed up 74S/74LS TTL only!)*

{{< diagram src="diagrams/e8-kt07/sample-hold-and-crystals.svg" caption="Sample-and-hold circuit chain (buffers, switch, holding capacitor, 8-7A2), microwave silicon crystal diode precautions and 3 mA typical current (8-7A4, 8-7A5), and TTL vs. CMOS active pull-up outputs (8-7A3)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Fig. 8A1 Blocks `46` and `47` (`8-7A1`, `8-7A6`):** **46 = TR box** (main RX path); **47 = RF Attenuator** (AFC sample path protecting the AFC crystal!).
- **Complete Sample-and-Hold List (`8-7A2`):** Don't stop at Choice B—pick the complete Choice D (**analog switch, capacitor, amplifiers, and input and output buffers**).
- **Crystal Mixer Current (`8-7A5`):** Tiny current—**3 mA** (never 15, 50, or 100 mA!).

{{< pool-quiz >}}
