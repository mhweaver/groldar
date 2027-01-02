---
title: "Modulation"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 13
weight: 13
status: "ai-reviewed"
summary: "Line-type marine radar pulse modulators: PFN pulse duration and shape, SCR and thyratron switching, step-up pulse transformer cathode drive, and FCC modulation frequency spec."
questions:
  - "8-13B1"
  - "8-13B2"
  - "8-13B3"
  - "8-13B4"
  - "8-13B5"
  - "8-13B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

In a voice radio, a modulator impresses speech onto a continuous RF carrier. In a marine pulse radar, the **modulator** switches the transmitter sharply on for a fraction of a microsecond and cleanly off during the listening interval. Commercial shipboard radars typically employ a **line-type pulse modulator** pairing a [Pulse Forming Network (PFN)]({{< relref "/element-8/kt-14-pulse-forming-networks-modulation.md" >}}), a fast **thyratron or SCR switch**, and a **step-up pulse transformer**.

## Inside the Line-Type RADAR Pulse Modulator

Inside the transmitter section, the modulator's fundamental job is to supply the **proper high-voltage waveform** to the magnetron {{< q "8-13B6" >}}:

1. **Pulse modulation:** Driving a magnetron cathode from a PFN through a step-up pulse transformer produces **pulse modulation** {{< q "8-13B3" >}}, switching the microwave RF carrier completely on during each brief high-voltage pulse and completely off between pulses.
2. **Pulse shape and width:** Whether the modulator switch is an older gas-filled thyratron tube or a modern solid-state SCR, the switch simply starts the discharge—it does *not* determine how long the pulse lasts. Inside a solid-state RADAR modulator, the **pulse forming network (PFN)** determines transmitted pulse duration {{< q "8-13B1" >}}, shaping both the flat-topped **profile and width** of the magnetron pulse {{< q "8-13B4" >}}.
3. **Modulator switching device:** Switching tens or hundreds of peak amperes at thousands of volts in nanoseconds requires a rugged high-current switch. In a **line-type** modulator, a **latching** switch—either a gas-filled **thyratron** tube or a solid-state **silicon-controlled rectifier (SCR)** {{< q "8-13B5" >}}—fires on a brief trigger and turns itself off automatically when PFN discharge current drops to zero. *(By contrast, a **hard-tube** or modern solid-state modulator using a **non-latching** high-voltage transistor—such as a vacuum-tube switch, IGBT, or MOSFET—must be actively driven on and off to define pulse duration itself.)*

## Typical Modulation Frequency

Classic long-range search radars and AC-line-synchronized low-PRF modulators operate at modulation frequencies between **60 and 500 Hz** {{< q "8-13B2" >}}, giving distant echoes several milliseconds to return before the next pulse fires. *(Note: Short-range marine navigation radars commonly run faster—roughly 500 to 3,000 pulses per second, as covered in [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}}) and [Power, Pulse Width & PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}})—while 60–500 Hz remains the classic low-PRF radar modulation baseline.)*

{{< diagram src="diagrams/e8-kt13/line-type-pulse-modulator.svg" caption="Line-type RADAR pulse modulator schematic showing PFN duration/shape control (8-13B1, 8-13B4), thyratron or SCR switch (8-13B5), step-up pulse transformer cathode pulse modulation (8-13B3, 8-13B6), and the 60–500 Hz modulation frequency range (8-13B2)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Solid-state pulse duration | Set by the pulse forming network (PFN) | {{< q "8-13B1" >}} |
| Modulation frequency range | 60 to 500 Hz (classic low-PRF search baseline) | {{< q "8-13B2" >}} |
| PFN + step-up transformer type | Produces **pulse modulation** | {{< q "8-13B3" >}} |
| Pulse shape and width | Determined by the PFN, not the switch | {{< q "8-13B4" >}} |
| Modulator switching device | **Thyratron** or **SCR** | {{< q "8-13B5" >}} |
| Modulator purpose | Provides the correct waveform to the transmitter | {{< q "8-13B6" >}} |

{{< pool-quiz >}}
