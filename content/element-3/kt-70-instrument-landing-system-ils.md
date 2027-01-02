---
title: "Instrument Landing System (ILS)"
element: 3
subelement: "K"
subelement_title: "Aircraft"
key_topic: 70
weight: 70
status: "ai-reviewed"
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
  - "47 CFR Part 87 — Aviation Services (§ 87.73)"
  - "FAA Instrument Flying Handbook (FAA-H-8083-15B) and Aviation Maintenance Technician Handbook (public domain)"

---

In low-ceiling and poor-visibility conditions, the **Instrument Landing System (ILS)** provides precision three-dimensional approach guidance down to the runway touchdown zone. An ILS installation combines three dedicated radio subsystems—a VHF **localizer** for horizontal runway-centerline alignment, a UHF **glideslope** for the vertical descent path (typically $3^\circ$), and $75\text{ MHz}$ **marker beacons** providing fixed distance checkpoints along final approach.

## The ILS Localizer (Left/Right Runway Centerline Guidance)

Mounted beyond the departure end of the runway, the **localizer** antenna array projects two overlapping directional VHF lobes down the approach corridor—the left lobe (from the approaching pilot's perspective) amplitude-modulated at $90\text{ Hz}$ and the right lobe amplitude-modulated at $150\text{ Hz}$. Along the extended runway centerline, both tones arrive at equal strength and center the cockpit's vertical needle. Drifting left increases the $90\text{ Hz}$ signal (deflecting the needle right to command a right correction), while drifting right increases the $150\text{ Hz}$ signal (commanding a left correction).

That two-tone overlapping pattern at $90\text{ Hz}$ and $150\text{ Hz}$ is what defines the localizer beam {{< q "3-70K5" >}} and tells the flight crew whether the aircraft sits left or right of the runway centerline {{< q "3-70K6" >}}, making the localizer a required component of an ILS installation {{< q "3-70K3" >}}. Sharing the lower VHF navigation band with [VOR]({{< relref "/element-3/kt-69-vhf-omnidirectional-range-vor.md" >}}), the localizer occupies the 40 odd-tenth channels from **108.10 MHz to 111.95 MHz** {{< q "3-70K1" >}} (`108.10`, `108.15`, `108.30`, ..., `111.95 MHz`). Tuning the localizer frequency in the cockpit automatically selects the paired glideslope channel rather than the reverse.

## The ILS Glideslope (Vertical Descent Path & Folded Dipole Antenna)

Mounted alongside the runway touchdown zone, the **glideslope** applies the same $90\text{ Hz}$ / $150\text{ Hz}$ overlapping-lobe technique in the vertical plane ($90\text{ Hz}$ above the glidepath and $150\text{ Hz}$ below it) across the UHF band ($329.15\text{ MHz}$ to $335.00\text{ MHz}$, paired automatically with each localizer frequency).

Aboard the aircraft—commonly enclosed inside the nose radome or mounted on the vertical stabilizer—a **folded dipole reception antenna** serves the ILS glideslope receiver {{< q "3-70K4" >}}. For a side-by-side comparison of glideslope, marker beacon, transponder, and VOR/LOC airframe antennas, see [Aircraft Antenna Systems and Frequencies]({{< relref "/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md" >}}).

## ILS Marker Beacons (75 MHz Carrier and Audio Tones)

As an aircraft descends along the localizer and glideslope toward the runway threshold, it flies through the vertical fan patterns of up to three low-power ground transmitters: the **Outer**, **Middle**, and **Inner** marker beacons. All three share one fixed $75\text{ MHz}$ VHF carrier so the pilot never retunes on final approach, distinguishing each checkpoint by its $95\%$ AM audio tone pitch stepping progressively upward toward the runway {{< q "3-70K2" >}}:

| Marker Beacon | Typical Distance to Threshold | Shared Carrier Freq | AM Tone Modulation (95%) | Cockpit Light & Cadence |
| :--- | :--- | :---: | :---: | :--- |
| **Outer Marker (OM)** | ~4–7 NM (glideslope intercept) | $75\text{ MHz}$ | $400\text{ Hz}$ (low pitch) | Blue — continuous dashes (`— — —`) |
| **Middle Marker (MM)** | ~3,500 ft (~200 ft decision height) | $75\text{ MHz}$ | $1{,}300\text{ Hz}$ (mid pitch) | Amber — alternating dot-dash (`· — · —`) |
| **Inner Marker (IM)** | ~1,000 ft (Cat II decision height) | $75\text{ MHz}$ | $3{,}000\text{ Hz}$ (high pitch) | White — rapid dots (`· · · ·`) |

{{< diagram src="diagrams/e3-kt70/ils-localizer-glideslope-markers.svg" caption="Top-down 90/150 Hz ILS localizer lobes and side approach profile of the UHF glideslope and 75 MHz marker beacons (3-70K1–3-70K6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Localizer frequency band | VHF odd tenths: 108.10 MHz to 111.95 MHz | {{< q "3-70K1" >}} |
| Marker beacon carrier/tones | Shared $75\text{ MHz}$ carrier; $400 / 1{,}300 / 3{,}000\text{ Hz}$ AM tones | {{< q "3-70K2" >}} |
| Required ILS component | Localizer provides runway centerline guidance | {{< q "3-70K3" >}}, {{< q "3-70K6" >}} |
| Glideslope aircraft antenna | Folded dipole reception antenna | {{< q "3-70K4" >}} |
| Localizer beam tones | Overlapping $90\text{ Hz}$ (left) and $150\text{ Hz}$ (right) AM lobes | {{< q "3-70K5" >}} |

{{< pool-quiz >}}
