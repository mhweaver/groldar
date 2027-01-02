---
title: "Display System Power Supplies"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 37
weight: 37
status: "fact-checked"
summary: "Switching display PSU chain: raw DC, chopper, 18 kHz inverter, ferrite transformer, +5 V logic, ±12 V analog/sweep, and 17 kV tripler CRT anode."
questions:
  - "8-37D1"
  - "8-37D2"
  - "8-37D3"
  - "8-37D4"
  - "8-37D5"
  - "8-37D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---
Inside the bridge console of a shipboard CRT radar, a dedicated **switching power supply** converts the vessel's AC or DC mains into three distinct voltage tiers: **`+5 V DC`** for digital logic and memory, dual-polarity **`±12 V DC`** for analog video and sweep circuits, and **`17 kV DC`** for the CRT final accelerating anode. Tracing this power chain from raw DC input through the **chopper**, **18 kHz inverter**, and **high-voltage tripler** clarifies both normal operation and fault isolation.

## Display Power Supply Output Rails

A radar display console power supply delivers three distinct output rails to the indicator unit—separate from the transmitter's pulse-forming network (PFN) supply or masthead antenna synchro/resolver excitation (typically 115 V AC at 60/400 Hz or 26 V AC at 400 Hz):

1. **`+5 volts DC`:** Supplies TTL and CMOS digital microprocessors, timing shift registers, and DRAM display memory.
2. **`±12 volts DC`:** Powers dual-rail analog [video amplifiers and sweep deflection circuits]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}}).
3. **`17 kV DC` (CRT HV anode):** Accelerates the electron beam toward the aquadag coating of the [CRT display]({{< relref "/element-8/kt-29-displays.md" >}}), stepping up a roughly 5–6 kV secondary winding through a solid-state diode-capacitor **voltage tripler** {{< q "8-37D6" >}}.

Together, `+5 V DC` logic and `±12 V DC` analog/sweep rails form the console's low-voltage outputs {{< q "8-37D1" >}}, while all three rails—`+5 V DC`, `±12 V DC`, and `17 kV DC`—comprise the full display power supply set {{< q "8-37D2" >}}. Because the CRT glass envelope acts as a large high-voltage capacitor at 17 kV, always discharge the second anode safely before servicing, following the procedures in [Safety]({{< relref "/element-8/kt-50-safety.md" >}}).

## Inside the Switching Supply: Chopper, Inverter, and 18 kHz Frequency

Modern marine radar consoles convert raw shipboard DC into regulated, isolated multi-rail voltages using high-frequency switching rather than bulky 60 Hz iron-core transformers. Immediately after the raw DC bus, the **chopper** acts as an electronic switch feeding the inverter {{< q "8-37D3" >}}. Because a transformer needs changing current rather than steady DC, the **inverter** produces the pulsed DC input applied to the compact ferrite power transformer {{< q "8-37D4" >}}. Commercial CRT radar display supplies commonly switch at **18 kHz** {{< q "8-37D5" >}}—high enough to sit near the upper edge of human hearing (minimizing audible whine on the bridge) while keeping transformer cores small and transistor switching losses low.

{{< diagram src="diagrams/e8-kt37/display-psu-chopper-inverter-tripler.svg" caption="RADAR display switching power supply chain: Raw DC → Chopper → 18 kHz Inverter → Ferrite Transformer branching to +5 V logic, ±12 V analog/sweep, and voltage tripler → 17 kV CRT HV anode (8-37D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Low-voltage display rails | `+5 V DC` for logic and `±12 V DC` for analog/sweep circuits | {{< q "8-37D1" >}} |
| Complete rail set | `+5 V DC`, `±12 V DC`, and `17 kV DC` CRT anode | {{< q "8-37D2" >}} |
| Chopper function | Electronic switch between raw DC output and the inverter | {{< q "8-37D3" >}} |
| Inverter function | Produces pulsed DC input to the power transformer | {{< q "8-37D4" >}} |
| Switching frequency | Commonly operates around 18 kHz | {{< q "8-37D5" >}} |
| Voltage tripler stage | Generates the 17 kV HV anode supply for the CRT | {{< q "8-37D6" >}} |

{{< pool-quiz >}}
