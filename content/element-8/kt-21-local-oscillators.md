---
title: "Local Oscillators"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 21
weight: 21
status: "fact-checked"
summary: "RADAR receiver local oscillators: reflex klystron (Fig. 8A1 Block 48) and Gunn diode, coarse cavity tuning, and fine repeller voltage AFC tracking."
questions:
  - "8-21C1"
  - "8-21C2"
  - "8-21C3"
  - "8-21C4"
  - "8-21C5"
  - "8-21C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

Because a high-power marine magnetron shifts slightly in operating frequency with warm-up, ambient temperature, and antenna load SWR, the receiver's microwave **Local Oscillator (LO)** must track every magnetron drift automatically so the beat difference remains centered inside the 30 MHz or 60 MHz IF passband. Building on the device physics introduced in [Components - 2]({{< relref "/element-8/kt-08-components-2.md" >}}), this chapter examines the two primary radar local oscillator devices (**reflex klystron** and **Gunn diode**), locates **Block 48 in Fig. 8A1**, and traces how the discriminator error voltage steers the klystron's repeller.

## Klystron & Gunn Diode Local Oscillators

In a classic tube-based shipboard radar, the local oscillator is a low-power, single-cavity **reflex klystron** {{< q "8-21C2" >}}. Modern solid-state units replace that glass-and-metal tube with a compact **Gunn diode** cavity oscillator, so radars in service rely on **either a klystron or a Gunn diode** as the local oscillator {{< q "8-21C4" >}} (never a thyratron, which is a high-power modulator switch). On the five-block front-end schematic introduced in [Components - 1]({{< relref "/element-8/kt-07-components-1.md" >}}), **Fig. 8A1 block 48** marks that **klystron local oscillator** feeding both the main crystal mixer and the AFC mixer {{< q "8-21C3" >}}.

## Coarse Cavity Tuning vs. Fine Repeller AFC

As introduced at the device-physics level in [Components - 2]({{< relref "/element-8/kt-08-components-2.md" >}}), a reflex klystron separates wide mechanical alignment from narrow electronic tracking: **large frequency changes** (tens to hundreds of MHz, during bench setup) adjust the physical **resonant cavity size** via a tuning screw that flexes one wall, whereas **small frequency changes** (typically a few tens of MHz, fast and drift-free) vary the DC **repeller voltage** to shift electron turnaround time {{< q "8-21C6" >}}. *(In solid-state Gunn-diode LOs—which have no repeller—coarse tuning still adjusts the resonant cavity, while electronic AFC fine-tuning uses a **varactor diode** inside the cavity or small adjustments to DC bias voltage.)*

Because manual fine tuning cannot chase magnetron warm-up drift at sea, the **AFC circuit** continuously holds the LO on frequency {{< q "8-21C5" >}}. Inside that closed loop (traced step-by-step in [Automatic Frequency Control - AFC]({{< relref "/element-8/kt-24-automatic-frequency-control-afc.md" >}})), the discriminator feeds its DC error voltage directly to the klystron's **repeller (reflector)** {{< q "8-21C1" >}}, keeping the beat difference locked on the 30 MHz or 60 MHz IF center.

{{< diagram src="diagrams/e8-kt21/radar-lo-klystron-gunn-afc.svg" caption="Reflex klystron local oscillator cross-section (Fig. 8A1 Block 48) contrasting coarse resonant cavity tuning with fine AFC repeller voltage control, alongside Gunn diode solid-state option (8-21C1–8-21C6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| AFC feedback target | Discriminator steers klystron **repeller (reflector)** | {{< q "8-21C1" >}} |
| Classic radar LO | Single-cavity **reflex klystron** | {{< q "8-21C2" >}} |
| Fig. 8A1 block 48 | **Klystron** local oscillator | {{< q "8-21C3" >}} |
| Valid LO device pair | **Klystron** and **Gunn diode** (not thyratron) | {{< q "8-21C4" >}} |
| Circuit locking LO on freq | **AFC circuit** tracks magnetron drift | {{< q "8-21C5" >}} |
| Coarse vs. fine tuning | **Cavity size** = large; **repeller voltage** = small | {{< q "8-21C6" >}} |

{{< pool-quiz >}}
