#!/usr/bin/env python3
"""Import official FCC Commercial Radio Operator Question Pools into canonical JSON.

Supports official PDF files (via poppler `pdftotext`, with optional `pypdf` fallback)
and plain-text exports placed under `sources/pools/`:
  - sources/pools/element1.pdf (or .txt)
  - sources/pools/element3.pdf (or .txt)
  - sources/pools/element8.pdf (or .txt)

Usage:
  python3 scripts/import_pools.py
  python3 scripts/import_pools.py --element 3 --input-dir sources/pools --output-dir data/pools
  python3 scripts/import_pools.py --self-test
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ELEMENT_META: dict[int, dict[str, str]] = {
    1: {
        "title": "Basic Radio Law and Operating Practice (MROP)",
        "source_url": "https://www.fcc.gov/sites/default/files/Element%201_0.pdf",
    },
    3: {
        "title": "General Radiotelephone Operator License (GROL)",
        "source_url": "https://www.fcc.gov/wireless/bureau-divisions/mobility-division/commercial-radio-operator-license-program/examinations",
    },
    8: {
        "title": "Ship Radar Endorsement",
        "source_url": "https://www.fcc.gov/sites/default/files/Element%208%20Question%20Pool%20updated%2003062024.pdf",
    },
}

SUBELEMENT_RE = re.compile(r"^Subelement\s+([A-Z])\s*[–—\-:]\s*(.+?)\s*$", re.IGNORECASE)
KEY_TOPIC_RE = re.compile(r"^Key\s+Topic\s+(\d+)\s*[–—\-:]\s*(.+?)\s*$", re.IGNORECASE)
QUESTION_RE = re.compile(r"^([138]-\d+[A-Z]\d+)\s+(.+)$")
CHOICE_RE = re.compile(r"^([A-D])\.\s+(.*)$")
ANSWER_PAIR_RE = re.compile(r"\b([138]-\d+[A-Z]\d+)\s*:\s*([A-D])\b")
FIGURE_RE = re.compile(r"\b(Fig(?:ure)?\.?\s*\d+[A-Z]\d+)\b", re.IGNORECASE)
CFR_RE = re.compile(r"(47\s+CFR\s+§?\s*\d+\.\d+(?:\([a-z0-9]+\))*)", re.IGNORECASE)
PAGE_NOISE_RE = re.compile(
    r"^(?:Page\s+\d+(?:\s+of\s+\d+)?|\d{4}\s+FCC\s+Commercial\s+Element\s+\d+.*|FCC\s+Commercial\s+Element\s+\d+.*|Answer\s+Key:?)\s*$",
    re.IGNORECASE,
)


def extract_text_from_file(path: Path) -> str:
    """Extract UTF-8 text from a .pdf or .txt pool file."""
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="replace")
    if suffix != ".pdf":
        raise ValueError(f"Unsupported pool file extension: {path.name}")

    pdftotext = shutil.which("pdftotext")
    if pdftotext:
        result = subprocess.run(
            [pdftotext, "-layout", str(path), "-"],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        return result.stdout

    try:
        import pypdf  # type: ignore[import-not-found]
    except ImportError as exc:
        raise RuntimeError(
            "PDF extraction requires `pdftotext` (poppler-utils) or the optional `pypdf` package."
        ) from exc

    reader = pypdf.PdfReader(str(path))
    return "\n\f\n".join(page.extract_text() or "" for page in reader.pages)


def _clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _parse_id_parts(qid: str) -> tuple[int, int, str, int]:
    m = re.match(r"^([138])-(\d+)([A-Z])(\d+)$", qid)
    if not m:
        raise ValueError(f"Invalid FCC question ID: {qid}")
    return int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))


def parse_pool_text(raw_text: str, element: int, source_label: str) -> dict[str, Any]:
    """Parse FCC Commercial Operator Question Pool text into canonical JSON dict."""
    text = raw_text.replace("\r\n", "\n").replace("\r", "\n").replace("\f", "\n")
    lines = text.split("\n")

    # Pass 1: collect all answer key mappings anywhere in the document.
    answer_key: dict[str, str] = {}
    for line in lines:
        for qid, letter in ANSWER_PAIR_RE.findall(line):
            answer_key[qid] = letter

    # Pass 2: parse Subelement / Key Topic headers, question stems, and choices A-D.
    current_sub = "A"
    current_sub_title = ""
    current_kt = 1
    current_kt_title = ""

    questions_by_id: dict[str, dict[str, Any]] = {}
    current_q: dict[str, Any] | None = None
    current_choice: str | None = None
    in_answer_key = False

    def flush_current() -> None:
        nonlocal current_q, current_choice
        if not current_q:
            return
        current_q["question"] = _clean_ws(current_q["question"])
        for letter in ("A", "B", "C", "D"):
            if letter in current_q["choices"]:
                current_q["choices"][letter] = _clean_ws(current_q["choices"][letter])
        fig_match = FIGURE_RE.search(current_q["question"])
        if fig_match and not current_q["figure"]:
            current_q["figure"] = fig_match.group(1).replace("  ", " ")
        cfr_match = CFR_RE.search(current_q["question"])
        if cfr_match and not current_q["cfr_citation"]:
            current_q["cfr_citation"] = _clean_ws(cfr_match.group(1))
        questions_by_id[current_q["id"]] = current_q
        current_q = None
        current_choice = None

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue

        if re.match(r"^Answer\s+Key\s*:?", line, re.IGNORECASE):
            flush_current()
            in_answer_key = True
            continue

        if PAGE_NOISE_RE.match(line):
            continue

        # Answer-key lines only contain ID: Letter pairs
        stripped_pairs = ANSWER_PAIR_RE.sub("", line).strip(" ,;|.")
        if in_answer_key and stripped_pairs == "":
            continue

        sub_m = SUBELEMENT_RE.match(line)
        if sub_m:
            flush_current()
            in_answer_key = False
            current_sub = sub_m.group(1).upper()
            current_sub_title = _clean_ws(sub_m.group(2))
            continue

        kt_m = KEY_TOPIC_RE.match(line)
        if kt_m:
            flush_current()
            in_answer_key = False
            current_kt = int(kt_m.group(1))
            current_kt_title = _clean_ws(kt_m.group(2))
            continue

        q_m = QUESTION_RE.match(line)
        if q_m and not ANSWER_PAIR_RE.fullmatch(line):
            qid = q_m.group(1)
            q_el, q_kt, q_sub, _ = _parse_id_parts(qid)
            if q_el != element:
                continue
            flush_current()
            in_answer_key = False
            current_q = {
                "id": qid,
                "element": q_el,
                "subelement": q_sub,
                "subelement_title": current_sub_title if q_sub == current_sub else "",
                "key_topic": q_kt,
                "key_topic_title": current_kt_title if q_kt == current_kt else "",
                "question": q_m.group(2),
                "choices": {},
                "answer": answer_key.get(qid, ""),
                "cfr_citation": None,
                "figure": None,
            }
            current_choice = None
            continue

        if in_answer_key:
            # Skip leftover answer-key tokens until a new header/question starts
            if stripped_pairs == "":
                continue
            # If non-answer prose resumes after page footer, exit answer-key mode only on header/question above
            continue

        if current_q is None:
            continue

        c_m = CHOICE_RE.match(line)
        if c_m:
            letter = c_m.group(1)
            current_q["choices"][letter] = c_m.group(2)
            current_choice = letter
            continue

        if current_choice:
            current_q["choices"][current_choice] += " " + line
        else:
            current_q["question"] += " " + line

    flush_current()

    # Attach answers and validate
    questions = sorted(
        questions_by_id.values(),
        key=lambda q: (
            _parse_id_parts(q["id"])[2],
            _parse_id_parts(q["id"])[1],
            _parse_id_parts(q["id"])[3],
        ),
    )
    missing_answers: list[str] = []
    missing_choices: list[str] = []
    for q in questions:
        if not q["answer"]:
            q["answer"] = answer_key.get(q["id"], "")
        if q["answer"] not in {"A", "B", "C", "D"}:
            missing_answers.append(q["id"])
        if any(k not in q["choices"] or not q["choices"][k] for k in ("A", "B", "C", "D")):
            missing_choices.append(q["id"])

    if missing_choices:
        raise ValueError(
            f"Element {element}: incomplete A-D choices for {len(missing_choices)} questions: "
            f"{', '.join(missing_choices[:10])}"
        )
    if missing_answers:
        raise ValueError(
            f"Element {element}: missing official answer key for {len(missing_answers)} questions: "
            f"{', '.join(missing_answers[:10])}"
        )

    meta = ELEMENT_META[element]
    return {
        "element": element,
        "title": meta["title"],
        "source": source_label,
        "source_url": meta["source_url"],
        "pool_date": "",
        "is_sample_fixture": False,
        "questions": questions,
    }


def _find_pool_file(input_dir: Path, element: int) -> Path | None:
    patterns = [
        f"element{element}.pdf",
        f"element-{element}.pdf",
        f"element_{element}.pdf",
        f"Element {element}*.pdf",
        f"element{element}.txt",
        f"element-{element}.txt",
        f"element_{element}.txt",
        f"Element {element}*.txt",
    ]
    for pattern in patterns:
        matches = sorted(input_dir.glob(pattern))
        if matches:
            return matches[0]
    return None


def run_self_test() -> int:
    sample = """
