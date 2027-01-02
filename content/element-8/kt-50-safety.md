---
title: "Safety"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 50
weight: 50
status: "fact-checked"
summary: "Shipboard RADAR technician safety: discharging HV capacitors, flammable cargo clearance, CRT implosion PPE, and ESD grounding against latent failures."
questions:
  - "8-50F1"
  - "8-50F2"
  - "8-50F3"
  - "8-50F4"
  - "8-50F5"
  - "8-50F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

Servicing shipboard radar equipment involves four serious hazards: lethal charge stored in high-voltage capacitors, explosive glass implosion from vacuum CRTs, RF-induced ignition near flammable cargo, and electrostatic discharge (ESD) capable of causing immediate or delayed failures in solid-state circuitry. These marine radar precautions build directly on the general RF exposure and electrical shop standards in [Radiation Exposure]({{< relref "/element-3/kt-99-radiation-exposure.md" >}}) and [Safety Steps]({{< relref "/element-3/kt-100-safety-steps.md" >}}).

## 1. High-Voltage Capacitors and RF Cargo Ignition Hazards

* **Discharging high-voltage capacitors:** Even after main power is switched off and fuses are pulled, oil-filled filter capacitors, pulse-forming network capacitors, and the CRT glass envelope itself (which behaves as a high-voltage capacitor) can hold lethal kilovolt charges for hours—and rebuild partial voltage through dielectric absorption. When repairing or adjusting radar equipment, **always discharge all high-voltage capacitors to ground** {{< q "8-50F3" >}} using an insulated high-voltage grounding probe before touching internal circuits.
* **Explosives and flammable cargo clearance:** A high-power shipboard radar beam induces RF currents on nearby deck cranes, steel rigging, and fuel transfer lines that can generate sparks across pipe joints or initiate blasting caps. Before testing a radar transmitter, **verify that no explosives or flammable cargo (such as fuel oil, LNG, or munitions) are being loaded** {{< q "8-50F2" >}}.

## 2. Cathode Ray Tube (CRT) Implosion Safety

A large glass radar CRT encloses a high vacuum, placing thousands of pounds of atmospheric pressure inward across the glass funnel.
* **Hazard of dropping a CRT:** If the fragile neck cracks or the faceplate strikes a hard surface, atmospheric pressure collapses the evacuated envelope violently inward and throws sharp phosphor-coated glass fragments outward—so **a dropped CRT may implode, causing injury to personnel and damage to equipment** {{< q "8-50F5" >}}.
* **Mandatory personal protective equipment:** Never lift a CRT by its thin neck or set it on an unpadded metal bench. After safely discharging the high-voltage **second** (ultor) anode to chassis ground, **wear heavy protective gloves and safety goggles** while removing a CRT from its operating casing {{< q "8-50F4" >}}.

## 3. Electrostatic Discharge (ESD): Latent Reliability Threat at Sea

Human skin generally does not feel an electrostatic discharge below roughly 3,000 volts, whereas CMOS processors, gallium-arsenide microwave FETs, and radar DSP boards can suffer oxide breakdown from 50 to 100 volts.

1. **Immediate and delayed ESD failures:** A minor static discharge does not always disable an integrated circuit immediately on the bench. Partial oxide damage can pass initial checks and fail unpredictably weeks or months later when the vessel is navigating in dense fog. Accordingly, **ESD damage may cause immediate circuit failures, as well as delayed failures later when the radar set is critically needed** {{< q "8-50F1" >}}.
2. **Pre-service ESD grounding:** Before handling, pulling, or probing solid-state radar circuit boards, **verify that anti-static work surfaces and ESD grounding straps are properly connected** to protect sensitive components from electrostatic discharge {{< q "8-50F6" >}}.

{{< diagram src="diagrams/e8-kt50/radar-technician-safety-pillars.svg" caption="Shipboard RADAR technician safety: discharging HV capacitors to ground (8-50F3), checking flammable/explosive cargo (8-50F2), CRT implosion PPE (8-50F4, F5), and ESD grounding against latent failures (8-50F1, F6)." >}}

## Quick Exam Checkpoints

- **High-voltage and cargo safety:** Always **discharge all high-voltage capacitors to ground** before servicing {{< q "8-50F3" >}}, and confirm **no explosives or flammable cargo are being loaded** before testing a radar transmitter {{< q "8-50F2" >}}.
- **CRT implosion precautions:** A dropped CRT **may implode**, harming workers and equipment {{< q "8-50F5" >}}; discharge the **second** (ultor) anode rather than the first anode, and **wear heavy gloves and safety goggles** when removing a CRT from its casing {{< q "8-50F4" >}}.
- **ESD protection:** Static shocks do not have to be felt to be destructive—ESD causes **both immediate failures and delayed failures later when the radar is critically needed** {{< q "8-50F1" >}}, so always **verify anti-static surfaces and ESD grounding straps are connected** before servicing solid-state boards {{< q "8-50F6" >}}.

{{< pool-quiz >}}
