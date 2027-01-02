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

## Microwave Front-End Architecture (Fig. 8A1, Blocks 46–50)

**Figure 8A1** maps the five core blocks of a classic marine radar microwave front end (`46` through `50`), linking the transmit-receive switch and AFC attenuator covered here to the [Mixers]({{< relref "/element-8/kt-20-mixers.md" >}}) and [Local Oscillators]({{< relref "/element-8/kt-21-local-oscillators.md" >}}) examined in Subelement C:

| Block # in Fig. 8A1 | RADAR Front-End Component | Signal Role | Ref |
| :---: | :--- | :--- | :---: |
| **46** | **TR Box (Transmit-Receive Tube)** | Protects the main signal receiver mixer from the high-power magnetron transmit burst | {{< q "8-7A1" >}} |
| **47** | **RF Attenuator** | Steps down a tiny sample of the magnetron transmit pulse so it safely feeds the AFC crystal mixer | {{< q "8-7A6" >}} |
| **48** | **Klystron (Local Oscillator)** | Generates the microwave LO injection frequency feeding both the main signal mixer and the AFC mixer | — |
| **49** | **Crystal Detector (AFC Mixer)** | Mixes the attenuated magnetron sample (from block 47) with the klystron LO to produce the AFC IF | — |
| **50** | **Discriminator** | Compares the AFC IF against center IF frequency to produce a DC error voltage steering the klystron repeller | — |

{{< diagram src="figures/element8/fig-8a1.png" caption="Official FCC Figure 8A1: Marine RADAR microwave front-end block diagram (blocks 46 through 50). Identify the block referenced by 8-7A1 and 8-7A6 directly from the transmit/duplexer/mixer signal path. (Note: the printed graphic labels the IF amplifier '30 OR 40 MHz'; typical marine radars use 30 or 60 MHz.)" >}}

## Silicon Crystal Mixer/Detector Diodes

In classic shipboard radars, microwave echoes arriving out of the waveguide feed directly into a cartridge **silicon point-contact crystal diode** (such as a 1N21 or 1N23) that converts 9.4 GHz microwave energy down to a 30 or 60 MHz IF. Because the semiconductor whisker contact inside a microwave crystal diode is microscopic:

1. **Handling and operating fragility:** Silicon crystals are sensitive to **static electric charges**, should be wrapped in **conductive lead foil** for storage (shorting both metal end-caps together so static cannot arc across the junction), and tolerate only **low operating currents** {{< q "8-7A4" >}}. Technicians ground themselves to the metal waveguide chassis before pulling or inserting a radar mixer crystal.
2. **Typical operating current:** Under normal local-oscillator drive, typical mixer or detector current for a silicon crystal is **3 mA** {{< q "8-7A5" >}} (commonly $0.5\text{–}3\text{ mA}$; exceeding roughly $10\text{–}15\text{ mA}$ can burn out the crystal).

## Sample-and-Hold Front Ends

Once echoes are detected down to baseband video, modern digital radars bridge the analog receiver to binary processing through a **sample-and-hold (S/H)** stage. Before an Analog-to-Digital Converter (ADC) quantizes a fast-changing radar video echo into binary numbers, the S/H circuit holds the instantaneous analog voltage steady during the conversion window using four essential elements:
- An **input buffer** (prevents loading the preceding video amplifier),
- An **analog switch** (closes briefly to sample, then opens to hold),
- A low-leakage **holding capacitor** (stores the sampled voltage),
- **Internal amplifiers** and an **output buffer** (very high input impedance so the holding capacitor does not discharge while driving the ADC).

Together, a basic sample-and-hold circuit combines an **analog switch**, a **holding capacitor**, **internal amplifiers**, and **input/output buffers** {{< q "8-7A2" >}}.

## TTL vs. CMOS Output Stages

Downstream of the ADC, the digitized video and control signals pass into standard digital logic families. Classic `74xx` **TTL** NAND gates use a **totem-pole** dual-transistor output stage (an active upper transistor pulls the output high and an active lower transistor pulls it low), while **CMOS** NAND gates use complementary P-channel (active pull-up to $+V_{DD}$) and N-channel (active pull-down to ground) MOSFETs. Both TTL and CMOS NAND gates therefore share **active pull-up** output stages {{< q "8-7A3" >}}. By contrast, standard NAND gates have two active output states rather than a tri-state output; CMOS draws negligible DC input current compared with TTL; and Schottky—not Schmitt—clamping diodes speed up 74S/74LS TTL variants only.

{{< diagram src="diagrams/e8-kt07/sample-hold-and-crystals.svg" caption="Sample-and-hold circuit chain (buffers, switch, holding capacitor, 8-7A2), microwave silicon crystal diode precautions and 3 mA typical current (8-7A4, 8-7A5), and TTL vs. CMOS active pull-up outputs (8-7A3)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Fig. 8A1 block 46 | TR box protecting the main receiver path | {{< q "8-7A1" >}} |
| Sample-and-hold parts | Analog switch, capacitor, amplifiers, input and output buffers | {{< q "8-7A2" >}} |
| TTL vs. CMOS NAND outputs | Both use active pull-up output stages | {{< q "8-7A3" >}} |
| Silicon crystal handling | Static-sensitive; store in lead foil; low operating current | {{< q "8-7A4" >}} |
| Typical crystal current | About 3 mA in radar mixer/detector service | {{< q "8-7A5" >}} |
| Fig. 8A1 block 47 | RF Attenuator protecting the AFC crystal | {{< q "8-7A6" >}} |

{{< pool-quiz >}}
