---
title: "Instrument Landing System (ILS)"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 70
weight: 70
status: "fact-checked"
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

In low-ceiling and poor-visibility conditions, the **Instrument Landing System (ILS)** provides precision three-dimensional approach guidance down to the runway touchdown zone. An ILS installation combines three dedicated radio subsystems—a VHF **localizer** for horizontal runway-centerline alignment, a UHF **glideslope** for the vertical descent path (typically $3^\circ$), and $75\text{ MHz}$ **marker beacons** providing fixed distance checkpoints along final approach.

## 1. The ILS Localizer (Left/Right Runway Centerline Guidance)

Mounted beyond the departure end of the runway, the **localizer** antenna array projects two overlapping directional VHF lobes down the approach corridor:

- **Left lobe** (from the approaching pilot's perspective): Amplitude-modulated with a **$90\text{ Hz}$** audio tone.
- **Right lobe:** Amplitude-modulated with a **$150\text{ Hz}$** audio tone.
- **Runway Centerline:** Along the extended centerline, both $90\text{ Hz}$ and $150\text{ Hz}$ tones arrive at equal strength, centering the cockpit's vertical localizer needle. Drifting left increases the $90\text{ Hz}$ signal (deflecting the needle right to command a right correction); drifting right increases the $150\text{ Hz}$ signal (commanding a left correction).

Because horizontal runway alignment is indispensable for instrument approaches, the **localizer** is a required component of an ILS installation {{< q "3-70K3" >}}. On final approach, its cockpit indicator shows whether the aircraft is **left or right of the runway centerline** {{< q "3-70K6" >}}. Sharing the lower VHF navigation band with [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}), the localizer beam system operates on the 40 odd-tenth channels from **108.10 MHz to 111.95 MHz** {{< q "3-70K1" >}} (`108.10`, `108.15`, `108.30`, ..., `111.95 MHz`) and radiates two overlapping amplitude-modulated antenna patterns at **$90\text{ Hz}$** and **$150\text{ Hz}$** straddling the runway centerline {{< q "3-70K5" >}}. Tuning the localizer frequency in the cockpit automatically selects the paired glideslope channel rather than the reverse.

## 2. The ILS Glideslope (Vertical Descent Path & Folded Dipole Antenna)

Mounted alongside the runway touchdown zone, the **glideslope** applies the same $90\text{ Hz}$ / $150\text{ Hz}$ overlapping-lobe technique in the vertical plane ($90\text{ Hz}$ above the glidepath and $150\text{ Hz}$ below it) across the UHF band (**$329.15\text{ MHz}$ to $335.00\text{ MHz}$**, paired automatically with each localizer frequency).

Aboard the aircraft—commonly enclosed inside the nose radome or mounted on the vertical stabilizer—a **folded dipole reception antenna** is used for the ILS glideslope receiver {{< q "3-70K4" >}}. For a side-by-side comparison of glideslope, marker beacon, transponder, and VOR/LOC airframe antennas, see [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}}).

## 3. ILS Marker Beacons (75 MHz Carrier and Audio Tones)

As an aircraft descends along the localizer and glideslope toward the runway threshold, it flies through the vertical fan patterns of up to three low-power ground transmitters: the **Outer**, **Middle**, and **Inner** marker beacons. Rather than requiring the pilot to retune a receiver during final approach, all three marker beacons share a single fixed VHF carrier frequency of **$75\text{ MHz}$** and trigger distinct cockpit lamps and audible patterns through their **$95\%$ AM audio tone modulation**:

| Marker Beacon | Typical Distance to Threshold | Shared Carrier Freq | AM Tone Modulation (95%) | Cockpit Light & Cadence |
| :--- | :--- | :---: | :---: | :--- |
| **Outer Marker (OM)** | ~4–7 NM (glideslope intercept) | **$75\text{ MHz}$** | **$400\text{ Hz}$** (low pitch) | Blue — continuous dashes (`— — —`) |
| **Middle Marker (MM)** | ~3,500 ft (~200 ft decision height) | **$75\text{ MHz}$** | **$1{,}300\text{ Hz}$** (mid pitch) | Amber — alternating dot-dash (`· — · —`) |
| **Inner Marker (IM)** | ~1,000 ft (Cat II decision height) | **$75\text{ MHz}$** | **$3{,}000\text{ Hz}$** (high pitch) | White — rapid dots (`· · · ·`) |

In summary, the Outer, Middle, and Inner marker beacons all transmit on a **$75\text{ MHz}$** carrier frequency and are **$95\%$ tone-modulated** at **$400\text{ Hz}$** (outer), **$1{,}300\text{ Hz}$** (middle), and **$3{,}000\text{ Hz}$** (inner) {{< q "3-70K2" >}}. As the aircraft draws closer to the runway threshold, the modulating tone pitch steps progressively higher ($400 \rightarrow 1{,}300 \rightarrow 3{,}000\text{ Hz}$).

{{< diagram src="diagrams/e3-kt70/ils-localizer-glideslope-markers.svg" caption="Top-down 90/150 Hz ILS localizer lobes and side approach profile of the UHF glideslope and 75 MHz marker beacons (3-70K1–3-70K6)." >}}

## Quick Exam Checkpoints

- **Localizer Frequency & Function:** Operates from **108.10 MHz to 111.95 MHz** (MHz, odd tenths) {{< q "3-70K1" >}} using dual **$90\text{ Hz}$ and $150\text{ Hz}$ AM lobes** {{< q "3-70K5" >}} to indicate **left or right** deviation from runway centerline {{< q "3-70K3" >}} {{< q "3-70K6" >}}; localizer tuning drives glideslope pairing.
- **Marker Beacon Carrier vs. Audio Tones:** All three marker beacons share a **$75\text{ MHz}$** carrier and are distinguished by **$400\text{ Hz}$** (outer), **$1{,}300\text{ Hz}$** (middle), and **$3{,}000\text{ Hz}$** (inner) AM audio modulation {{< q "3-70K2" >}}.
- **Glideslope Antenna:** Uses a **folded dipole reception antenna** {{< q "3-70K4" >}} (distinct from the balanced loop used for 75 MHz marker beacons in [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}})).

{{< pool-quiz >}}
