---
title: "Instrument Landing System (ILS)"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 70
weight: 70
status: "draft"
summary: "ILS 90/150 Hz localizer centerline lobes, UHF glideslope folded dipole reception, and 75 MHz Outer, Middle, and Inner marker beacons."
questions:
  - "3-70K1"
  - "3-70K2"
  - "3-70K3"
  - "3-70K4"
  - "3-70K5"
  - "3-70K6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

When thick fog blankets an airport down to 200 feet above the asphalt, the **Instrument Landing System (ILS)** guides commercial airliners smoothly down an invisible three-dimensional radio highway right onto the runway touchdown zone. An ILS installation combines three independent radio subsystems—each operating in its own dedicated frequency band:
1. **Localizer (VHF):** Horizontal left/right alignment with the runway centerline.
2. **Glideslope (UHF):** Vertical up/down descent slope (typically $3^\circ$).
3. **Marker Beacons (75 MHz VHF):** Vertical upward fan beams alerting the pilot at exact distances along the approach!

---

## 1. The ILS Localizer (Left/Right Runway Centerline Guidance)

Mounted beyond the far departure end of the runway, the **localizer** antenna array projects two overlapping directional VHF lobes down the approach path:
- **Left lobe** (from the approaching pilot's view): Amplitude-modulated with a **$90\text{ Hz}$** audio tone.
- **Right lobe:** Amplitude-modulated with a **$150\text{ Hz}$** audio tone.
- **Exact Runway Centerline:** Both $90\text{ Hz}$ and $150\text{ Hz}$ tones arrive at equal strength, centering the cockpit's vertical localizer needle! Drifting left increases $90\text{ Hz}$ (deflecting the needle right to say "fly right"); drifting right increases $150\text{ Hz}$ (deflecting the needle left to say "fly left").

Verify all four Element 3 localizer questions:
* **Required ILS Component:** **The Localizer (which shows aircraft deviation horizontally from the center of the runway) is a required component of an Instrument Landing System (ILS)** {{< q "3-70K3" >}}.
* **What It Displays on Approach:** On final approach, the localizer needle tells the pilot whether the aircraft is **left or right of the runway centerline** {{< q "3-70K6" >}}.
* **Frequency Range:** **The frequency range of the localizer beam system is 108.10 MHz to 111.95 MHz** {{< q "3-70K1" >}} (specifically the 40 odd-tenth MHz channels: `108.10`, `108.15`, `108.30`, ..., `111.95 MHz`).
* **Dual-Lobe AM Tone Architecture:** **The localizer beam system produces two amplitude modulated antenna patterns—one pattern with an audio frequency of 90 Hz and one pattern with an audio frequency of 150 Hz, one left of the runway centerline and one right of the runway centerline** {{< q "3-70K5" >}}. *(Notice why Choice C in `3-70K5` is backward: tuning the **localizer** auto-tunes the paired glideslope—not the other way around!)*

---

## 2. The ILS Glideslope (Vertical Descent Path & Folded Dipole Antenna)

Mounted beside the touchdown zone, the **glideslope** uses the exact same $90\text{ Hz}$ / $150\text{ Hz}$ overlapping-lobe trick turned sideways vertically ($90\text{ Hz}$ *above* the glidepath, $150\text{ Hz}$ *below* the glidepath) in the UHF band (**$329.15\text{ MHz}$ to $335.00\text{ MHz}$**, automatically paired to the localizer frequency!).

On the aircraft itself (often tucked neatly inside the nose radome behind the weather radar dish or mounted on the vertical stabilizer), **a folded dipole reception antenna is used in an aircraft's ILS glideslope installation** {{< q "3-70K4" >}}. *(Tip: Keep all three aviation antenna types from Subelement K straight in a mini-table—glideslope = **folded dipole**; marker beacon = **balanced loop**; Mode C transponder = **L-band monopole blade**; VOR/LOC = **horizontally polarized omnidirectional**!)*

---

## 3. ILS Marker Beacons (All on 75 MHz, Distinguished by Audio Tone!)

As an aircraft descends down the localizer and glideslope toward the runway threshold, it flies directly over up to three upward-pointing low-power fan transmitters called **Outer**, **Middle**, and **Inner** marker beacons. Instead of making the pilot retune a receiver three times during the busiest 90 seconds of flight, **all three marker beacons share one single fixed VHF carrier frequency ($75\text{ MHz}$)** and trigger different colored cockpit lights and distinct audible Morse/tone patterns via their **AM tone modulation**:

| Marker Beacon | Typical Distance to Threshold | Shared Carrier Freq | AM Tone Modulation (95%) | Cockpit Light & Cadence |
| :--- | :--- | :---: | :---: | :--- |
| **Outer Marker (OM)** | ~4–7 miles (glideslope intercept) | **$75\text{ MHz}$** | **$400\text{ Hz}$** (low pitch) | Blue — continuous dashes (`— — —`) |
| **Middle Marker (MM)** | ~3,500 ft (~200 ft decision height) | **$75\text{ MHz}$** | **$1{,}300\text{ Hz}$** (mid pitch) | Amber — alternating dot-dash (`· — · —`) |
| **Inner Marker (IM)** | ~1,000 ft (Cat II/III threshold) | **$75\text{ MHz}$** | **$3{,}000\text{ Hz}$** (high pitch) | White — rapid dots (`· · · ·`) |

Accordingly, **the outer, the middle, and the inner marker beacon's carrier frequencies are all 75 MHz, and the marker beacons are 95% tone-modulated at 400 Hz (outer), 1300 Hz (middle), and 3000 Hz (inner)** {{< q "3-70K2" >}}. *(Easy memory rule: As the plane gets **closer** to the runway, the tone pitch climbs **higher**: $400 \rightarrow 1{,}300 \rightarrow 3{,}000\text{ Hz}$!)*

{{< diagram src="diagrams/e3-kt70/ils-localizer-glideslope-markers.svg" caption="Top-down 90/150 Hz ILS localizer lobes and side approach profile of the UHF glideslope and 75 MHz marker beacons (3-70K1–3-70K6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Localizer vs. VOR Frequency Ranges (`3-70K1` vs. `3-69K3`):** Localizer is **108.10 MHz to 111.95 MHz** (watch out for `kHz` or `GHz` traps in `3-70K1` and `3-70K5`!).
- **All Marker Beacons Share 75 MHz (`3-70K2`):** Never pick choices assigning 400 MHz or 3000 kHz as carrier frequencies—**75 MHz** is the carrier, and **400 Hz, 1300 Hz, and 3000 Hz** are the **audio modulation tones**!
- **Glideslope Antenna (`3-70K4`):** **Folded dipole reception antenna** (don't mix up with the balanced loop used for marker beacons in `3-72K2`!).

{{< pool-quiz >}}
