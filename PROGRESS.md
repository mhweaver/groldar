# GROLDAR Editorial Progress Tracker

Generated directly from YAML frontmatter `status:` fields by `python3 scripts/progress.py --write`. Do not edit checkmarks by hand — update the page's frontmatter and rerun the generator.

## Workflow Stages (Strict Order)

1. `stub` — Needs prose drafted (`DRAFT · Stub`)
2. `draft` — Prose drafted; needs AI fact-check (`DRAFT · Drafted`)
3. `fact-checked` — AI fact-checked; needs AI review (`DRAFT · AI Fact-Checked`)
4. `ai-reviewed` — AI reviewed; needs human review/approval (`DRAFT · AI Reviewed`)
5. `approved` — Human reviewed & approved (all `DRAFT` indicators removed)

## Resuming Work

```bash
# Check the next Element 1 page(s) awaiting prose drafting
python3 scripts/progress.py --element 1 --stage draft --next --limit 5

# Check the next page(s) awaiting AI fact-check, AI review, or human approval
python3 scripts/progress.py --element 1 --stage fact-checked --next --limit 5
python3 scripts/progress.py --element 1 --stage ai-reviewed --next --limit 5
python3 scripts/progress.py --element 1 --stage approved --next --limit 5

# Regenerate this file after updating frontmatter
python3 scripts/progress.py --write
```

## Summary

| Scope | Total Pages | Stub | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Guide Pages | 1 | 0 | 0 | 1 | 0 | 0 |
| Element 1 | 29 | 0 | 0 | 29 | 0 | 0 |
| Element 3 | 118 | 0 | 0 | 118 | 0 | 0 |
| Element 8 | 57 | 0 | 0 | 57 | 0 | 0 |
| **Total** | **205** | **0** | **0** | **205** | **0** | **0** |

## General Guide Pages (1/1 drafted or further)

| Page | File | Status | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Introduction & Exam Guide** | `content/introduction.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |

## Element 1 (29/29 drafted or further)

| Page | File | Status | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Element 1 Overview** | `content/element-1/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement A: Rules & Regulations** | `content/element-1/subelement-a/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 01: Equipment Requirements | `content/element-1/kt-01-equipment-requirements.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 02: License Requirements | `content/element-1/kt-02-license-requirements.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 03: Watchkeeping | `content/element-1/kt-03-watchkeeping.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 04: Logkeeping | `content/element-1/kt-04-logkeeping.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 05: Log Entries | `content/element-1/kt-05-log-entries.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 06: Miscellaneous Rules & Regulations | `content/element-1/kt-06-miscellaneous-rules-regulations.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement B: Communications Procedures** | `content/element-1/subelement-b/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 07: Bridge-to-Bridge Operations | `content/element-1/kt-07-bridge-to-bridge-operations.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 08: Operating Procedures-1 | `content/element-1/kt-08-operating-procedures-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 09: Operating Procedures-2 | `content/element-1/kt-09-operating-procedures-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 10: Distress Communications | `content/element-1/kt-10-distress-communications.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 11: Urgency and Safety Communications | `content/element-1/kt-11-urgency-and-safety-communications.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 12: GMDSS | `content/element-1/kt-12-gmdss.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement C: Equipment Operations** | `content/element-1/subelement-c/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 13: VHF Equipment Controls | `content/element-1/kt-13-vhf-equipment-controls.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 14: VHF Channel Selection | `content/element-1/kt-14-vhf-channel-selection.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 15: MF-HF Equipment Controls | `content/element-1/kt-15-mf-hf-equipment-controls.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 16: MF-HF Frequency & Emission Selection | `content/element-1/kt-16-mf-hf-frequency-emission-selection.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 17: Equipment Tests | `content/element-1/kt-17-equipment-tests.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 18: Equipment Faults | `content/element-1/kt-18-equipment-faults.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement D: Other Equipment** | `content/element-1/subelement-d/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 19: Antennas | `content/element-1/kt-19-antennas.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 20: Power Sources | `content/element-1/kt-20-power-sources.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 21: EPIRBs | `content/element-1/kt-21-epirbs.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 22: SARTs | `content/element-1/kt-22-sarts.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 23: Survival Craft VHF | `content/element-1/kt-23-survival-craft-vhf.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 24: NAVTEX | `content/element-1/kt-24-navtex.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |

## Element 3 (118/118 drafted or further)