2009 FCC Commercial Element 8 Question Pool (approved 25 June 2009)
Subelement A – RADAR Principles & Circuits
Key Topic 9 – Circuits-1
8-9A1 Blocking oscillators operate on the formula of:
A. T = R x C.
B. I = E/R.
C. By using the receiver's AGC.
D. None of the above are correct.

8-9A2 The block diagram of a typical RADAR system microprocessor is shown in Fig. 8A2.
Choose the most correct statement regarding this system.
A. The ALU is used for address decoding.
B. The Memory and I/O communicate with peripherals.
C. The control unit executes arithmetic manipulations.
D. The internal bus is used simultaneously by all units.

Answer Key:
8-9A1: A   8-9A2: B
"""
    parsed = parse_pool_text(sample, element=8, source_label="self-test fixture")
    assert parsed["element"] == 8
    assert parsed["is_sample_fixture"] is False
    assert len(parsed["questions"]) == 2
    q1, q2 = parsed["questions"]
    assert q1["id"] == "8-9A1" and q1["answer"] == "A"
    assert q1["subelement"] == "A" and q1["key_topic"] == 9
    assert q1["key_topic_title"] == "Circuits-1"
    assert q2["id"] == "8-9A2" and q2["answer"] == "B"
    assert q2["figure"] == "Fig. 8A2"
    assert q2["choices"]["B"] == "The Memory and I/O communicate with peripherals."
    print("import_pools.py self-test PASSED (2/2 sample questions parsed and validated).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Import official FCC question pools into canonical JSON.")
    parser.add_argument("--input-dir", type=Path, default=Path("sources/pools"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/pools"))
    parser.add_argument("--element", type=int, choices=[1, 3, 8], help="Import only one element")
    parser.add_argument("--self-test", action="store_true", help="Run built-in parser self-test")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    elements = [args.element] if args.element else [1, 3, 8]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    imported = 0

    for el in elements:
        pool_file = _find_pool_file(args.input_dir, el)
        if pool_file is None:
            print(f"[SKIP] Element {el}: no file found in {args.input_dir}/ (expected element{el}.pdf or .txt)")
            continue
        raw_text = extract_text_from_file(pool_file)
        data = parse_pool_text(raw_text, element=el, source_label=pool_file.name)
        out_path = args.output_dir / f"element{el}.json"
        out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[OK] Element {el}: wrote {len(data['questions'])} questions -> {out_path}")
        imported += 1

    if imported == 0:
        print(
            f"No official pool files found in {args.input_dir}/.\n"
            "Drop element1.pdf, element3.pdf, and element8.pdf into sources/pools/ and re-run.\n"
            "See sources/MANIFEST.md for authoritative FCC download URLs.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
