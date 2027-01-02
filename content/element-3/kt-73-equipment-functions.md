---
title: "Equipment Functions"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 73
weight: 73
status: "fact-checked"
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

Airframe-wide weight reduction, cockpit audio clarity, and ramp radiation safety shape how commercial aircraft radio systems are powered, installed, and tested. These practical avionics fundamentals span **400 Hz AC prime power**, **dynamic microphones**, typical **airborne HF versus VHF transmitter output power**, **VOR/LOC antenna polarization**, **SELCAL** selective calling, and **weather radar ground-testing precautions**.

## 1. Why Commercial Aircraft Use 400 Hz AC Power

Ground utility grids operate at $60\text{ Hz}$ (or $50\text{ Hz}$), whereas commercial airliners and military aircraft generate **$115\text{ V / }400\text{ Hz}$** three-phase AC prime power. From Faraday's Law ($E = 4.44 \cdot f \cdot N \cdot \Phi_{\max}$), raising prime line frequency from $60\text{ Hz}$ to $400\text{ Hz}$ lets a transformer, filter choke, or motor stator transfer the same power with far fewer winding turns and substantially smaller iron cores (and the higher ripple frequency also allows smaller filter capacitors). Consequently, the principal advantage of a higher $400\text{ Hz}$ prime power line frequency in aircraft and avionics is that **magnetic devices in a 400 Hz power supply—such as transformers, chokes, and filters—are smaller and lighter** than those required at $60\text{ Hz}$ {{< q "3-73K1" >}}.

## 2. Cockpit Microphones & Airborne HF vs. VHF Transmitter Power

- **Aviation Microphones:** Flight decks expose transducers to engine vibration, cabin pressure changes, and high ambient noise. Rugged moving-coil **dynamic** microphones require no external polarizing voltage, tolerate shock and humidity, and reject cockpit background roar effectively; aviation services therefore use predominantly **dynamic** microphones {{< q "3-73K2" >}}.
- **Typical Airborne HF vs. VHF RF Power Output:**
  - **VHF Aviation Voice ($118\text{–}137\text{ MHz}$):** As noted in [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}}), VHF voice communications operate line-of-sight from cruising altitudes where the radio horizon routinely extends $150\text{–}250\text{ miles}$, so modest transmitter power suffices (typically **$20\text{ W}$** nominal RF output).
  - **HF Aviation Voice ($2\text{–}30\text{ MHz}$ SSB):** Transoceanic and polar routes rely on ionospheric skywave skips across thousands of miles through atmospheric static, demanding greater RF output (typically **$100\text{ W}$** nominal RF output). When an aircraft operates on HF frequencies below $30\text{ MHz}$ that are *not* allocated exclusively to aeronautical mobile service, operator rules can also cross into the maritime [License Requirements]({{< relref "/element-1/kt-02-license-requirements.md" >}}) covered in Element 1.
  - Comparing the two bands in order, typical airborne **HF** transmitters provide a nominal RF output of **100 watts**, compared with **20 watts** from a typical **VHF** transmitter {{< q "3-73K3" >}}.

## 3. VOR/LOC Antenna, SELCAL, and Ground Radar Radiation Safety

### VOR and Localizer (LOC) Aircraft Antenna
Ground-based [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}) ($108.00\text{–}117.95\text{ MHz}$) and [ILS Localizer]({{< relref "/element-3/kt-70-instrument-landing-system-ils.md" >}}) ($108.10\text{–}111.95\text{ MHz}$) stations radiate **horizontally polarized** signals, and an approaching aircraft must receive them uniformly from any compass heading. A **horizontally polarized omnidirectional reception antenna**—commonly the V-shaped dipole pair mounted on the vertical tail fin—is therefore used for aircraft VOR and LOC installations {{< q "3-73K5" >}}.

### SELCAL (Selective Calling) for Long-Range HF Flights
Monitoring continuous ionospheric static on transoceanic HF frequencies for hours would fatigue the flight crew, so pilots mute the HF speaker and rely on **SELCAL** (*Selective Calling*). Each airframe carries a unique four-letter SELCAL code mapped to two sequential pairs of dual audio tones. When an oceanic controller calls that flight, the ground station transmits the aircraft's four-tone burst, triggering a cockpit chime and indicator light so the crew puts on headsets to answer. A commercial aircraft **SELCAL** installation is therefore a system in which a ground-based transmitter can call a selected aircraft or group of aircraft **without the flight crew monitoring the ground-station frequency** {{< q "3-73K6" >}}.

### Ground-Testing Aircraft Weather Radar Safely
A nose-mounted X-band weather radar directs intense microwave pulses forward through the fiberglass radome. Operating that beam in a hangar or across a ramp creates serious **RF radiation hazards**, including thermal injury to personnel (particularly to the eyes) and potential fuel-vapor ignition near fueling equipment. Before energizing aircraft weather radar on the ground, technicians must verify that the forward area is **clear of personnel to prevent radiation hazards** {{< q "3-73K4" >}}.

{{< diagram src="diagrams/e3-kt73/aircraft-equipment-functions.svg" caption="Summary of six commercial aircraft equipment functions and radar safety rules (3-73K1–3-73K6)." >}}

## Quick Exam Checkpoints

- **400 Hz Power Advantage:** Higher line frequency allows **smaller and lighter** magnetic components (transformers, chokes, and filters) than $60\text{ Hz}$ supplies {{< q "3-73K1" >}}.
- **Microphones & Output Power Order:** Aviation favors **dynamic** microphones {{< q "3-73K2" >}}; nominal transmitter output is **100 watts for HF** and **20 watts for VHF** (`100, 20`) {{< q "3-73K3" >}}.
- **VOR/LOC Antenna:** **Horizontally polarized omnidirectional** reception antenna {{< q "3-73K5" >}}.
- **SELCAL & Radar Safety:** **SELCAL** alerts a selected aircraft **without the crew continuously monitoring the frequency** {{< q "3-73K6" >}}; ground weather-radar tests require ensuring the area is **clear of personnel to prevent radiation hazards** {{< q "3-73K4" >}}.

{{< pool-quiz >}}
