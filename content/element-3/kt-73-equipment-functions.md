---
title: "Equipment Functions"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 73
weight: 73
status: "ai-reviewed"
summary: "400 Hz lightweight aircraft magnetics, dynamic microphones, HF vs. VHF airborne power, ground radar safety, VOR/LOC polarization, and SELCAL."
questions:
  - "3-73K1"
  - "3-73K2"
  - "3-73K3"
  - "3-73K4"
  - "3-73K5"
  - "3-73K6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "47 CFR Part 87 — Aviation Services (§ 87.73)"
  - "FAA Instrument Flying Handbook (FAA-H-8083-15B) and Aviation Maintenance Technician Handbook (public domain)"

---

Walk through a commercial airliner from its electrical bay up to the cockpit and out onto the ramp, and every airframe-wide radio design decision serves one of three practical goals: saving weight on the power bus, keeping voice and navigation links dependable across long flights, and protecting ground crews during radar checks.

## Inside the Electrical Bay: 400 Hz AC Power

Ground utility grids operate at $60\text{ Hz}$ (or $50\text{ Hz}$), whereas commercial airliners and military aircraft generate $115\text{ V / }400\text{ Hz}$ three-phase AC prime power. From Faraday's Law ($E = 4.44 \cdot f \cdot N \cdot \Phi_{\max}$), raising prime line frequency from $60\text{ Hz}$ to $400\text{ Hz}$ lets a transformer, filter choke, or motor stator transfer the same power with far fewer winding turns and substantially smaller iron cores (while the higher ripple frequency also trims filter capacitor size). The principal advantage of a $400\text{ Hz}$ prime power bus in aircraft and avionics is therefore that magnetic components—transformers, chokes, and filters—are smaller and lighter {{< q "3-73K1" >}}.

## On the Flight Deck: Cockpit Audio and Transceiver Power

Inside the cockpit, microphones must endure engine vibration, cabin pressure changes, and high ambient noise. Rugged moving-coil **dynamic microphones** need no external polarizing voltage, shrug off shock and humidity, and reject background roar effectively, making dynamic microphones the standard choice in aviation service {{< q "3-73K2" >}}.

Behind the instrument panel, airborne **VHF** and **HF** voice transceivers operate at very different power levels because their propagation paths differ so sharply:
- **VHF Aviation Voice ($118\text{–}137\text{ MHz}$):** From cruising altitudes, the line-of-sight horizon routinely stretches $150\text{–}250\text{ miles}$ (see [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}})), so a typical airborne VHF transmitter runs about **$20\text{ watts}$** nominal RF output.
- **HF Aviation Voice ($2\text{–}30\text{ MHz}$ SSB):** Transoceanic and polar routes depend on ionospheric skywave skips across thousands of miles through atmospheric static, demanding roughly **$100\text{ watts}$** nominal RF output.

In order, typical airborne **HF** and **VHF** transmitters deliver **100 watts** and **20 watts** nominal RF output {{< q "3-73K3" >}}.

## Navigation Polarization, Oceanic Alerting, and Ramp Safety

Outside the cabin on the vertical tail fin, a V-shaped dipole pair receives ground-based [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}) ($108.00\text{–}117.95\text{ MHz}$) and [ILS Localizer]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}) ($108.10\text{–}111.95\text{ MHz}$) signals from any compass heading. Because those ground stations radiate horizontally polarized waves, aircraft VOR and LOC installations use a **horizontally polarized omnidirectional** reception antenna {{< q "3-73K5" >}}.

Across long oceanic stretches, listening to continuous HF static for hours would quickly fatigue the flight crew. Pilots therefore mute the HF speaker and rely on **SELCAL** (*Selective Calling*), which assigns each airframe a unique four-letter code mapped to two sequential dual-tone bursts. When an oceanic controller transmits that aircraft's tone code, a cockpit chime and indicator light alert the crew without requiring them to monitor the frequency continuously {{< q "3-73K6" >}}.

Finally, stepping out onto the ramp before energizing a nose-mounted X-band weather radar carries an immediate physical safety rule. Because the antenna directs intense microwave pulses straight forward through the fiberglass radome—capable of causing thermal eye injury or igniting fuel vapors near servicing trucks—technicians must verify that the forward area is **clear of personnel** to prevent radiation hazards {{< q "3-73K4" >}}.

{{< diagram src="diagrams/e3-kt73/aircraft-equipment-functions.svg" caption="Summary of six commercial aircraft equipment functions and radar safety rules (3-73K1–3-73K6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| 400 Hz aircraft power | Smaller, lighter transformers, chokes, and filters | {{< q "3-73K1" >}} |
| Aviation microphone type | Rugged moving-coil dynamic microphones | {{< q "3-73K2" >}} |
| Airborne HF vs. VHF power | Nominal output order: 100 W (HF), 20 W (VHF) | {{< q "3-73K3" >}} |
| Weather radar ground test | Keep forward area clear of personnel (radiation hazard) | {{< q "3-73K4" >}} |
| VOR / LOC aircraft antenna | Horizontally polarized omnidirectional antenna | {{< q "3-73K5" >}} |
| SELCAL purpose | Calls aircraft without crew continuously monitoring HF | {{< q "3-73K6" >}} |

{{< pool-quiz >}}
