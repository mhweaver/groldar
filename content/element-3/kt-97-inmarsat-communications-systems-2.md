---
title: "INMARSAT Communications Systems-2"
element: 3
subelement: "P"
subelement_title: "Satellite"
key_topic: 97
weight: 97
status: "draft"
summary: "INMARSAT maritime terminal family compared: INMARSAT-C, Mini-M, INMARSAT-M, and high-speed B/M4/Fleet data rates."
questions:
  - "3-97P1"
  - "3-97P2"
  - "3-97P3"
  - "3-97P4"
  - "3-97P5"
  - "3-97P6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "USCG NAVCEN GMDSS Systems Documentation (public domain)"
  - "Original engineering synthesis (public-domain INMARSAT-B, -C, -M, Mini-M, and Fleet terminal specs)"
---

## Overview & Commercial Radio Context

Over the generations covered in the 2009 FCC Element 3 curriculum, INMARSAT fielded a family of specialized maritime terminals tailored to vessel size and bandwidth needs—ranging from tiny omnidirectional GMDSS distress/messaging terminals (**INMARSAT-C**) and compact yacht spot-beam phones (**Mini-M** and **INMARSAT-M**) up to full-size stabilized commercial ship broadband terminals (**INMARSAT-B**, **M4**, and **Fleet**). One clean comparison matrix makes all six questions in Key Topic 97 effortless!

---

## Complete INMARSAT Terminal Family Breakdown

| Terminal Class | Antenna Size & Type | Core Services & Exam Data Rates | Primary Niche / GMDSS Role |
| :--- | :--- | :--- | :--- |
| **INMARSAT-C** | **Small & omnidirectional** (`3-97P5`) | **Store-and-forward** data/telex messaging — **routine & distress comms** (NO voice! `3-97P1`) | Mandatory GMDSS Sea Area A3 distress alerting, SafetyNET MSI, email/telex |
| **INMARSAT-B** | **Larger & directional** stabilized parabolic dish (`3-97P5`) | **Voice @ 16 kbps, Fax @ 14.4 kbps, High-Speed Data @ 64/54 kbps** (`3-97P3`, `3-97P4`) | Heavy commercial merchant vessels needing voice + GMDSS + HSD |
| **INMARSAT-M** | Compact stabilized dish | **Voice @ 6.2 kbps, Data @ 2.4 kbps, Fax @ 2.4 kbps, and e-mail** (`3-97P6`) | Smaller commercial ships & yachts needing lower-cost digital voice/fax |
| **INMARSAT Mini-M** | Ultra-compact / briefcase-sized | Uses high-power **spot beams** for **small craft** voice/fax/data (`3-97P2`) | Pleasure craft, fishing boats, portable maritime/land users |
| **INMARSAT M4 & Fleet** | Stabilized directional dishes | **High-Speed Data @ 64/54 kbps** (grouped alongside **B**: **`B, M4 and Fleet`**, `3-97P4`) | Modern commercial maritime ISDN/MPDS broadband data |

---

## Key Distinctions Tested Directly on Element 3

1. **INMARSAT-C Is Store-and-Forward Only — ZERO Voice! (`3-97P1`):**
   Unlike a real-time telephone or real-time telex, an INMARSAT-C terminal packets your typed message into digital frames, uploads it to a Land Earth Station (LES), and the LES delivers it onward to its destination (usually within a few minutes)—while also providing one-button priority GMDSS distress alerts! Formally, **the best description of the INMARSAT-C system is that it is a store-and-forward system that provides routine and distress communications** {{< q "3-97P1" >}}.

2. **INMARSAT-C vs. INMARSAT-B Antennas (`3-97P5`):**
   Higher data rates (16 kbps voice & 64 kbps data) demand higher antenna gain, which requires a larger, motor-stabilized directional parabolic dish! Low-bitrate INMARSAT-C messaging works cleanly through a tiny fixed masthead dome. Compared side by side, **INMARSAT-C relies on a small omni-directional dome, whereas INMARSAT-B uses a larger directional dish** {{< q "3-97P5" >}}.

3. **INMARSAT-B Exact Speeds & the High-Speed Data Trio (`3-97P3` & `3-97P4`):**
   - **INMARSAT-B services** deliver **Voice at 16 kbps, Fax at 14.4 kbps, and high-speed Data at 64/54 kbps** {{< q "3-97P3" >}}.
   - Across the entire INMARSAT lineup, **the INMARSAT systems that offer High Speed Data at 64/54 kbps are B, M4, and Fleet** {{< q "3-97P4" >}}.

4. **INMARSAT-M vs. INMARSAT Mini-M (`3-97P6` & `3-97P2`):**
   - **INMARSAT-M** trims bandwidth below INMARSAT-B for smaller vessels: **INMARSAT-M provides Voice at 6.2 kbps, Data at 2.4 kbps, Fax at 2.4 kbps, and e-mail** {{< q "3-97P6" >}}.
   - **INMARSAT Mini-M** shrank hardware size even further by relying exclusively on concentrated **spot beams** (higher satellite EIRP!) rather than broad global beams: it serves **small-craft communications via concentrated spot beams** {{< q "3-97P2" >}}.

{{< diagram src="diagrams/e3-kt97/inmarsat-terminal-comparison.svg" caption="INMARSAT maritime terminal comparison: INMARSAT-C, Mini-M, INMARSAT-M, and high-speed INMARSAT-B / M4 / Fleet (3-97P1–3-97P6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **B vs. M Speed Numbers (`3-97P3` vs. `3-97P6`):**
  - **INMARSAT-B (Big & Fast):** **16 kbps** voice, **14.4 kbps** fax, **64/54 kbps** HSD (`3-97P3`).
  - **INMARSAT-M (Medium):** **6.2 kbps** voice, **2.4 kbps** data, **2.4 kbps** fax + e-mail (`3-97P6`).
- **INMARSAT-C Never Carries Voice (`3-97P1`):** Immediately reject Choice A (*"telex and voice"*) and Choice C (*"real-time telex"*)—INMARSAT-C is strictly **store-and-forward routine and distress communications**!

{{< pool-quiz >}}
