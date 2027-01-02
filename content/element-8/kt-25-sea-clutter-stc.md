---
title: "Sea Clutter - STC"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 25
weight: 25
status: "fact-checked"
summary: "Sensitivity Time Control (STC): gain-vs-range suppression of close-in wave reflections (sea return) while preserving distant targets on the PPI scope."
questions:
  - "8-25C1"
  - "8-25C2"
  - "8-25C3"
  - "8-25C4"
  - "8-25C5"
  - "8-25C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

In rough seas, wind-driven wave crests surrounding a vessel reflect microwave energy back to the radar antenna from every azimuth out to several nautical miles. Left unattenuated, those close-in wave echoes saturate the center of the display and obscure buoys, channel markers, and small craft near the bow. **Sensitivity Time Control (STC)** suppresses that close-range clutter automatically by shaping receiver gain as a function of time after each transmit pulse.

## Sea Return and Time-Varying Gain Control

### Defining Sea Return
In marine radar terminology, **sea return is the reflection of RADAR signals from nearby waves** {{< q "8-25C3" >}}. Because the radar beam strikes close waves at steep grazing angles and two-way path loss is small at short ranges, sea clutter concentrates within the first few miles around the ship and tapers off naturally with distance.

### How Sensitivity Time Control (STC) Works
Because steel buoys and vessels within 1–3 miles reflect significantly stronger echoes than breaking waves at the same range—while distant targets 15–20 miles away still require full receiver sensitivity—turning down manual gain across the entire sweep would erase distant ships along with the waves.

Instead, the **STC (Sensitivity Time Control)** stage (often labeled `SEA` or `A/C SEA` on the display console) applies a synchronized, time-varying bias to the early [IF amplifier]({{< relref "/element-8/kt-22-amplifiers.md" >}}) stages, working alongside AGC and IAGC:
1. Immediately following each magnetron transmit pulse ($t = 0$, zero range), STC drives a strong negative bias onto the early IF stages, sharply reducing gain for nearby echoes.
2. Over the next 20 to 60 microseconds (corresponding to roughly 1.6 to 4.9 nautical miles of sweep travel at $12.36\ \mu\text{s/NM}$), that bias decays smoothly back to zero along an exponential curve, restoring full receiver sensitivity for medium- and long-range targets.

This single gain-versus-time profile explains all five STC operational and troubleshooting behaviors:
- **Reducing sea return on receiver and scope:** **The STC circuit is used to decrease sea return on a RADAR receiver** {{< q "8-25C1" >}} and **on the PPI scope** {{< q "8-25C2" >}}.
- **Clutter suppression control:** **The STC circuit controls the suppression of sea clutter** {{< q "8-25C5" >}}.
- **Close-range receiver action:** **STC decreases receiver sensitivity for close objects** immediately after each transmit pulse {{< q "8-25C6" >}}, rather than increasing close sensitivity or modifying the transmitter.
- **Diagnosing persistent sea clutter:** **If sea clutter on the scope cannot be reduced effectively using the front-panel controls, the STC (Sensitivity Time Control) stage is the likely fault** {{< q "8-25C4" >}}. *(By contrast, a **Fast Time Constant [FTC]** differentiator stage targets extended rain squalls rather than close-in wave reflections, a distinction revisited under [Interference Issues]({{< relref "/element-8/kt-27-interference-issues.md" >}}).)*

{{< diagram src="diagrams/e8-kt25/stc-sea-clutter-curve.svg" caption="Sensitivity Time Control (STC) gain-vs-range curve reducing close-in sensitivity and side-by-side PPI displays comparing STC off vs. on for sea clutter suppression (8-25C1–8-25C6)." >}}

## Quick Exam Checkpoints

- **Sea return definition:** Sea return is the **reflection of RADAR signals from nearby waves** {{< q "8-25C3" >}}.
- **STC function and gain direction:** The **STC circuit** suppresses **sea clutter** {{< q "8-25C5" >}} and reduces **sea return** {{< q "8-25C1" >}} {{< q "8-25C2" >}} by **decreasing receiver sensitivity for close objects** {{< q "8-25C6" >}}, not transmitter sensitivity.
- **STC vs. FTC troubleshooting:** Persistent sea clutter that does not respond to front-panel adjustment points to a faulty **STC circuit** {{< q "8-25C4" >}}; FTC addresses rain clutter.

{{< pool-quiz >}}
