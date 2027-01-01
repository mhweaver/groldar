# GROLDAR Site-Wide Consistency Pass Tracker

This file tracks the editorial consistency, voice/tone, structure, and cross-chapter flow pass across all **205 content pages** (**34 batches**). Do **not** alter YAML frontmatter `status:` fields (keep `status: "draft"` so `PROGRESS.md` and the strict 5-stage lifecycle in `AGENTS.md` stay untouched).

## Resuming Work

```bash
# Inspect git state and see the next unchecked batches
git status && git log -n 5 --oneline
python3 scripts/check_consistency.py --next --limit 6

# Verify coverage, tracker sync, style/link checks, and full Hugo build
python3 scripts/verify_coverage.py
python3 scripts/progress.py --check
python3 scripts/check_consistency.py --audit <edited-files>
"$HOME/.local/bin/hugo" --gc --minify
```

If `$HOME/.local/bin/hugo` is missing on a fresh VM, install Hugo Extended `0.173.2` (matching `.github/workflows/deploy.yml`):

```bash
mkdir -p "$HOME/.local/bin"
curl -fsSL "https://github.com/gohugoio/hugo/releases/download/v0.173.2/hugo_extended_0.173.2_linux-amd64.tar.gz" | tar -xz -C "$HOME/.local/bin" hugo
"$HOME/.local/bin/hugo" version
```

Process remaining batches in small parallel waves of 2–3 disjoint batches using `Model: "flash"` subagents. Verify every wave with the commands above, check off completed batches (`### [x] ...`) in this file, create 1 commit per batch, and `git push origin main` after each wave.

## Editorial Voice, Structure & Continuity Guide

### 1. Voice & Tone
- Match the calm, clear, authoritative engineering-textbook tone of `content/introduction.md`, the Element/Subelement overviews, and Element 1.
- **Exclamation marks:** Target `0` per chapter (at most `1` only for an authentic high-voltage/RF safety warning; never for math results, definitions, or exam tips).
- **ALL-CAPS emphasis:** Remove shouting words (`BOTH`, `NEVER`, `PARTIALLY`, `ALWAYS`, `TRANSMIT`, `NOT`) and replace with *italics* or light **bold**. Keep real acronyms uppercase (`VHF`, `SSB`, `DSC`, `GMDSS`, `RADAR`, `TR`, `ATR`, `PRF`, `AFC`, `STC`, `MAYDAY`, `PAN-PAN`, `SECURITE`, `ARPA`, `PPI`, `DAC`, `PFN`, `RF`, `IF`, `AF`, `AC`, `DC`, `TTL`, `CMOS`, `EPIRB`, `SART`, `NAVTEX`, `NMEA`).
- **No hype or cheerleading:** Trim phrases like *zooms straight into*, *nails both questions*, *blowing it to smithereens*, *brutal*, *super-strong*, *dead-on*, *Master all four*, or *Check both verbatim*.
- **Natural technical prose:** Replace robotic exam-cram phrasing (`Therefore, **the most correct statement containing...**`, `Explicitly, **the meaning of...**`) with clear, direct explanations carrying `{{< q "ID" >}}`.
- **No brittle choice-letter coaching:** Remove `Read Choice D!`, `Pick Choice D`, `ignore distractor C`, etc. Explain the underlying technical distinction instead.
- **Preserve substance:** Keep all technical facts, worked calculations, equations, diagrams, and modern `47 CFR` vs. 2009 pool notes intact.