| Page | File | Status | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Element 3 Overview** | `content/element-3/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement A: Principles** | `content/element-3/subelement-a/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 01: Electrical Elements | `content/element-3/kt-01-electrical-elements.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 02: Magnetism | `content/element-3/kt-02-magnetism.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 03: Materials | `content/element-3/kt-03-materials.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 04: Resistance, Capacitance & Inductance | `content/element-3/kt-04-resistance-capacitance-inductance.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 05: Semi-conductors | `content/element-3/kt-05-semi-conductors.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 06: Electrical Measurements | `content/element-3/kt-06-electrical-measurements.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 07: Waveforms | `content/element-3/kt-07-waveforms.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 08: Conduction | `content/element-3/kt-08-conduction.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement B: Electrical Math** | `content/element-3/subelement-b/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 09: Ohm’s Law-1 | `content/element-3/kt-09-ohms-law-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 10: Ohm’s Law-2 | `content/element-3/kt-10-ohms-law-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 11: Frequency | `content/element-3/kt-11-frequency.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 12: Waveforms | `content/element-3/kt-12-waveforms.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 13: Power Relationships | `content/element-3/kt-13-power-relationships.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 14: RC Time Constants-1 | `content/element-3/kt-14-rc-time-constants-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 15: RC Time Constants-2 | `content/element-3/kt-15-rc-time-constants-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 16: Impedance Networks-1 | `content/element-3/kt-16-impedance-networks-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 17: Impedance Networks-2 | `content/element-3/kt-17-impedance-networks-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 18: Calculations | `content/element-3/kt-18-calculations.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement C: Components** | `content/element-3/subelement-c/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 19: Photoconductive Devices | `content/element-3/kt-19-photoconductive-devices.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 20: Capacitors | `content/element-3/kt-20-capacitors.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 21: Transformers | `content/element-3/kt-21-transformers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 22: Voltage Regulators, Zener Diodes | `content/element-3/kt-22-voltage-regulators-zener-diodes.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 23: SCRs, Triacs | `content/element-3/kt-23-scrs-triacs.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 24: Diodes | `content/element-3/kt-24-diodes.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 25: Transistors-1 | `content/element-3/kt-25-transistors-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 26: Transistors-2 | `content/element-3/kt-26-transistors-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 27: Light Emitting Diodes | `content/element-3/kt-27-light-emitting-diodes.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 28: Devices | `content/element-3/kt-28-devices.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement D: Circuits** | `content/element-3/subelement-d/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 29: R-L-C Circuits | `content/element-3/kt-29-r-l-c-circuits.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 30: Op Amps | `content/element-3/kt-30-op-amps.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 31: Phase Locked Loops (PLLs); Voltage Controlled Oscillators (VCOs); Mixers | `content/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 32: Schematics | `content/element-3/kt-32-schematics.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement E: Digital Logic** | `content/element-3/subelement-e/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 33: Types of Logic | `content/element-3/kt-33-types-of-logic.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 34: Logic Gates | `content/element-3/kt-34-logic-gates.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 35: Logic Levels | `content/element-3/kt-35-logic-levels.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 36: Flip-Flops | `content/element-3/kt-36-flip-flops.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 37: Multivibrators | `content/element-3/kt-37-multivibrators.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 38: Memory | `content/element-3/kt-38-memory.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 39: Microprocessors | `content/element-3/kt-39-microprocessors.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 40: Counters, Dividers, Converters | `content/element-3/kt-40-counters-dividers-converters.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement F: Receivers** | `content/element-3/subelement-f/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 41: Receiver Theory | `content/element-3/kt-41-receiver-theory.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 42: RF Amplifiers | `content/element-3/kt-42-rf-amplifiers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 43: Oscillators | `content/element-3/kt-43-oscillators.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 44: Mixers | `content/element-3/kt-44-mixers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 45: IF Amplifiers | `content/element-3/kt-45-if-amplifiers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 46: Filters and IF Amplifiers | `content/element-3/kt-46-filters-and-if-amplifiers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 47: Filters | `content/element-3/kt-47-filters.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 48: Detectors | `content/element-3/kt-48-detectors.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 49: Audio & Squelch Circuits | `content/element-3/kt-49-audio-squelch-circuits.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 50: Receiver Performance | `content/element-3/kt-50-receiver-performance.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement G: Transmitters** | `content/element-3/subelement-g/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 51: Amplifiers-1 | `content/element-3/kt-51-amplifiers-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 52: Amplifiers-2 | `content/element-3/kt-52-amplifiers-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 53: Oscillators & Modulators | `content/element-3/kt-53-oscillators-modulators.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 54: Resonance - Tuning Networks | `content/element-3/kt-54-resonance-tuning-networks.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 55: SSB Transmitters | `content/element-3/kt-55-ssb-transmitters.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 56: Technology | `content/element-3/kt-56-technology.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement H: Modulation** | `content/element-3/subelement-h/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 57: Frequency Modulation | `content/element-3/kt-57-frequency-modulation.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 58: SSB Modulation | `content/element-3/kt-58-ssb-modulation.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 59: Pulse Modulation | `content/element-3/kt-59-pulse-modulation.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement I: Power Sources** | `content/element-3/subelement-i/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 60: Batteries-1 | `content/element-3/kt-60-batteries-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 61: Batteries-2 | `content/element-3/kt-61-batteries-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 62: Motors & Generators | `content/element-3/kt-62-motors-generators.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement J: Antennas** | `content/element-3/subelement-j/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 63: Antenna Theory | `content/element-3/kt-63-antenna-theory.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 64: Voltage, Current and Power Relationships | `content/element-3/kt-64-voltage-current-and-power-relationships.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 65: Frequency and Bandwidth | `content/element-3/kt-65-frequency-and-bandwidth.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 66: Transmission Lines | `content/element-3/kt-66-transmission-lines.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 67: Effective Radiated Power | `content/element-3/kt-67-effective-radiated-power.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement K: Aircraft** | `content/element-3/subelement-k/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 68: Distance Measuring Equipment | `content/element-3/kt-68-distance-measuring-equipment.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 69: VHF Omnidirectional Range (VOR) | `content/element-3/kt-69-vhf-omnidirectional-range-vor.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 70: Instrument Landing System (ILS) | `content/element-3/kt-70-instrument-landing-system-ils.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 71: Automatic Direction Finding Equipment (ADF) & Transponders | `content/element-3/kt-71-automatic-direction-finding-equipment-adf-transponders.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 72: Aircraft Antenna Systems and Frequencies | `content/element-3/kt-72-aircraft-antenna-systems-and-frequencies.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 73: Equipment Functions | `content/element-3/kt-73-equipment-functions.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement L: Installation, Maintenance & Repair** | `content/element-3/subelement-l/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 74: Indicating Meters | `content/element-3/kt-74-indicating-meters.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 75: Test Equipment | `content/element-3/kt-75-test-equipment.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 76: Oscilloscopes | `content/element-3/kt-76-oscilloscopes.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 77: Specialized Instruments | `content/element-3/kt-77-specialized-instruments.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 78: Measurement Procedures | `content/element-3/kt-78-measurement-procedures.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 79: Repair Procedures | `content/element-3/kt-79-repair-procedures.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 80: Installation Codes & Procedures | `content/element-3/kt-80-installation-codes-procedures.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 81: Troubleshooting | `content/element-3/kt-81-troubleshooting.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement M: Communications Technology** | `content/element-3/subelement-m/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 82: Types of Transmissions | `content/element-3/kt-82-types-of-transmissions.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 83: Coding and Multiplexing | `content/element-3/kt-83-coding-and-multiplexing.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 84: Signal Processing, Software and Codes | `content/element-3/kt-84-signal-processing-software-and-codes.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement N: Marine** | `content/element-3/subelement-n/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 85: VHF | `content/element-3/kt-85-vhf.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 86: MF-HF, SSB-SITOR | `content/element-3/kt-86-mf-hf-ssb-sitor.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 87: Survival Craft Equipment: VHF, SARTs & EPIRBs | `content/element-3/kt-87-survival-craft-equipment-vhf-sarts-epirbs.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 88: FAX, NAVTEX | `content/element-3/kt-88-fax-navtex.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 89: NMEA Data | `content/element-3/kt-89-nmea-data.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement O: RADAR** | `content/element-3/subelement-o/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 90: RADAR Theory | `content/element-3/kt-90-radar-theory.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 91: Components | `content/element-3/kt-91-components.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 92: Range, Pulse Width & Repetition Rate | `content/element-3/kt-92-range-pulse-width-repetition-rate.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 93: Antennas & Waveguides | `content/element-3/kt-93-antennas-waveguides.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 94: RADAR Equipment | `content/element-3/kt-94-radar-equipment.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement P: Satellite** | `content/element-3/subelement-p/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 95: Low Earth Orbit Systems | `content/element-3/kt-95-low-earth-orbit-systems.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 96: INMARSAT Communications Systems-1 | `content/element-3/kt-96-inmarsat-communications-systems-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 97: INMARSAT Communications Systems-2 | `content/element-3/kt-97-inmarsat-communications-systems-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 98: GPS | `content/element-3/kt-98-gps.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement Q: SAFETY** | `content/element-3/subelement-q/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 99: Radiation Exposure | `content/element-3/kt-99-radiation-exposure.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 100: Safety Steps | `content/element-3/kt-100-safety-steps.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |

