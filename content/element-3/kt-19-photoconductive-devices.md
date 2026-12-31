---
title: "Photoconductive Devices"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 19
weight: 19
status: "draft"
summary: "How illumination increases conductivity and drops resistance in semiconductors, and how optoisolators (optocouplers) use an LED and photosensitive device for galvanic isolation."
questions:
  - "3-19C1"
  - "3-19C2"
  - "3-19C3"
  - "3-19C4"
  - "3-19C5"
  - "3-19C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 19 — 3-19C1 through 3-19C6)"
  - "Original engineering synthesis (public-domain optoelectronic semiconductor physics)"
---

## Overview & Commercial Radio Context

Modern shipboard navigation networks, switching power supplies, and microprocessor-controlled transceivers routinely link high-voltage or electrically noisy circuits to delicate low-voltage logic—for example, passing NMEA 0183 serial sentences between a GPS receiver and a marine VHF DSC radio, or sending feedback across the primary-to-secondary isolation barrier of a switch-mode power supply. If those two grounds were tied directly together with copper wire, ground loops and surge voltages could corrupt data or destroy the transceiver's microcontroller. Optoelectronic components solve this cleanly by converting electricity into light and back into electricity inside a light-tight package. This Key Topic explains the physics of the **photoconductive effect** and how **optoisolators** (also called **optocouplers**) leverage it to transfer signals across complete galvanic isolation.

---

## The Photoconductive Effect: Light, Conductivity, and Resistance

In a crystalline semiconductor material—such as cadmium sulfide (CdS), lead sulfide (PbS), or a silicon P-N photodiode/phototransistor junction—most electrons in the dark remain tightly locked in the crystal's valence band, leaving very few free charge carriers available to move under an applied voltage. As a result, the unilluminated material has low conductivity and high electrical resistance.

When photons of light with sufficient energy strike that crystalline solid, they transfer their energy directly to bound valence electrons, knocking them free into the conduction band and creating mobile **electron-hole pairs**. With dramatically more free charge carriers available:

1. **Conductivity increases:** Whenever light shines on a photoconductive material, **its conductivity increases** {{< q "3-19C1" >}}. Formally, **the photoconductive effect is defined as the increased conductivity of an illuminated semiconductor junction** {{< q "3-19C2" >}}.
2. **Resistance decreases:** Because resistance ($R$) is the exact inverse of conductance ($G$), boosting the conductivity of a crystalline solid produces a dramatic drop in its electrical resistance. Specifically, **the photoconductive effect in crystalline solids produces a noticeable change in the resistance of the solid** {{< q "3-19C3" >}}—and when a **photosensitive semiconductor junction is illuminated, the junction resistance decreases** {{< q "3-19C5" >}}.

*(Important Distinction: Do not confuse the **photoconductive** effect with the **photovoltaic** effect! A photovoltaic solar cell converts photon energy directly into electromotive force/voltage without an external battery. By contrast, a photoconductive device—like a photoresistor/LDR or reverse-biased photodiode—acts as a light-controlled variable resistance/current valve that requires an external bias voltage to push current through the lowered resistance.)*

**Typical Bench Numbers:** A dark CdS photoconductive cell might measure $1\text{ M}\Omega$ or higher on an ohmmeter, yet plummet to just a few hundred ohms under bright workshop lighting. Similarly, a reverse-biased silicon photodiode leaks only nanoamperes in the dark (very high junction resistance), yet conducts microamperes to milliamperes linearly proportional to incident light intensity when illuminated.

---

## Optoisolators and Optocouplers: Galvanic Signal Transfer via Light

Engineers combine an electrical-to-light emitter and a light-to-electrical receiver inside a single opaque, light-tight integrated circuit package (commonly a 4-pin or 6-pin DIP or SMD chip) to create an **optoisolator**—synonymously called an **optocoupler**.

Both terms describe the exact same physical construction:
- **An optoisolator is an LED and a photosensitive device** {{< q "3-19C4" >}} (typically an infrared LED optically aimed across a tiny transparent insulating gap at a silicon photodiode, phototransistor, photo-Darlington, or photo-TRIAC).
- **An optocoupler is likewise an LED and a photosensitive device** {{< q "3-19C6" >}} housed together in a sealed enclosure so ambient room light cannot interfere.

### How It Works in Commercial Marine & Radio Hardware
1. **Input Side (Transmitter):** An incoming electrical signal drives current through the internal LED, causing it to emit infrared light proportional to the input current (either digital ON/OFF pulses or analog brightness).
2. **Optical Gap (Dielectric Barrier):** Photons cross a clear glass, air, or polymer insulating gap capable of withstanding $2{,}500\text{ V}$ to $5{,}000\text{ V}$ of electrical isolation—completely breaking any DC ground path!
3. **Output Side (Receiver):** The light strikes the photosensitive semiconductor junction (photodiode or phototransistor), lowering its junction resistance via the photoconductive effect and allowing current from an independent output power supply to flow.

**Real-World Examples:**
- **NMEA 0183 Marine Data Ports:** The NMEA 0183 marine electronics standard explicitly requires an **optoisolator** at every listener input (such as a radar, autopilot, or VHF DSC radio) to prevent ground-loop currents and hull electrolysis between instruments powered from separate shipboard breakers.
- **Switching Power Supply Feedback:** In a modern 13.8 V / 30 A radio switching power supply, an optocoupler sends output-voltage regulation error signals from the safe low-voltage secondary side back to the lethal AC-line-referenced primary switching controller.
- **Computer-to-Radio PTT / Digital Mode Interfaces:** Optoisolators key a transceiver's PTT or CW line from a computer USB/serial port without coupling switching hash or ground hum into the radio chassis.

{{< diagram src="diagrams/e3-kt19/photoconductive-optoisolator.svg" caption="Photoconductive resistance drop under illumination (3-19C1, 3-19C2, 3-19C3, 3-19C5) and the light-tight LED + photosensitive detector architecture of an optoisolator/optocoupler (3-19C4, 3-19C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Conductivity UP means Resistance DOWN:** Don't misread the direction in `3-19C1` and `3-19C5`! Light makes **conductivity increase** (`3-19C1`, `3-19C2`), which means **resistance decreases** (`3-19C5`).
- **Photoconductive vs. Photovoltaic (`3-19C2`):** Generating electromotive voltage directly from light describes the *photovoltaic* effect (solar cells), NOT the **photoconductive** effect (**increased conductivity of an illuminated semiconductor junction**).
- **Optoisolator = Optocoupler (`3-19C4`, `3-19C6`):** Both terms refer to the exact same sealed pairing: **an LED and a photosensitive device**.

{{< pool-quiz >}}
