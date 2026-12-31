# Public-Domain Reference Sources Manifest

Everything under `sources/` **except this file** is gitignored so large PDFs, XML snapshots, and local SQLite search indexes stay out of the Git repository.

Only **U.S. government public-domain sources** may be stored here, indexed in `scripts/rag/`, quoted verbatim, or used to ground GROLDAR study guide chapters. Do **not** place copyrighted third-party study guides, commercial exam prep books, or proprietary mnemonics in `sources/`.

---

## Directory Layout (Local Only, Gitignored)

```text
sources/
├── MANIFEST.md          # Tracked in git
├── pools/               # Official FCC question pool PDFs or text exports
│   ├── element1.pdf
│   ├── element3.pdf
│   └── element8.pdf
├── ecfr/                # eCFR Title 47 XML files (downloaded via rag.py fetch-ecfr)
│   ├── title47-part13.xml
│   ├── title47-part80.xml
│   └── title47-part87.xml
├── neets/               # U.S. Navy NEETS PDF modules (NAVEDTRA 14173–14196)
├── navcen/              # USCG NAVCEN GMDSS PDFs / HTML / text docs
└── index.db             # Local SQLite FTS5 BM25 index (generated)
```

---

## 1. Official FCC Commercial Radio Operator Question Pools

- **Index page:** https://www.fcc.gov/wireless/bureau-divisions/mobility-division/commercial-radio-operator-license-program/examinations
- **Element 1 (MROP) PDF:** https://www.fcc.gov/sites/default/files/Element%201_0.pdf
- **Element 3 (GROL) PDF:** Linked from the FCC Examinations page above under *Question Pools and Study Guides → Element 3*
- **Element 8 (Ship Radar Endorsement) PDF:** https://www.fcc.gov/sites/default/files/Element%208%20Question%20Pool%20updated%2003062024.pdf

> **Note:** Some automated clients receive an HTTP 403 challenge from `fcc.gov`. Download the PDFs in your browser, place them in `sources/pools/` as `element1.pdf`, `element3.pdf`, and `element8.pdf`, then run:
>
> ```bash
> python3 scripts/import_pools.py
> ```

---

## 2. eCFR Title 47 (Telecommunications)

- **Part 13 — Commercial Radio Operators:** https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-13
- **Part 80 — Stations in the Maritime Services:** https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-80
- **Part 87 — Aviation Services:** https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-87
- **eCFR Versioner XML API:** `https://www.ecfr.gov/api/versioner/v1/full/{YYYY-MM-DD}/title-47.xml?part={13|80|87}`

Download directly via the CLI:

```bash
python3 scripts/rag/rag.py fetch-ecfr --parts 13 80 87
```

---

## 3. U.S. Navy NEETS Modules (NAVEDTRA 14173–14196)

Public-domain U.S. Navy Electricity and Electronics Training Series (NEETS), mirrored widely by government/technical archives (e.g., EverySpec NAVEDTRA index: https://everyspec.com/USN/NAVEDTRA/). Key modules for Elements 3 & 8:

| NAVEDTRA | Module | Title | Primary Exam Relevance |
| --- | --- | --- | --- |
| 14173 | Module 1 | Matter, Energy, and Direct Current | Element 3 (DC, magnetism, Ohm's law) |
| 14174 | Module 2 | Alternating Current and Transformers | Element 3 (AC, reactance, inductance, capacitance) |
| 14175 | Module 3 | Circuit Protection, Control, and Measurement | Element 3 (meters, fuses, relays) |
| 14178 | Module 6 | Electronic Emission, Tubes, and Power Supplies | Element 3 & 8 (vacuum tubes, CRT, magnetron basics) |
| 14179 | Module 7 | Solid-State Devices and Power Supplies | Element 3 (diodes, BJTs, FETs, rectifiers) |
| 14180 | Module 8 | Amplifiers | Element 3 (amplifier classes, coupling, feedback) |
| 14181 | Module 9 | Wave Generation and Wave Shaping | Element 3 & 8 (oscillators, pulse/radar circuits) |
| 14182 | Module 10 | Wave Propagation, Transmission Lines, and Antennas | Element 3 & 8 (RF propagation, coax, waveguides) |
| 14183 | Module 11 | Microwave Principles | Element 8 (waveguides, klystrons, magnetrons) |
| 14184 | Module 12 | Modulation Principles | Element 3 (AM, FM, SSB, PM) |
| 14185 | Module 13 | Number Systems and Logic Circuits | Element 3 & 8 (digital fundamentals) |
| 14190 | Module 18 | Radar Principles | Element 8 (ship radar theory & servicing) |
| 14191 | Module 19 | The Technician's Handbook | Quick tables & reference formulas |
| 14192 | Module 20 | Master Glossary | Standardized terminology |

Drop downloaded PDFs into `sources/neets/` (e.g., `NAVEDTRA_14173_Mod01.pdf`, `NAVEDTRA_14190_Mod18.pdf`).

---

## 4. USCG NAVCEN GMDSS & Maritime Radio Documentation

- **GMDSS Overview:** https://navcen.uscg.gov/global-maritime-distress-and-safety-system
- **GMDSS Sea Areas & SAR Areas:** https://navcen.uscg.gov/gmdss-areas-and-search-and-rescue
- **GMDSS Compliance Requirements:** https://navcen.uscg.gov/gmdss-compliance-requirements
- **GMDSS FAQs:** https://navcen.uscg.gov/gmdss-frequently-asked-questions
- **GMDSS Information Bulletins:** https://navcen.uscg.gov/gmdss-information-bulletins

Save exported PDFs, HTML, or Markdown notes into `sources/navcen/`.

---

## Indexing & Querying

```bash
# 1. Fetch Title 47 Parts 13, 80, and 87 from eCFR
python3 scripts/rag/rag.py fetch-ecfr --parts 13 80 87

# 2. Build or rebuild the zero-cost local SQLite FTS5 index
python3 scripts/rag/rag.py index

# 3. Query with file/page/section citations
python3 scripts/rag/rag.py query "permeability reluctance magnetic flux" --top-k 5
python3 scripts/rag/rag.py query "distress urgency safety priority" --source-type ecfr --top-k 5

# 4. Inspect index stats
python3 scripts/rag/rag.py stats
```

### Optional Gemini API File Search Backend

By default `rag.py` runs completely offline with SQLite FTS5 + BM25. To experiment with a Gemini API File Search store later, set `GEMINI_API_KEY` (and `GEMINI_RAG_STORE`) and pass `--backend gemini`.
