---
title: "Range, Pulse Width & Repetition Rate"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 92
weight: 92
status: "ai-reviewed"
summary: "Marine RADAR range-scale pairing rules relating short, medium, and long range to pulse width and pulse repetition rate."
questions:
  - "3-92O1"
  - "3-92O2"
  - "3-92O3"
  - "3-92O4"
  - "3-92O5"
  - "3-92O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "47 CFR Part 80 (§ 80.169 — Operators required to adjust transmitters or radar)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

When a bridge officer switches a marine radar's **Range Scale** control from a close $1.5\text{-mile}$ harbor view out to a $48\text{-mile}$ offshore search, the radar automatically switches both its **Pulse Width (PW)** and its **Pulse Repetition Rate (PRR)**. One physical trade-off governs every range scale—explored further in [Power, Pulse Width, PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}) and [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}): short ranges call for narrow, rapid pulses, whereas long ranges call for wide, slow pulses.

## The Core Trade-Off: Why Pulse Width and PRR Move in Opposite Directions

### 1. Short Ranges (Harbors & River Channels): Narrow Pulse Width & Fast Repetition Rate
At close range (0.25 to 3 miles), a vessel must separate closely spaced channel buoys and detect small craft near the bow. A **narrow pulse width** (e.g., $0.05\ \mu\text{s}$) gives fine **range resolution** so two targets separated by half a pulse length appear distinct rather than merging into one echo, while keeping **minimum range** short because the transmitter shuts off fast enough to hear close reflections. Meanwhile, nearby echoes return within microseconds, so a **fast PRR** (e.g., $2{,}000\text{ pps}$) puts many RF hits onto every small buoy during each antenna sweep. Short ranges pair **narrow pulse widths** with **fast repetition rates** {{< q "3-92O5" >}}.

### 2. Long Ranges (Open Ocean Search): Wide Pulse Width & Slow Repetition Rate
At long range (24 to 48+ miles), returning microwave echoes weaken sharply with the fourth power of distance ($1/R^4$) and need hundreds of microseconds for the round trip ($48\text{ NM} \times 12.346\ \mu\text{s/NM} \approx 593\ \mu\text{s}$). A **wide pulse width** (e.g., $1.0\ \mu\text{s}$) delivers $20\times$ more energy per burst onto distant coastlines and vessels without exceeding magnetron peak limits, while a **slow PRR** (e.g., $500\text{ pps}$) opens a $2{,}000\ \mu\text{s}$ pulse interval ($1{,}999\ \mu\text{s}$ listening window) so faraway echoes arrive before the next pulse fires—preventing second-time-around false echoes and keeping duty cycle (see [Pulse Modulation]({{< relref "/element-3/kt-59-pulse-modulation.md" >}})) thermally safe. Long ranges pair **wide pulse widths** with **slow repetition rates** {{< q "3-92O4" >}}.

## The Three Standard Marine Radar Range-Scale Tiers

Each range-scale setting maps onto three standard marine radar tiers within the $0.05\text{–}1.0\ \mu\text{s}$ pulse-width and $500\text{–}2{,}000\text{ pps}$ PRR limits:

| Range Tier | Range Setting(s) | Optimal Pulse Width (PW) | Optimal PRR (pps) | Key Characteristics |
| :--- | :--- | :---: | :---: | :--- |
| **Short Range** | **1.5 mile** {{< q "3-92O6" >}} | **$0.05\ \mu\text{s}$** (Narrow) | **$2{,}000\text{ pps}$** (Fast) | Sharp close-in resolution, short min range, bright harbor buoys |
| **Medium Range** | **6 mile** {{< q "3-92O2" >}} | **$0.25\ \mu\text{s}$** (Medium) | **$1{,}000\text{ pps}$** (Medium) | Balanced coastal cruising resolution and detection |
| **Long Range** | **25 mile** {{< q "3-92O3" >}} & **48 mile** {{< q "3-92O1" >}} | **$1.0\ \mu\text{s}$** (Wide) | **$500\text{ pps}$** (Slow) | Maximum energy on distant targets and long unambiguous listening window |

*(Duty-cycle check: moving PW and PRR in opposite directions keeps the magnetron's duty cycle safe—$0.05\ \mu\text{s} \times 2{,}000 = 0.0001$, $0.25\ \mu\text{s} \times 1{,}000 = 0.00025$, and $1.0\ \mu\text{s} \times 500 = 0.0005$—whereas pairing a wide pulse with a fast PRR would overheat the tube and fire a new pulse before distant echoes return.)*

{{< diagram src="diagrams/e3-kt92/radar-range-pw-prr-ladder.svg" caption="Marine RADAR range-scale pairing ladder: short range (0.05 µs, 2,000 pps), medium (0.25 µs, 1,000 pps), and long (1.0 µs, 500 pps) (3-92O1–3-92O6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| 48-mile range | **$1.0\ \mu\text{s}$** PW, **500 pps** | {{< q "3-92O1" >}} |
| 6-mile range | **$0.25\ \mu\text{s}$** PW, **1,000 pps** | {{< q "3-92O2" >}} |
| 25-mile range | **$1.0\ \mu\text{s}$** PW, **500 pps** | {{< q "3-92O3" >}} |
| Long-range rule | **Wide PW**, **slow PRR** | {{< q "3-92O4" >}} |
| Short-range rule | **Narrow PW**, **fast PRR** | {{< q "3-92O5" >}} |
| 1.5-mile range | **$0.05\ \mu\text{s}$** PW, **2,000 pps** | {{< q "3-92O6" >}} |

{{< pool-quiz >}}

