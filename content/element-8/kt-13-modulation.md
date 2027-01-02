---
title: "Modulation"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 13
weight: 13
status: "fact-checked"
summary: "Line-type marine radar pulse modulators: PFN pulse duration and shape, SCR and thyratron switching, step-up pulse transformer cathode drive, and FCC modulation frequency spec."
questions:
  - "8-13B1"
  - "8-13B2"
  - "8-13B3"
  - "8-13B4"
  - "8-13B5"
  - "8-13B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain line-type radar pulse modulators)"
---

In a voice radio, a modulator impresses speech onto a continuous RF carrier. In a marine pulse radar, the **modulator** in the transmitter section provides the correct high-voltage waveform to the magnetron {{< q "8-13B6" >}}, switching it sharply on for a fraction of a microsecond and cleanly off during the listening interval. Commercial shipboard radars typically employ a **line-type pulse modulator** pairing a [Pulse Forming Network (PFN)]({{< relref "/element-8/kt-14-pulse-forming-networks-modulation.md" >}}), a fast **thyratron or SCR switch**, and a **step-up pulse transformer**.

## Inside the Line-Type RADAR Pulse Modulator

Trace the hardware path of a line-type marine radar modulator:

1. **Pulse modulation:** When a shipboard RADAR uses a PFN driving a magnetron cathode through a step-up pulse transformer, the result is **pulse modulation** {{< q "8-13B3" >}}, switching the microwave RF carrier completely on during each brief high-voltage pulse and completely off between pulses.
2. **Pulse shape and width:** Whether the modulator switch is an older gas-filled thyratron tube or a modern solid-state SCR, the switch simply starts the discharge—it does *not* determine how long the pulse lasts. Inside a solid-state RADAR modulator, the **pulse forming network (PFN)** sets the transmitted pulse duration {{< q "8-13B1" >}}, and in a pulse-modulated magnetron, the PFN determines both the shape and width of the pulse {{< q "8-13B4" >}}.
3. **Modulator switching device:** Switching tens or hundreds of peak amperes at thousands of volts in nanoseconds requires a rugged high-current latching switch that closes on a small trigger pulse and turns itself off once the PFN finishes discharging to zero. Either a **thyratron** or a **silicon-controlled rectifier (SCR)** may act as the modulator switch in a RADAR system {{< q "8-13B5" >}}. Earlier high-power shipboard radars used hydrogen thyratrons (gas-filled triode switching tubes), whereas modern solid-state modulators use high-voltage SCRs, IGBTs, or MOSFETs.

## Typical RADAR Modulation Frequency

In the 2009 FCC Element 8 Question Pool, the typical modulation frequency range for most RADAR systems is given as **60 to 500 Hz** {{< q "8-13B2" >}}.

While short-range marine navigation radars often use higher pulse repetition rates of 500 to 3,000 pps (discussed in [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}}) and [Power, Pulse Width & PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}})), classic long-range search radars and AC-line-synchronized low-PRF modulators operate in the **60 to 500 Hz** range. Note that the alternative ranges in that pool question start at 1,000 Hz and above, which exceed typical low-PRF search radar modulation rates.

{{< diagram src="diagrams/e8-kt13/line-type-pulse-modulator.svg" caption="Line-type RADAR pulse modulator schematic showing PFN duration/shape control (8-13B1, 8-13B4), thyratron or SCR switch (8-13B5), step-up pulse transformer cathode pulse modulation (8-13B3, 8-13B6), and the 60–500 Hz pool frequency specification (8-13B2)." >}}

## Quick Exam Checkpoints

- **PFN vs. modulator switch:** The **thyratron or SCR** acts as the **modulator switch**, while the **Pulse Forming Network (PFN)** determines the **pulse shape, width, and duration**.
- **Modulation type and purpose:** A PFN driving a magnetron through a step-up pulse transformer produces **pulse modulation**, supplying the proper high-voltage waveform to the transmitter.
- **Typical modulation frequency:** In the Element 8 pool, typical RADAR modulation frequency is **60 to 500 Hz**.

{{< pool-quiz >}}
