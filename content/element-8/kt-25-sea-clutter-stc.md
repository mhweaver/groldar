---
title: "Sea Clutter - STC"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 25
weight: 25
status: "draft"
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

## Overview & Shipboard Context

In choppy 6-to-12-foot seas, thousands of steep, wind-whipped whitecaps surrounding a ship bounce strong microwave echoes straight back into the radar antenna from every direction out to 2 to 5 nautical miles! Left unchecked, that dense glowing cloud of wave echoes paints the entire inner center of the PPI radar screen solid bright green/amber—completely hiding real steel buoys, channel markers, or small boats sitting right in front of your bow! All six questions in Key Topic 25 focus on this single vital maritime radar feature: **Sea Return (Sea Clutter)** and the **Sensitivity Time Control (STC)** stage that tames it.

---

## What Is Sea Return — And How Does STC Suppress It?

### 1. Defining Sea Return / Sea Clutter (`8-25C3`)
Formally, **sea return is the reflection of RADAR signals from nearby waves** {{< q "8-25C3" >}} (strongest right around the ship where the radar beam strikes wave faces at steeper grazing angles, and fading naturally as distance increases beyond a few miles!).

### 2. How Sensitivity Time Control (STC) Works (`8-25C1`, `C2`, `C5`, `C6`)
Because real buoys and ships within 1–3 miles reflect *far* stronger echoes than breaking wave crests at the exact same range—while distant targets 15 miles away still need 100% full receiver sensitivity!—turning down the manual RF Gain knob globally would erase distant ships along with the waves.

Instead, every marine radar incorporates an automatic time-varying gain circuit synchronized to the master trigger called **Sensitivity Time Control (STC)** (often labeled **SEA** or **A/C SEA** on the bridge front panel!):
1. At the exact microsecond each magnetron pulse finishes ($t = 0$, Range = 0 miles), the STC circuit slams a sharp negative bias voltage onto the early IF amplifier stages, **drastically reducing receiver sensitivity for close-in objects**!
2. Over the next 20 to 60 microseconds (as the radar sweep moves outward from 0 to ~5 nautical miles), that STC bias decays smoothly back to zero along a tailored exponential curve ($1/R^4$ or $1/R^3$ law), restoring **full 100% receiver sensitivity** for all medium- and long-range targets!

Result: Nearby wave reflections drop below the display threshold and vanish, nearby buoys and ships shine clearly through the cleared water, and distant vessels 20 miles away remain completely untouched!

Verify all five STC exam questions against that single physical mechanism:
- **Purpose (`8-25C1` & `8-25C2`):** **The STC circuit is used to decrease sea return on a RADAR receiver / PPI scope** {{< q "8-25C1" >}} {{< q "8-25C2" >}}.
- **Circuit Identification (`8-25C5`):** **The STC circuit controls the suppression of sea clutter** {{< q "8-25C5" >}}.
- **Exact Gain Action (`8-25C6`):** **STC lowers receiver sensitivity for close-in targets right after each transmit pulse** {{< q "8-25C6" >}} *(never increases close sensitivity, and never touches the transmitter!)*.
- **Troubleshooting Clutter Failure (`8-25C4`):** **If sea clutter on the RADAR scope cannot be effectively reduced using front-panel controls, suspect a faulty STC stage** {{< q "8-25C4" >}}! *(Contrast: **FTC — Fast Time Constant / RAIN** is a high-pass differentiator used to break up solid **rain/weather** squalls—not close-in sea clutter!)*

{{< diagram src="diagrams/e8-kt25/stc-sea-clutter-curve.svg" caption="Sensitivity Time Control (STC) gain-vs-range curve reducing close-in sensitivity and side-by-side PPI displays comparing STC off vs. on for sea clutter suppression (8-25C1–8-25C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **STC (Sea Clutter) vs. FTC (Rain Clutter) (`8-25C4`):** Always pair **Sea Clutter / Sea Return** with **STC (Sensitivity Time Control)**! (FTC / Anti-Clutter Rain handles rain squalls!)
- **STC *DECREASES* Close-In *RECEIVER* Sensitivity (`8-25C6`):** Read all four choices carefully—STC modifies the **receiver** (not transmitter) by **decreasing** sensitivity for **close** objects!

{{< pool-quiz >}}