## Element 8 (57/57 drafted or further)

| Page | File | Status | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Element 8 Overview** | `content/element-8/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement A: RADAR Principles** | `content/element-8/subelement-a/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 01: Marine RADAR Systems | `content/element-8/kt-01-marine-radar-systems.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 02: Distance and Time | `content/element-8/kt-02-distance-and-time.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 03: Frequency and Wavelength | `content/element-8/kt-03-frequency-and-wavelength.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 04: Power, Pulse Width, PRR | `content/element-8/kt-04-power-pulse-width-prr.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 05: Range, Pulse Width, PRF | `content/element-8/kt-05-range-pulse-width-prf.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 06: Pulse Width - Pulse Repetition Rates | `content/element-8/kt-06-pulse-width-pulse-repetition-rates.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 07: Components-1 | `content/element-8/kt-07-components-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 08: Components-2 | `content/element-8/kt-08-components-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 09: Circuits-1 | `content/element-8/kt-09-circuits-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 10: Circuits-2 | `content/element-8/kt-10-circuits-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement B: Transmitting Systems** | `content/element-8/subelement-b/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 11: Transmitting Systems | `content/element-8/kt-11-transmitting-systems.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 12: Magnetrons | `content/element-8/kt-12-magnetrons.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 13: Modulation | `content/element-8/kt-13-modulation.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 14: Pulse Forming Networks Modulation | `content/element-8/kt-14-pulse-forming-networks-modulation.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 15: TR - ATR - Circulators - Directional Couplers-1 | `content/element-8/kt-15-tr-atr-circulators-directional-couplers-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 16: TR - ATR - Circulators - Directional Couplers-2 | `content/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 17: Timer - Trigger - Synchronizer Circuits | `content/element-8/kt-17-timer-trigger-synchronizer-circuits.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 18: Power Supplies | `content/element-8/kt-18-power-supplies.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement C: Receiving Systems** | `content/element-8/subelement-c/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 19: Receiving Systems | `content/element-8/kt-19-receiving-systems.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 20: Mixers | `content/element-8/kt-20-mixers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 21: Local Oscillators | `content/element-8/kt-21-local-oscillators.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 22: Amplifiers | `content/element-8/kt-22-amplifiers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 23: Detectors - Video Amplifiers | `content/element-8/kt-23-detectors-video-amplifiers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 24: Automatic Frequency Control - AFC | `content/element-8/kt-24-automatic-frequency-control-afc.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 25: Sea Clutter - STC | `content/element-8/kt-25-sea-clutter-stc.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 26: Power Supplies | `content/element-8/kt-26-power-supplies.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 27: Interference Issues | `content/element-8/kt-27-interference-issues.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 28: Miscellaneous | `content/element-8/kt-28-miscellaneous.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement D: Display & Control Systems** | `content/element-8/subelement-d/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 29: Displays | `content/element-8/kt-29-displays.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 30: Video Amplifiers and Sweep Circuits | `content/element-8/kt-30-video-amplifiers-and-sweep-circuits.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 31: Timing Circuits | `content/element-8/kt-31-timing-circuits.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 32: Fixed Range Markers | `content/element-8/kt-32-fixed-range-markers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 33: Variable Range Markers | `content/element-8/kt-33-variable-range-markers.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 34: EBL, Azimuth and True Bearing | `content/element-8/kt-34-ebl-azimuth-and-true-bearing.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 35: Memory Systems | `content/element-8/kt-35-memory-systems.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 36: ARPA - CAS | `content/element-8/kt-36-arpa-cas.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 37: Display System Power Supplies | `content/element-8/kt-37-display-system-power-supplies.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 38: Miscellaneous | `content/element-8/kt-38-miscellaneous.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement E: Antenna Systems** | `content/element-8/subelement-e/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 39: Antenna Systems | `content/element-8/kt-39-antenna-systems.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 40: Transmission Lines | `content/element-8/kt-40-transmission-lines.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 41: Antenna to Display Interface | `content/element-8/kt-41-antenna-to-display-interface.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 42: Waveguides-1 | `content/element-8/kt-42-waveguides-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 43: Waveguides-2 | `content/element-8/kt-43-waveguides-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| **Subelement F: Installation, Maintenance & Repair** | `content/element-8/subelement-f/_index.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 44: Equipment Faults-1 | `content/element-8/kt-44-equipment-faults-1.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 45: Equipment Faults-2 | `content/element-8/kt-45-equipment-faults-2.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 46: Equipment Faults-3 | `content/element-8/kt-46-equipment-faults-3.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 47: Equipment Faults-4 | `content/element-8/kt-47-equipment-faults-4.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 48: Maintenance | `content/element-8/kt-48-maintenance.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 49: Installation | `content/element-8/kt-49-installation.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
| KT 50: Safety | `content/element-8/kt-50-safety.md` | `fact-checked` | [x] | [x] | [ ] | [ ] |
