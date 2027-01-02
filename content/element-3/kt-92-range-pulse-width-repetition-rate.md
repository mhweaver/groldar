---
title: "Range, Pulse Width & Repetition Rate"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 92
weight: 92
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain marine radar range-resolution & unambiguous-range physics)"
---

When a bridge officer switches a marine radar's **Range Scale** control from a close $1.5\text{-mile}$ harbor view out to a $48\text{-mile}$ offshore search, the radar automatically switches both its **Pulse Width (PW)** and its **Pulse Repetition Rate (PRR)**. All six questions in this topic stem from one physical trade-off explored further in [Power, Pulse Width, PRR]({{< relref "/element-8/kt-04-power-pulse-width-prr.md" >}}) and [Range, Pulse Width, PRF]({{< relref "/element-8/kt-05-range-pulse-width-prf.md" >}}): short ranges require narrow, rapid pulses, whereas long ranges require wide, slow pulses.

## The Core Trade-Off: Why Pulse Width and PRR Move in Opposite Directions

### 1. Short Ranges (Harbors & River Channels): Narrow Pulse Width & Fast Repetition Rate
At close range (0.25 to 3 miles), a vessel must separate closely spaced channel buoys and detect small craft near the bow:
- **Narrow Pulse Width (e.g., $0.05\ \mu\text{s}$):** Provides fine **range resolution** so two targets separated by half a pulse length appear distinct rather than merging into one echo, along with a short **minimum range** because the transmitter turns off rapidly enough to hear close-in reflections.
- **Fast Pulse Repetition Rate (e.g., $2{,}000\text{ pps}$):** Because nearby echoes return within microseconds, the radar does not need a long listening interval between bursts—firing rapidly places numerous RF hits onto every small buoy during each antenna sweep, painting a bright, reliable echo.

Accordingly, at short ranges a radar uses a **narrow pulse width and fast repetition rates** {{< q "3-92O5" >}}.

### 2. Long Ranges (Open Ocean Search): Wide Pulse Width & Slow Repetition Rate
At long range (24 to 48+ miles), returning microwave echoes weaken sharply with the fourth power of distance ($1/R^4$) and require hundreds of microseconds for the round trip ($48\text{ NM} \times 12.346\ \mu\text{s/NM} \approx 593\ \mu\text{s}$):
- **Wide Pulse Width (e.g., $1.0\ \mu\text{s}$):** Delivers $20\times$ more total RF energy per burst onto distant coastlines and vessels, raising average power without exceeding magnetron peak limits so faint echoes rise above receiver noise.
- **Slow Pulse Repetition Rate (e.g., $500\text{ pps}$):** Provides a $2{,}000\ \mu\text{s}$ ($2\text{ ms}$) pulse-to-pulse interval ($1{,}999\ \mu\text{s}$ quiet listening window after a $1.0\ \mu\text{s}$ pulse) so distant echoes return before the next pulse fires—preventing confusing second-time-around false echoes while keeping the magnetron's average duty cycle (introduced in [Pulse Modulation]({{< relref "/element-3/kt-59-pulse-modulation.md" >}})) within safe thermal limits.

Accordingly, at long ranges a radar uses a **wide pulse width and slow repetition rates** {{< q "3-92O4" >}}.

## The Three Standard Marine Radar Range-Scale Tiers

Each range-scale setting maps onto three standard marine radar tiers within the $0.05\text{–}1.0\ \mu\text{s}$ pulse-width and $500\text{–}2{,}000\text{ pps}$ PRR limits:

| Range Tier | Range Setting(s) | Optimal Pulse Width (PW) | Optimal PRR (pps) | Key Characteristics |
| :--- | :--- | :---: | :---: | :--- |
| **Short Range** | **1.5 mile** {{< q "3-92O6" >}} | **$0.05\ \mu\text{s}$** (Narrow) | **$2{,}000\text{ pps}$** (Fast) | Sharp close-in resolution, short min range, bright harbor buoys |
| **Medium Range** | **6 mile** {{< q "3-92O2" >}} | **$0.25\ \mu\text{s}$** (Medium) | **$1{,}000\text{ pps}$** (Medium) | Balanced coastal cruising resolution and detection |
| **Long Range** | **25 mile** {{< q "3-92O3" >}} & **48 mile** {{< q "3-92O1" >}} | **$1.0\ \mu\text{s}$** (Wide) | **$500\text{ pps}$** (Slow) | Maximum energy on distant targets and long unambiguous listening window |

Applying those tiers directly to each range setting:
- **1.5-mile range setting:** **$0.05\ \mu\text{s}$ PW and 2,000 pps** {{< q "3-92O6" >}}.
- **6-mile range setting:** **$0.25\ \mu\text{s}$ PW and 1,000 pps** {{< q "3-92O2" >}}.
- **25-mile range setting (target 25 miles away):** **$1.0\ \mu\text{s}$ PW and 500 pps** {{< q "3-92O3" >}}.
- **48-mile range setting:** **$1.0\ \mu\text{s}$ PW and 500 pps** {{< q "3-92O1" >}}.

*(Duty-cycle check: moving PW and PRR in opposite directions keeps the magnetron's duty cycle safe—$0.05\ \mu\text{s} \times 2{,}000 = 0.0001$, $0.25\ \mu\text{s} \times 1{,}000 = 0.00025$, and $1.0\ \mu\text{s} \times 500 = 0.0005$—whereas pairing a wide pulse with a fast PRR would both overheat the tube and fire a new pulse before distant echoes return.)*

{{< diagram src="diagrams/e3-kt92/radar-range-pw-prr-ladder.svg" caption="Marine RADAR range-scale pairing ladder: short range (0.05 µs, 2,000 pps), medium (0.25 µs, 1,000 pps), and long (1.0 µs, 500 pps) (3-92O1–3-92O6)." >}}

## Quick Exam Checkpoints

- **Inverse PW and PRR Relationship:** Pulse width and pulse repetition rate always move in *opposite* directions across range scales—never pair a wide pulse with a fast PRR or a narrow pulse with a slow PRR.
- **Short Range (1.5 miles):** **Narrow** pulse width (**0.05 µs**) and **fast** repetition rate (**2,000 pps**).
- **Medium Range (6 miles):** Intermediate pulse width (**0.25 µs**) and repetition rate (**1,000 pps**).
- **Long Range (25 miles and 48 miles):** **Wide** pulse width (**1.0 µs**) and **slow** repetition rate (**500 pps**).

{{< pool-quiz >}}
