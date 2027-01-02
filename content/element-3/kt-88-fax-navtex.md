---
title: "FAX, NAVTEX"
element: 3
subelement: "N"
subelement_title: "Marine"
key_topic: 88
weight: 88
status: "fact-checked"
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

Ocean-going vessels receive two continuous automated streams of meteorological and navigational broadcasts without satellite airtime charges: **HF Weather Facsimile (WEFAX)** charts showing synoptic surface pressure isobars, storms, and wave forecasts, and **NAVTEX** (*Navigational Telex*), the automated medium-frequency GMDSS safety printer covered operationally in [Element 1 NAVTEX]({{< relref "/element-1/kt-24-navtex.md" >}}). At the technician level, servicing these systems focuses on facsimile scan rates, IF filter bandwidth, SITOR-B broadcast mode, and message-header filtering.

## HF Radio Weather Facsimile (WEFAX)

* **Definition of Facsimile:** Unlike motion video or slow-scan television displayed transiently on a screen, **facsimile is the transmission of printed pictures for permanent display on paper** {{< q "3-88N1" >}}. A weather map is scanned line by line into audio tones ($1{,}500\text{ Hz}$ black, $2{,}300\text{ Hz}$ white, shifted $\pm 400\text{ Hz}$ around a $1{,}900\text{ Hz}$ center) so the vessel's thermal printer or recorder produces a permanent paper chart.
* **Standard HF WEFAX Scan Rate:** Coast Guard and NOAA high-frequency weather facsimile broadcasts across $3\text{–}23\text{ MHz}$ synchronize drum and printer timing to an international standard scan rate of **120 lines per minute (LPM)** {{< q "3-88N2" >}} (with an Index of Cooperation of 576).
* **Optimal HF WEFAX Crystal Filter Bandwidth:** Because an HF WEFAX signal shifts $\pm 400\text{ Hz}$ ($800\text{ Hz}$ total black-to-white shift), a $2.4\text{ kHz}$ SSB voice filter admits excess adjacent static while a $500\text{ Hz}$ CW filter clips the shifted tones. A crystal lattice band-pass filter with a bandwidth of **1 kHz at -6 dB** {{< q "3-88N3" >}} frames the $800\text{ Hz}$ FSK shift cleanly while rejecting neighboring HF interference.

## NAVTEX: International Maritime Safety Information (MSI)

**NAVTEX** is a receive-only, automated direct-printing GMDSS radio system delivering **Maritime Safety Information (MSI)**—coastal weather warnings, navigational hazards, ice reports, and SAR bulletins—to a bridge screen or thermal paper roll 24 hours a day.

* **Transmission Mode — SITOR-B / FEC:** Because NAVTEX is a one-way shore-to-ship broadcast where vessels never transmit back on the NAVTEX frequency, it uses the one-way time-diversity error-correcting protocol explained in [MF-HF, SSB-SITOR]({{< relref "/element-3/kt-86-mf-hf-ssb-sitor.md" >}}): **SITOR-B or FEC (Forward Error Correction) mode** {{< q "3-88N4" >}}.
* **Primary International Frequency:** The primary frequency used exclusively for international English-language NAVTEX broadcasts is **518 kHz** {{< q "3-88N5" >}}. Local-language broadcasts use $490\text{ kHz}$ and tropical HF NAVTEX uses $4{,}209.5\text{ kHz}$, but $518\text{ kHz}$ is the sole primary international frequency.
* **Message Filtering — Station ID and Subject Indicator:** Every NAVTEX broadcast begins with a four-character header `B1 B2 B3 B4`, where `B1` identifies the coast transmitting station (`A–Z`), `B2` is the **subject indicator** letter (`A` = Navigational Warning, `B` = Meteorological Warning, `D` = SAR, `E` = Routine Weather Forecast, and so on), and `B3 B4` gives the serial number (`01–99`).
  - Mandatory safety categories (`A`, `B`, `D`, and `L`) cannot be deselected by the operator.
  - For non-mandatory subjects such as routine ice or pilot notices, the watch officer can program unwanted subject letters to be ignored so routine traffic does not clutter the printout.
  - Accordingly, the receiver suppresses a given message category whenever its **subject indicator matches a letter the operator programmed for rejection** {{< q "3-88N6" >}}.

{{< diagram src="diagrams/e3-kt88/weather-fax-and-navtex.svg" caption="HF weather facsimile (120 LPM, 1 kHz crystal filter, paper output) and international 518 kHz NAVTEX SITOR-B MSI filtering (3-88N1–3-88N6)." >}}

## Quick Exam Checkpoints

- **WEFAX Purpose and Scan Rate:** Facsimile transmits **printed pictures for permanent display on paper** {{< q "3-88N1" >}} at **120 lines per minute** (not per second) across $3\text{–}23\text{ MHz}$ {{< q "3-88N2" >}}.
- **WEFAX Filter Bandwidth:** An HF weather fax receiver uses a **1 kHz at -6 dB** crystal lattice band-pass filter {{< q "3-88N3" >}} rather than 500 Hz or 6 kHz.
- **NAVTEX Frequency, Mode, and Filtering:** International NAVTEX broadcasts on **518 kHz** {{< q "3-88N5" >}} using **SITOR-B / FEC** {{< q "3-88N4" >}}, and the receiver skips a category only when its **subject indicator letter is programmed for rejection** {{< q "3-88N6" >}}.

{{< pool-quiz >}}
