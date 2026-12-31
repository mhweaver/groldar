---
title: "Equipment Functions"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 73
weight: 73
status: "draft"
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
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

Every pound saved on a commercial airliner translates directly into thousands of gallons of saved jet fuel over the aircraft's life, and every cockpit safety procedure protects ramp crews and flight crews operating in demanding high-noise, transoceanic environments. Subelement K concludes with six practical avionics equipment fundamentals: why aircraft run on **400 Hz AC power**, why cockpits favor **dynamic microphones**, typical **airborne HF vs. VHF transmitter wattages**, **weather radar ground-testing safety**, **VOR/LOC horizontal omnidirectional antennas**, and **SELCAL** selective calling over noisy transoceanic HF circuits.

---

## 1. Why Commercial Aircraft Use 400 Hz AC Power

On the ground, utility grids run at $60\text{ Hz}$ (or $50\text{ Hz}$). Commercial airliners and military jets, however, generate **$115\text{ V / }400\text{ Hz}$** three-phase AC prime power! Why jump nearly sevenfold in frequency?

From Faraday's Law ($E = 4.44 \cdot f \cdot N \cdot \Phi_{\max}$), raising frequency $f$ from $60\text{ Hz}$ to $400\text{ Hz}$ allows a power transformer, filter choke, or motor stator to transfer the exact same wattage with **far fewer turns of copper wire and dramatically smaller iron cores** (plus smaller filter capacitors!). In aviation, slashing size and weight is everything! Therefore, **the principal advantage of a higher 400 Hz prime power line frequency in aircraft and avionics is that the magnetic devices in a 400 Hz power supply—such as transformers, chokes, and filters—are smaller and lighter than those used in 60 Hz power supplies** {{< q "3-73K1" >}}.

---

## 2. Cockpit Microphones & Airborne HF vs. VHF Transmitter Power

* **Aviation Microphones:** Aircraft cockpits suffer intense engine vibration, cabin pressure swings, and loud background roar. Rugged, noise-canceling moving-coil **dynamic** microphones require no high-voltage polarizing bias, resist moisture and shock, and reject ambient cockpit roar cleanly. Thus, **aviation services use predominantly dynamic microphones** {{< q "3-73K2" >}}.
* **Typical Airborne HF vs. VHF RF Power Output:**
  - **VHF Aviation Voice ($118\text{–}137\text{ MHz}$):** Operates strictly line-of-sight from 30,000+ feet, where unobstructed radio horizons easily reach 150–250 miles—so modest RF power works cleanly (**typically ~20 watts** nominal RF output).
  - **HF Aviation Voice ($2\text{–}30\text{ MHz}$ SSB):** Used for long-haul transoceanic and polar flights crossing thousands of miles via ionospheric skywave skips through heavy static—requiring substantially more RF punch (**typically ~100 watts** nominal RF output).
  - Memorize the exact pair in order: **typical airborne HF transmitters usually provide a nominal RF power output to the antenna of 100 watts, compared with 20 watts RF output from a typical VHF transmitter** {{< q "3-73K3" >}}.

---

## 3. VOR/LOC Antenna, SELCAL, and Ground Radar Radiation Safety

### VOR and Localizer (LOC) Aircraft Antenna
Ground-based VOR ($108.00\text{–}117.95\text{ MHz}$) and ILS Localizer ($108.10\text{–}111.95\text{ MHz}$) stations both transmit **horizontally polarized** signals, and an aircraft approaching from any compass heading must receive them equally well from all horizontal directions. Accordingly, **a horizontally polarized omnidirectional reception antenna is used in an aircraft's VOR and Localizer (LOC) installations** {{< q "3-73K5" >}} (typically the iconic V-shaped "cat whiskers" or towel-bar dipole pair mounted high on the aircraft's vertical tail fin!).

### SELCAL (Selective Calling) for Long-Range HF Flights
Listening to continuous crackling HF ionospheric static for 10 hours over the Atlantic or Pacific Ocean would drive any flight crew crazy—so pilots turn the HF speaker audio **off** and rely on **SELCAL** (*Selective Calling*). Each airliner is assigned a unique four-letter SELCAL code mapped to two sequential pairs of dual audio tones. Whenever an oceanic air traffic controller needs to talk to that specific flight, the ground station transmits its unique 4-tone SELCAL burst; the aircraft's SELCAL decoder rings a chime and flashes a cockpit light so the crew puts on their headsets and answers!

Formally, **a commercial aircraft's SELCAL installation is a system where a ground-based transmitter can call a selected aircraft or group of aircraft without the flight crew monitoring the ground-station frequency** {{< q "3-73K6" >}}.

### Ground-Testing Aircraft Weather Radar Safely
An airliner's nose-mounted X-band weather radar fires intense, tightly focused microwave pulses directly forward through the fiberglass nose radome. Firing that microwave beam across an airport hangar or tarmac poses severe **RF radiation hazards** (especially thermal injury to human eyes/corneas and fuel-vapor ignition near fueling trucks!). Before energizing the radar on the ground, technicians must verify the forward zone is **clear of personnel to prevent radiation hazards** {{< q "3-73K4" >}}.

{{< diagram src="diagrams/e3-kt73/aircraft-equipment-functions.svg" caption="Summary of six commercial aircraft equipment functions and radar safety rules (3-73K1–3-73K6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **HF First, VHF Second (`3-73K3`):** Watch the exact order in the stem! **HF** is the higher power (**100 W**) and **VHF** is the lower power (**20 W**)—choose **`100, 20`** (NOT `20, 100`!).
- **400 Hz Advantage Is Size & Weight (`3-73K1`):** Higher frequency doesn't make supplies cheaper or draw less current—it makes **transformers, chokes, and filters smaller and lighter**!
- **SELCAL Is Selective Alerting (`3-73K6`):** Not encryption, not selectivity calibration—it lets a ground station **call a selected aircraft without the crew continuously monitoring the frequency**.

{{< pool-quiz >}}