### 2. Structure & Formatting
- Replace boilerplate opening headings (`## Overview & Commercial Radio Context`, `## Overview & Shipboard Context`, or similar `## Overview & ...`) with a concise 2–4 sentence opening paragraph directly under the YAML frontmatter. (In Element 1 chapters that start straight with a topical `##` heading, add a brief 1–2 sentence lead paragraph only where it naturally improves flow or connects back to earlier topics.)
- Remove decorative `---` horizontal rules inside Markdown bodies (leave YAML frontmatter `---` delimiters untouched).
- Remove raw backtick or bold question IDs from headings (e.g., `### Average Power vs. Peak Power (\`8-1A3\`)` → `### Average Power vs. Peak Power`).
- In body prose and closing checkpoints, prefer the interactive `{{< q "ID" >}}` shortcode (for the **current page's** question IDs only) over redundant bare `` (`3-50F1`) `` citations. Never place another chapter's question ID inside `{{< q >}}`.
- Unify the closing review H2 heading on every Key Topic page to `## Quick Exam Checkpoints` (keep Element 1's compact 3-column tables; convert Element 3/8's `## Common Exam Pitfalls & Concept Contrasts` to `## Quick Exam Checkpoints` and keep concise bullets/tables cleaned of `!`, ALL-CAPS shouting, choice-letter refs, and raw backtick QIDs). Keep `{{< pool-quiz >}}` at the bottom.

### 3. Light, Natural Cross-Chapter Connections
- Use subpath-safe root-relative Hugo `relref` shortcodes for every internal link, e.g. `[License Requirements]({{< relref "/element-1/kt-02-license-requirements.md" >}})` or `[Element 8: Ship Radar Endorsement]({{< relref "/element-8/_index.md" >}})`. Never use bare relative links or hardcoded `/element-...` paths.
- Aim for **1–3 genuinely useful inline links per chapter** woven naturally into sentences (0 is fine if truly standalone; never append a boilerplate "Related Chapters" list).
- **Never use formulaic signposting** like "In the next chapter, we will cover X" or "In the previous chapter, we learned Y" (the site already renders `← Previous` / `Next →` navigation).
- Prioritize natural continuity for:
  1. Multi-part/paired topics (`-1` → `-2`, `Logkeeping` → `Log Entries`, `VHF Equipment Controls` → `VHF Channel Selection`, `MF-HF Equipment Controls` → `MF-HF Frequency & Emission Selection`, `Equipment Faults-1..4`).
  2. Sequential signal chains and workflows (e.g., E3 Subelement F superheterodyne chain, E8 closed radar loop).
  3. Genuine conceptual overlap or forward references (e.g., E1 mentioning DSC/NAVTEX/radar maintenance; E3 introducing RC time constants, op-amp comparators, marine systems, or radar fundamentals explored deeper in E1/E8).

### 4. Non-Negotiable Constraints
- Never change frontmatter `status:`, `questions:`, `element:`, `subelement:`, `key_topic:`, `weight:`, or `sources:`.
- Never drop or alter any `{{< q "ID" >}}`, `{{< diagram ... >}}`, `{{< formula ... >}}`, or `{{< pool-quiz >}}` shortcode.
- Never retype official FCC question stems (>= 30 chars) verbatim into Markdown prose.
- Never edit `data/pools/`, `themes/`, `assets/`, `scripts/diagrams/`, or `PROGRESS.md`.

## Batches (34 Total · 205 Pages)

### [x] B00: Guide & Element Overviews
- `content/introduction.md`
- `content/element-1/_index.md`
- `content/element-3/_index.md`
- `content/element-8/_index.md`

### [x] E1-A: Element 1 Subelement A: Rules & Regulations
- `content/element-1/subelement-a/_index.md`
- `content/element-1/kt-01-equipment-requirements.md`
- `content/element-1/kt-02-license-requirements.md`
- `content/element-1/kt-03-watchkeeping.md`
- `content/element-1/kt-04-logkeeping.md`
- `content/element-1/kt-05-log-entries.md`
- `content/element-1/kt-06-miscellaneous-rules-regulations.md`

### [x] E1-B: Element 1 Subelement B: Communications Procedures
- `content/element-1/subelement-b/_index.md`
- `content/element-1/kt-07-bridge-to-bridge-operations.md`
- `content/element-1/kt-08-operating-procedures-1.md`
- `content/element-1/kt-09-operating-procedures-2.md`
- `content/element-1/kt-10-distress-communications.md`
- `content/element-1/kt-11-urgency-and-safety-communications.md`
- `content/element-1/kt-12-gmdss.md`

### [x] E1-C: Element 1 Subelement C: Equipment Operations
- `content/element-1/subelement-c/_index.md`
- `content/element-1/kt-13-vhf-equipment-controls.md`
- `content/element-1/kt-14-vhf-channel-selection.md`
- `content/element-1/kt-15-mf-hf-equipment-controls.md`
- `content/element-1/kt-16-mf-hf-frequency-emission-selection.md`
- `content/element-1/kt-17-equipment-tests.md`
- `content/element-1/kt-18-equipment-faults.md`

### [x] E1-D: Element 1 Subelement D: Other Equipment
- `content/element-1/subelement-d/_index.md`
- `content/element-1/kt-19-antennas.md`
- `content/element-1/kt-20-power-sources.md`
- `content/element-1/kt-21-epirbs.md`
- `content/element-1/kt-22-sarts.md`
- `content/element-1/kt-23-survival-craft-vhf.md`
- `content/element-1/kt-24-navtex.md`

### [x] E3-A: Element 3 Subelement A: Principles
- `content/element-3/subelement-a/_index.md`
- `content/element-3/kt-01-electrical-elements.md`
- `content/element-3/kt-02-magnetism.md`
- `content/element-3/kt-03-materials.md`
- `content/element-3/kt-04-resistance-capacitance-inductance.md`
- `content/element-3/kt-05-semi-conductors.md`
- `content/element-3/kt-06-electrical-measurements.md`
- `content/element-3/kt-07-waveforms.md`
- `content/element-3/kt-08-conduction.md`

### [x] E3-B1: Element 3 Subelement B: Electrical Math (Part 1: KT 09–13)
- `content/element-3/subelement-b/_index.md`
- `content/element-3/kt-09-ohms-law-1.md`
- `content/element-3/kt-10-ohms-law-2.md`
- `content/element-3/kt-11-frequency.md`
- `content/element-3/kt-12-waveforms.md`
- `content/element-3/kt-13-power-relationships.md`

### [x] E3-B2: Element 3 Subelement B: Electrical Math (Part 2: KT 14–18)
- `content/element-3/kt-14-rc-time-constants-1.md`
- `content/element-3/kt-15-rc-time-constants-2.md`
- `content/element-3/kt-16-impedance-networks-1.md`
- `content/element-3/kt-17-impedance-networks-2.md`
- `content/element-3/kt-18-calculations.md`

### [x] E3-C1: Element 3 Subelement C: Components (Part 1: KT 19–23)
- `content/element-3/subelement-c/_index.md`
- `content/element-3/kt-19-photoconductive-devices.md`
- `content/element-3/kt-20-capacitors.md`
- `content/element-3/kt-21-transformers.md`
- `content/element-3/kt-22-voltage-regulators-zener-diodes.md`
- `content/element-3/kt-23-scrs-triacs.md`

### [x] E3-C2: Element 3 Subelement C: Components (Part 2: KT 24–28)
- `content/element-3/kt-24-diodes.md`
- `content/element-3/kt-25-transistors-1.md`
- `content/element-3/kt-26-transistors-2.md`
- `content/element-3/kt-27-light-emitting-diodes.md`
- `content/element-3/kt-28-devices.md`

### [x] E3-D: Element 3 Subelement D: Circuits
- `content/element-3/subelement-d/_index.md`
- `content/element-3/kt-29-r-l-c-circuits.md`
- `content/element-3/kt-30-op-amps.md`
- `content/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md`
- `content/element-3/kt-32-schematics.md`

### [x] E3-E: Element 3 Subelement E: Digital Logic
- `content/element-3/subelement-e/_index.md`
- `content/element-3/kt-33-types-of-logic.md`
- `content/element-3/kt-34-logic-gates.md`
- `content/element-3/kt-35-logic-levels.md`
- `content/element-3/kt-36-flip-flops.md`
- `content/element-3/kt-37-multivibrators.md`
- `content/element-3/kt-38-memory.md`
- `content/element-3/kt-39-microprocessors.md`
- `content/element-3/kt-40-counters-dividers-converters.md`

### [x] E3-F1: Element 3 Subelement F: Receivers (Part 1: KT 41–45)
- `content/element-3/subelement-f/_index.md`
- `content/element-3/kt-41-receiver-theory.md`
- `content/element-3/kt-42-rf-amplifiers.md`
- `content/element-3/kt-43-oscillators.md`
- `content/element-3/kt-44-mixers.md`
- `content/element-3/kt-45-if-amplifiers.md`

### [x] E3-F2: Element 3 Subelement F: Receivers (Part 2: KT 46–50)
- `content/element-3/kt-46-filters-and-if-amplifiers.md`
- `content/element-3/kt-47-filters.md`
- `content/element-3/kt-48-detectors.md`
- `content/element-3/kt-49-audio-squelch-circuits.md`
- `content/element-3/kt-50-receiver-performance.md`

### [x] E3-G: Element 3 Subelement G: Transmitters
- `content/element-3/subelement-g/_index.md`
- `content/element-3/kt-51-amplifiers-1.md`
- `content/element-3/kt-52-amplifiers-2.md`
- `content/element-3/kt-53-oscillators-modulators.md`
- `content/element-3/kt-54-resonance-tuning-networks.md`
- `content/element-3/kt-55-ssb-transmitters.md`
- `content/element-3/kt-56-technology.md`

### [x] E3-H: Element 3 Subelement H: Modulation
- `content/element-3/subelement-h/_index.md`
- `content/element-3/kt-57-frequency-modulation.md`
- `content/element-3/kt-58-ssb-modulation.md`
- `content/element-3/kt-59-pulse-modulation.md`

### [x] E3-I: Element 3 Subelement I: Power Sources
- `content/element-3/subelement-i/_index.md`
- `content/element-3/kt-60-batteries-1.md`
- `content/element-3/kt-61-batteries-2.md`
- `content/element-3/kt-62-motors-generators.md`

### [x] E3-J: Element 3 Subelement J: Antennas
- `content/element-3/subelement-j/_index.md`
- `content/element-3/kt-63-antenna-theory.md`
- `content/element-3/kt-64-voltage-current-and-power-relationships.md`
- `content/element-3/kt-65-frequency-and-bandwidth.md`
- `content/element-3/kt-66-transmission-lines.md`
- `content/element-3/kt-67-effective-radiated-power.md`

### [x] E3-K: Element 3 Subelement K: Aircraft
- `content/element-3/subelement-k/_index.md`
- `content/element-3/kt-68-distance-measuring-equipment.md`
- `content/element-3/kt-69-vhf-omnidirectional-range-vor.md`
- `content/element-3/kt-70-instrument-landing-system-ils.md`
- `content/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md`
- `content/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md`
- `content/element-3/kt-73-equipment-functions.md`

### [x] E3-L: Element 3 Subelement L: Installation, Maintenance & Repair
- `content/element-3/subelement-l/_index.md`
- `content/element-3/kt-74-indicating-meters.md`
- `content/element-3/kt-75-test-equipment.md`
- `content/element-3/kt-76-oscilloscopes.md`
- `content/element-3/kt-77-specialized-instruments.md`
- `content/element-3/kt-78-measurement-procedures.md`
- `content/element-3/kt-79-repair-procedures.md`
- `content/element-3/kt-80-installation-codes-procedures.md`
- `content/element-3/kt-81-troubleshooting.md`

### [x] E3-M: Element 3 Subelement M: Communications Technology
- `content/element-3/subelement-m/_index.md`
- `content/element-3/kt-82-types-of-transmissions.md`
- `content/element-3/kt-83-coding-and-multiplexing.md`
- `content/element-3/kt-84-signal-processing-software-and-codes.md`

### [x] E3-N: Element 3 Subelement N: Marine
- `content/element-3/subelement-n/_index.md`
- `content/element-3/kt-85-vhf.md`
- `content/element-3/kt-86-mf-hf-ssb-sitor.md`
- `content/element-3/kt-87-survival-craft-equipment-vhf-sarts-epirbs.md`
- `content/element-3/kt-88-fax-navtex.md`
- `content/element-3/kt-89-nmea-data.md`

### [x] E3-O: Element 3 Subelement O: RADAR
- `content/element-3/subelement-o/_index.md`
- `content/element-3/kt-90-radar-theory.md`
- `content/element-3/kt-91-components.md`
- `content/element-3/kt-92-range-pulse-width-repetition-rate.md`
- `content/element-3/kt-93-antennas-waveguides.md`
- `content/element-3/kt-94-radar-equipment.md`

### [x] E3-P: Element 3 Subelement P: Satellite
- `content/element-3/subelement-p/_index.md`
- `content/element-3/kt-95-low-earth-orbit-systems.md`
- `content/element-3/kt-96-inmarsat-communications-systems-1.md`
- `content/element-3/kt-97-inmarsat-communications-systems-2.md`
- `content/element-3/kt-98-gps.md`

### [x] E3-Q: Element 3 Subelement Q: SAFETY
- `content/element-3/subelement-q/_index.md`
- `content/element-3/kt-99-radiation-exposure.md`
- `content/element-3/kt-100-safety-steps.md`

### [x] E8-A1: Element 8 Subelement A: RADAR Principles (Part 1: KT 01–05)
- `content/element-8/subelement-a/_index.md`
- `content/element-8/kt-01-marine-radar-systems.md`
- `content/element-8/kt-02-distance-and-time.md`
- `content/element-8/kt-03-frequency-and-wavelength.md`
- `content/element-8/kt-04-power-pulse-width-prr.md`
- `content/element-8/kt-05-range-pulse-width-prf.md`

### [x] E8-A2: Element 8 Subelement A: RADAR Principles (Part 2: KT 06–10)
- `content/element-8/kt-06-pulse-width-pulse-repetition-rates.md`
- `content/element-8/kt-07-components-1.md`
- `content/element-8/kt-08-components-2.md`
- `content/element-8/kt-09-circuits-1.md`
- `content/element-8/kt-10-circuits-2.md`

### [x] E8-B: Element 8 Subelement B: Transmitting Systems
- `content/element-8/subelement-b/_index.md`
- `content/element-8/kt-11-transmitting-systems.md`
- `content/element-8/kt-12-magnetrons.md`
- `content/element-8/kt-13-modulation.md`
- `content/element-8/kt-14-pulse-forming-networks-modulation.md`
- `content/element-8/kt-15-tr-atr-circulators-directional-couplers-1.md`
- `content/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md`
- `content/element-8/kt-17-timer-trigger-synchronizer-circuits.md`
- `content/element-8/kt-18-power-supplies.md`

### [x] E8-C1: Element 8 Subelement C: Receiving Systems (Part 1: KT 19–23)
- `content/element-8/subelement-c/_index.md`
- `content/element-8/kt-19-receiving-systems.md`
- `content/element-8/kt-20-mixers.md`
- `content/element-8/kt-21-local-oscillators.md`
- `content/element-8/kt-22-amplifiers.md`
- `content/element-8/kt-23-detectors-video-amplifiers.md`

### [x] E8-C2: Element 8 Subelement C: Receiving Systems (Part 2: KT 24–28)
- `content/element-8/kt-24-automatic-frequency-control-afc.md`
- `content/element-8/kt-25-sea-clutter-stc.md`
- `content/element-8/kt-26-power-supplies.md`
- `content/element-8/kt-27-interference-issues.md`
- `content/element-8/kt-28-miscellaneous.md`

### [x] E8-D1: Element 8 Subelement D: Display & Control Systems (Part 1: KT 29–33)
- `content/element-8/subelement-d/_index.md`
- `content/element-8/kt-29-displays.md`
- `content/element-8/kt-30-video-amplifiers-and-sweep-circuits.md`
- `content/element-8/kt-31-timing-circuits.md`
- `content/element-8/kt-32-fixed-range-markers.md`
- `content/element-8/kt-33-variable-range-markers.md`

### [x] E8-D2: Element 8 Subelement D: Display & Control Systems (Part 2: KT 34–38)
- `content/element-8/kt-34-ebl-azimuth-and-true-bearing.md`
- `content/element-8/kt-35-memory-systems.md`
- `content/element-8/kt-36-arpa-cas.md`
- `content/element-8/kt-37-display-system-power-supplies.md`
- `content/element-8/kt-38-miscellaneous.md`

### [x] E8-E: Element 8 Subelement E: Antenna Systems
- `content/element-8/subelement-e/_index.md`
- `content/element-8/kt-39-antenna-systems.md`
- `content/element-8/kt-40-transmission-lines.md`
- `content/element-8/kt-41-antenna-to-display-interface.md`
- `content/element-8/kt-42-waveguides-1.md`
- `content/element-8/kt-43-waveguides-2.md`

### [ ] E8-F: Element 8 Subelement F: Installation, Maintenance & Repair
- `content/element-8/subelement-f/_index.md`
- `content/element-8/kt-44-equipment-faults-1.md`
- `content/element-8/kt-45-equipment-faults-2.md`
- `content/element-8/kt-46-equipment-faults-3.md`
- `content/element-8/kt-47-equipment-faults-4.md`
- `content/element-8/kt-48-maintenance.md`
- `content/element-8/kt-49-installation.md`
- `content/element-8/kt-50-safety.md`
