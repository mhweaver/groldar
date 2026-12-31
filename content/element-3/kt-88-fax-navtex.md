---
title: "FAX, NAVTEX"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 88
weight: 88
status: "draft"
summary: "HF weather facsimile (120 LPM, 1 kHz filter, paper charts) and international 518 kHz NAVTEX SITOR-B/FEC broadcast filtering."
questions:
  - "3-88N1"
  - "3-88N2"
  - "3-88N3"
  - "3-88N4"
  - "3-88N5"
  - "3-88N6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "USCG NAVCEN NAVTEX Broadcast Info (public domain)"
  - "Original engineering synthesis (public-domain HF WEFAX & international 518 kHz NAVTEX MSI systems)"
---

## Overview & Commercial Radio Context

Ocean-going vessels receive two continuous automated streams of vital meteorological and navigational intelligence without paying a penny in satellite airtime: **HF Weather Facsimile (WEFAX)** charts showing live synoptic surface pressure isobars, hurricanes, and wave-height forecasts across the open ocean, and **NAVTEX** (*Navigational Telex*), the GMDSS automated medium-frequency safety printer delivering urgent gale warnings, buoy outages, piracy notices, and search-and-rescue bulletins up to 200–400 nautical miles offshore.

---

## HF Radio Weather Facsimile (WEFAX)

* **Definition of Facsimile (`3-88N1`):** Unlike live motion television or slow-scan TV displayed transiently on a CRT, **facsimile is the transmission of printed pictures for permanent display on paper** {{< q "3-88N1" >}} (scanning a weather map line-by-line into audio tones—black = 1,500 Hz, white = 2,300 Hz, shifted by $\pm 400\text{ Hz}$—so the ship's thermal printer or chart recorder reproduces a crisp permanent weather chart!).
* **Standard HF WEFAX Scan Rate (`3-88N2`):** Coast Guard and NOAA high-frequency weather fax broadcasts across $3\text{–}23\text{ MHz}$ synchronize drum/printer scanning to an international standard speed: **the standard scan rate for high-frequency 3 MHz – 23 MHz weather facsimile reception from shore stations is 120 lines per minute (LPM)** {{< q "3-88N2" >}} (with an Index of Cooperation, IOC, of 576).
* **Optimal HF WEFAX Crystal Filter Bandwidth (`3-88N3`):** Because an HF weather fax signal shifts cleanly by $\pm 400\text{ Hz}$ around its center frequency ($800\text{ Hz}$ total black-to-white frequency shift), a standard $2.4\text{ kHz}$ SSB voice filter lets in far too much adjacent HF static while a $500\text{ Hz}$ CW filter clips off the black/white tones! Therefore, **the bandwidth of a good crystal lattice band-pass filter for weather facsimile HF reception is 1 kHz at -6 dB** {{< q "3-88N3" >}}—tightly framing the $800\text{ Hz}$ FSK shift while rejecting neighboring HF interference!

---

## NAVTEX: International Maritime Safety Information (MSI)

**NAVTEX** is a receive-only, automated direct-printing GMDSS radio system delivering **Maritime Safety Information (MSI)**—coastal weather warnings, navigational hazards, ice reports, and SAR alerts—automatically onto a bridge screen or thermal paper roll 24 hours a day.

* **Transmission Mode — SITOR-B / FEC (`3-88N4`):** Because NAVTEX is a one-way shore-to-all-ships broadcast (ships NEVER transmit on NAVTEX frequencies!), it uses the exact one-way time-diversity error-correcting mode you learned in Key Topic 86: **NAVTEX receives MSI broadcasts using SITOR-B or FEC (Forward Error Correction) mode** {{< q "3-88N4" >}}.
* **Primary International Frequency (`3-88N5`):** **518 kHz is the primary frequency used exclusively for NAVTEX broadcasts internationally** {{< q "3-88N5" >}} (always transmitted in English! *(Note for completeness: `490 kHz` is used for local-language NAVTEX, and `4,209.5 kHz` is for tropical HF NAVTEX, but **`518 kHz`** is the exclusive primary international frequency!)*).
* **Smart Message Filtering — Station ID & Subject Indicator (`3-88N6`):** Every NAVTEX broadcast begins with a 4-character header `B1 B2 B3 B4` (`B1` = shore transmitting station letter `A–Z`; `B2` = **subject indicator letter** `A–Z`, such as `A` = Navigational Warning, `B` = Meteorological Warning, `D` = SAR, `E` = Routine Weather Forecast; `B3 B4` = message serial number `01–99`).
  - Essential safety categories (`A` Navigational Warnings, `B` Met Warnings, `D` SAR, and `L` Nav Warnings) can **never** be rejected!
  - For non-mandatory subjects (like routine ice or pilot notices), a bridge officer can program unwanted subject indicator letters to be skipped so the printer isn't buried in irrelevant paper!
  - Accordingly, the receiver suppresses a given message category whenever its **subject indicator matches a letter the operator programmed for rejection** {{< q "3-88N6" >}}. *(Watch the opposite phrasing in the distractors: a category that has NOT been programmed for rejection still prints!)*

{{< diagram src="diagrams/e3-kt88/weather-fax-and-navtex.svg" caption="HF weather facsimile (120 LPM, 1 kHz crystal filter, paper output) and international 518 kHz NAVTEX SITOR-B MSI filtering (3-88N1–3-88N6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **120 Lines Per MINUTE (Not Second!) (`3-88N2`):** Check the units carefully—standard HF WEFAX scan rate is **120 lines per minute**!
- **WEFAX Filter Width (`3-88N3`):** **1 kHz at -6 dB** (not 500 Hz, not 6 kHz!).
- **NAVTEX Frequency (`3-88N5`) & Mode (`3-88N4`):** Always **518 kHz** and **SITOR-B / FEC** (never 2187.5 kHz, which is MF DSC, and never SITOR-A/ARQ!).

{{< pool-quiz >}}
