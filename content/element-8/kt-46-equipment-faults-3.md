---
title: "Equipment Faults-3"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 46
weight: 46
status: "fact-checked"
summary: "Silicon mixer crystal diode ohmmeter checks, crystal/TR pair replacement, zero mixer current causes, weak magnetron magnet overcurrent, and missing small targets."
questions:
  - "8-46F1"
  - "8-46F2"
  - "8-46F3"
  - "8-46F4"
  - "8-46F5"
  - "8-46F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

When buoys and small coastal craft disappear from the display while large landmasses remain visible, overall loop sensitivity—transmitted power, IF gain, and front-end tuning—has degraded. Missing small targets most likely point to the **magnetron**, the **IF amplifier**, or **receiver tuning** {{< q "8-46F4" >}}. Component-level checks then isolate whether the fault sits inside the receiver front end or the transmitter magnetron.

## Receiver Front-End Checks

Start on the front-panel crystal current meter. Driven by the local oscillator, a healthy silicon mixer crystal draws roughly $0.5\text{–}3\text{ mA}$ of rectified DC current. When mixer current drops to zero or near zero, trace three coupled front-end stages: **local oscillator drive**, **TR-cell protection**, and the **mixer diode junction** itself {{< q "8-46F6" >}}.

Pulling the silicon mixer crystal (covered in [Mixers]({{< relref "/element-8/kt-20-mixers.md" >}})) confirms whether that point-contact semiconductor diode survived. Tested with an ohmmeter on a high-resistance range so test current stays small enough to spare the delicate junction, a functional crystal reads **low resistance forward** and **high resistance reverse** {{< q "8-46F1" >}} (typically a 10:1 front-to-back ratio or better; nearly equal readings either way indicate a shorted or open junction). Whenever a crystal fails, remember that a sluggish or leaky [TR tube]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}}) often let a high-power magnetron spike slip into the receiver branch—so always replace **both the crystal and the TR tube** together {{< q "8-46F2" >}} to protect the new diode on the very next transmit pulse.

## Transmitter Magnetron Check

If receiver front-end current and crystal readings check good, inspect the transmitter's magnetron meter. As explained in [Magnetrons]({{< relref "/element-8/kt-12-magnetrons.md" >}}), the external permanent magnet bends emitted electrons sideways into cycloidal orbits so they linger in the interaction space and transfer energy into microwave oscillations instead of streaming straight from cathode to anode. Physical shock, overheating, or contact with steel tools can weaken that external field—letting electrons fly straight to the anode like an ordinary vacuum diode so anode current climbs sharply while useful RF output drops.

Accordingly, an increase in magnetron current accompanied by falling output power indicates a **weakening external magnet** {{< q "8-46F3" >}}, and abnormally **high magnetron current** on its own points to a defective external magnetic field {{< q "8-46F5" >}}.

{{< diagram src="diagrams/e8-kt46/mixer-crystal-and-weak-magnet-faults.svg" caption="Microwave bench faults: silicon crystal ohmmeter check and TR pair swap (8-46F1, F2), zero mixer current causes (8-46F6), weak magnetron magnet overcurrent (8-46F3, F5), and missing small targets (8-46F4)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Silicon crystal test | Low resistance in one direction, high resistance in the opposite | {{< q "8-46F1" >}} |
| Failed crystal swap | Replace both the mixer crystal and the protecting TR tube | {{< q "8-46F2" >}} |
| Current up, power down | Signals a weakening external magnetron magnetic field | {{< q "8-46F3" >}} |
| Missing small targets | Check magnetron output, IF amplifier gain, or receiver tuning | {{< q "8-46F4" >}} |
| High magnetron current | Indicates a defective external magnetic field | {{< q "8-46F5" >}} |
| Zero mixer current | Check LO adjustment, TR cell operation, and mixer diode health | {{< q "8-46F6" >}} |

{{< pool-quiz >}}
