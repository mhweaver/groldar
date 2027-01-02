---
title: "Photoconductive Devices"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 19
weight: 19
status: "fact-checked"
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

Shipboard navigation networks, switching power supplies, and microprocessor-controlled transceivers routinely link high-voltage or electrically noisy stages to low-voltage logic—for example, passing [NMEA 0183]({{< relref "/element-3/kt-89-nmea-data.md" >}}) serial data between a GPS receiver and a marine VHF DSC radio, or feeding regulation error signals across the primary-to-secondary isolation barrier of a switch-mode supply. Tying those grounds directly together with copper wire invites ground loops and surge voltages that can corrupt data or damage the microcontroller. Optoelectronic components solve this by converting electricity into light and back into electricity inside a sealed package, relying on the **photoconductive effect** inside **optoisolators** (also called **optocouplers**) to transfer signals across complete galvanic isolation.

## The Photoconductive Effect: Light, Conductivity, and Resistance

In a crystalline semiconductor material—such as cadmium sulfide (CdS), lead sulfide (PbS), or a silicon P-N [semiconductor junction]({{< relref "/element-3/kt-05-semi-conductors.md" >}})—most electrons in the dark remain bound in the crystal's valence band, leaving few free charge carriers available to move under an applied voltage. As a result, the unilluminated material has low conductivity and high electrical resistance.

When photons of light with sufficient energy strike that crystalline solid, they transfer their energy to bound valence electrons, freeing them into the conduction band and creating mobile **electron-hole pairs**. With far more free charge carriers available:

1. **Conductivity increases:** Whenever light shines on a photoconductive material, its conductivity increases {{< q "3-19C1" >}}. Formally, the **photoconductive effect** is the increased conductivity of an illuminated semiconductor junction {{< q "3-19C2" >}}.
2. **Resistance decreases:** Because resistance ($R$) is the reciprocal of conductance ($G$), raising conductivity in a crystalline solid produces a noticeable change in electrical resistance {{< q "3-19C3" >}}—specifically, when a photosensitive semiconductor junction is illuminated, its junction resistance decreases {{< q "3-19C5" >}}.

The *photoconductive* effect should be distinguished from the *photovoltaic* effect. A photovoltaic solar cell converts photon energy directly into electromotive voltage without an external battery, whereas a photoconductive device—such as a photoresistor (LDR) or reverse-biased photodiode—acts as a light-controlled variable resistance that requires an external bias source to drive current through the lowered resistance.

**Typical Bench Values:** A dark CdS photoconductive cell often measures $1\text{ M}\Omega$ or higher on an ohmmeter, yet drops to a few hundred ohms under bright workshop lighting. Similarly, a reverse-biased silicon photodiode leaks only nanoamperes in the dark (very high junction resistance), yet conducts microamperes to milliamperes in proportion to incident light intensity when illuminated.

## Optoisolators and Optocouplers: Galvanic Signal Transfer via Light

Engineers combine an electrical-to-light emitter and a light-to-electrical receiver inside a single opaque, light-tight integrated circuit package (commonly a 4-pin or 6-pin DIP or SMD chip) to create an **optoisolator**—synonymously called an **optocoupler**.

Both terms describe the same physical pairing: an **optoisolator** {{< q "3-19C4" >}}—equally referred to as an **optocoupler** {{< q "3-19C6" >}}—consists of a [light-emitting diode (LED)]({{< relref "/element-3/kt-27-light-emitting-diodes.md" >}}) and a photosensitive device (typically an infrared LED optically aimed across a transparent insulating gap at a silicon photodiode, phototransistor, photo-Darlington, or photo-TRIAC) sealed together so ambient room light cannot interfere.

### How It Works in Commercial Marine & Radio Hardware
1. **Input Side (Transmitter):** An incoming electrical signal drives current through the internal LED, causing it to emit infrared light proportional to the input current (either digital on/off pulses or analog brightness).
2. **Optical Gap (Dielectric Barrier):** Photons cross a clear glass, air, or polymer insulating gap capable of withstanding $2{,}500\text{ V}$ to $5{,}000\text{ V}$ of electrical isolation, eliminating any DC ground path.
3. **Output Side (Receiver):** The light strikes the photosensitive semiconductor junction (photodiode or phototransistor), lowering its junction resistance via the photoconductive effect and allowing current from an independent output supply to flow.

**Real-World Examples:**
- **NMEA 0183 Marine Data Ports:** The NMEA 0183 marine electronics standard requires an **optoisolator** at every listener input (such as a radar, autopilot, or VHF DSC radio) to prevent ground-loop currents and hull electrolysis between instruments powered from separate shipboard breakers.
- **Switching Power Supply Feedback:** In a 13.8 V / 30 A radio switching power supply, an optocoupler sends output-voltage regulation error signals from the low-voltage secondary side back to the AC-line-referenced primary switching controller.
- **Computer-to-Radio PTT / Digital Mode Interfaces:** Optoisolators key a transceiver's PTT or CW line from a computer USB/serial port without coupling switching hash or ground hum into the radio chassis.

{{< diagram src="diagrams/e3-kt19/photoconductive-optoisolator.svg" caption="Photoconductive resistance drop under illumination (3-19C1, 3-19C2, 3-19C3, 3-19C5) and the light-tight LED + photosensitive detector architecture of an optoisolator/optocoupler (3-19C4, 3-19C6)." >}}

## Quick Exam Checkpoints

- **Conductivity up means resistance down:** Illumination makes conductivity *increase* {{< q "3-19C1" >}} {{< q "3-19C2" >}}, so junction resistance *decreases* {{< q "3-19C3" >}} {{< q "3-19C5" >}}.
- **Photoconductive vs. photovoltaic:** Generating electromotive voltage directly from light describes the *photovoltaic* effect (solar cells), *not* the photoconductive effect (increased conductivity of an illuminated junction) {{< q "3-19C2" >}}.
- **Optoisolator and optocoupler:** Both terms refer to the same light-tight pairing of an LED and a photosensitive device {{< q "3-19C4" >}} {{< q "3-19C6" >}}.

{{< pool-quiz >}}
