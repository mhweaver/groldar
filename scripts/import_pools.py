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
        "source_label": "2009 FCC Commercial Element 1 Question Pool (approved 25 June 2009)",
        "pool_date": "2009-06-25",
    },
    3: {
        "title": "General Radiotelephone Operator License (GROL)",
        "source_url": "https://www.fcc.gov/sites/default/files/Element%203_0.pdf",
        "source_label": "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009)",
        "pool_date": "2009-06-25",
    },
    8: {
        "title": "Ship Radar Endorsement",
        "source_url": "https://www.fcc.gov/sites/default/files/Element%208%20Question%20Pool%20updated%2003062024.pdf",
        "source_label": "2009 FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)",
        "pool_date": "2024-03-06",
    },
}

# Windows Symbol font Private Use Area (PUA) mappings found in FCC PDFs
PUA_MAP = str.maketrans(
    {
        "\uf070": "π",
        "\uf06d": "μ",
        "\uf0b0": "°",
        "\uf0b1": "±",
        "\uf057": "Ω",
        "\uf0d6": "√",
        "\uf0b4": "×",
        "\uf0b8": "÷",
        "\uf020": " ",
    }
)

SUBELEMENT_RE = re.compile(r"^Subelement\s+(?:[138]-?)?([A-Z])\s*[–—\-:]\s*(.+?)\s*$", re.IGNORECASE)
SUBELEMENT_TAIL_RE = re.compile(r"\s*[:–—\-]\s*\d+\s+Key\s+Topics.*$", re.IGNORECASE)
KEY_TOPIC_RE = re.compile(r"^Key\s+Topic\s+(\d+)\s*[–—\-:]\s*(.+?)\s*$", re.IGNORECASE)
# Allow missing hyphen only when first digit matches element (e.g. "13A3" -> "1-3A3")
QUESTION_RE = re.compile(r"^([138])-?(\d+[A-Z]\d+)\s+(.+)$")
CHOICE_PRIMARY_RE = re.compile(r"^\s*([A-D])[.,]\s+(.*)$")
CHOICE_FALLBACK_RE = re.compile(r"^\s{2,}([A-D])\s+(.*)$")
CHOICE_COL_SPLIT_RE = re.compile(r"\s{3,}(?=[C-D][.,]\s+)")
# Answer key pair: supports "1-3A3 D", "13B1: C", "1-10B6 A", "8-24C1: B", "3-14B1: B)"
ANSWER_PAIR_RE = re.compile(r"(?:^|\s)(?:([138])-)?(\d+[A-Z]\d+)\s*:?\s+([A-D])\)?(?=\s|$)")
FIGURE_RE = re.compile(r"\b(Fig(?:ure)?\.?\s*\d+[A-Z]\d+)\b", re.IGNORECASE)
CFR_RE = re.compile(r"(47\s+CFR\s+§?\s*\d+\.\d+(?:\([a-z0-9]+\))*)", re.IGNORECASE)
PAGE_NOISE_RE = re.compile(
    r"^(?:\[?END\s+OF\s+PROPOSED\b.*|Page\s*\d+(?:\s+of\s+\d+)?|\d{4}\s+FCC\s+Commercial\s+Element\s+\d+.*|FCC\s+Commercial\s+Element\s+\d+.*)\s*$",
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


def _normalize_qid(el_prefix: str | None, rest: str, element: int) -> str | None:
    if el_prefix is not None:
        if int(el_prefix) != element:
            return None
        qid = f"{el_prefix}-{rest}"
    else:
        qid = f"{element}-{rest}"
    if not re.match(r"^[138]-\d+[A-Z]\d+$", qid):
        return None
    return qid


def _split_and_store_choices(raw_after_letter: str, first_letter: str, choices: dict[str, str]) -> str:
    """Store a choice and any side-by-side second column (e.g., C./D.) on the same line."""
    segments = CHOICE_COL_SPLIT_RE.split(raw_after_letter)
    choices[first_letter] = segments[0].strip()
    last_letter = first_letter
    for seg in segments[1:]:
        m2 = re.match(r"^([C-D])[.,]\s+(.*)$", seg.strip())
        if m2:
            letter2 = m2.group(1)
            choices[letter2] = m2.group(2).strip()
            last_letter = letter2
        else:
            choices[last_letter] += " " + seg.strip()
    return last_letter


def _is_next_expected_letter(letter: str, choices: dict[str, str]) -> bool:
    if letter in choices:
        return False
    order = ("A", "B", "C", "D")
    idx = order.index(letter)
    return idx == 0 or order[idx - 1] in choices


def _resolve_figure_image(element: int, figure_label: str | None, assets_dir: Path | None) -> str | None:
    if not figure_label:
        return None
    m = re.search(r"(\d+[A-Z]\d+)", figure_label, re.IGNORECASE)
    if not m:
        return None
    code = m.group(1).lower()
    if assets_dir is not None:
        fig_dir = assets_dir / "figures" / f"element{element}"
        for ext in ("png", "jpg", "jpeg", "svg"):
            candidate = fig_dir / f"fig-{code}.{ext}"
            if candidate.is_file():
                return f"figures/element{element}/{candidate.name}"
    return f"figures/element{element}/fig-{code}.png"


def parse_pool_text(
    raw_text: str,
    element: int,
    source_label: str,
    assets_dir: Path | None = None,
) -> dict[str, Any]:
    """Parse FCC Commercial Operator Question Pool text into canonical JSON dict."""
    text = raw_text.translate(PUA_MAP).replace("\r\n", "\n").replace("\r", "\n").replace("\f", "\n")
    lines = text.split("\n")

    # Pass 1: collect Answer Key mappings strictly from Answer Key blocks.
    answer_key: dict[str, str] = {}
    in_ak_scan = False
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        if re.match(r"^Answer\s+Key\s*:?", line, re.IGNORECASE):
            in_ak_scan = True
            ak_body = re.sub(r"^Answer\s+Key\s*:?\s*", "", line, flags=re.IGNORECASE)
            for el_p, rest, ans in ANSWER_PAIR_RE.findall(ak_body):
                qid = _normalize_qid(el_p or None, rest, element)
                if qid:
                    answer_key[qid] = ans
            continue
        if in_ak_scan:
            if PAGE_NOISE_RE.match(line):
                in_ak_scan = False
                continue
            if SUBELEMENT_RE.match(line) or KEY_TOPIC_RE.match(line):
                in_ak_scan = False
                continue
            matches = ANSWER_PAIR_RE.findall(line)
            leftover = ANSWER_PAIR_RE.sub("", line).strip(" ,;|.)")
            if matches and leftover == "":
                for el_p, rest, ans in matches:
                    qid = _normalize_qid(el_p or None, rest, element)
                    if qid:
                        answer_key[qid] = ans
            else:
                in_ak_scan = False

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
        current_q["figure_image"] = _resolve_figure_image(element, current_q["figure"], assets_dir)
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

        if in_answer_key:
            leftover = ANSWER_PAIR_RE.sub("", line).strip(" ,;|.")
            if leftover == "":
                continue
            # Exit answer key mode if a header or question resumes
            if not (SUBELEMENT_RE.match(line) or KEY_TOPIC_RE.match(line) or QUESTION_RE.match(line)):
                continue

        sub_m = SUBELEMENT_RE.match(line)
        if sub_m:
            flush_current()
            in_answer_key = False
            current_sub = sub_m.group(1).upper()
            raw_sub_title = _clean_ws(sub_m.group(2))
            current_sub_title = _clean_ws(SUBELEMENT_TAIL_RE.sub("", raw_sub_title))
            continue

        kt_m = KEY_TOPIC_RE.match(line)
        if kt_m:
            flush_current()
            in_answer_key = False
            current_kt = int(kt_m.group(1))
            current_kt_title = _clean_ws(kt_m.group(2))
            continue

        q_m = QUESTION_RE.match(line)
        if q_m and not (ANSWER_PAIR_RE.fullmatch(line)):
            el_digit, rest, stem_start = q_m.group(1), q_m.group(2), q_m.group(3)
            # Only accept missing hyphen when the leading digit matches this element
            if int(el_digit) == element and ("-" in line[: len(el_digit) + 1] or re.match(r"^\d+[A-Z]\d+$", rest)):
                qid = f"{el_digit}-{rest}"
                q_el, q_kt, q_sub, _ = _parse_id_parts(qid)
                flush_current()
                in_answer_key = False
                current_q = {
                    "id": qid,
                    "element": q_el,
                    "subelement": q_sub,
                    "subelement_title": current_sub_title if q_sub == current_sub else "",
                    "key_topic": q_kt,
                    "key_topic_title": current_kt_title if q_kt == current_kt else "",
                    "question": stem_start,
                    "choices": {},
                    "answer": answer_key.get(qid, ""),
                    "cfr_citation": None,
                    "figure": None,
                    "figure_image": None,
                }
                current_choice = None
                continue

        if current_q is None:
            continue

        c_m = CHOICE_PRIMARY_RE.match(raw_line)
        if c_m and _is_next_expected_letter(c_m.group(1), current_q["choices"]):
            current_choice = _split_and_store_choices(c_m.group(2), c_m.group(1), current_q["choices"])
            continue

        c_fb = CHOICE_FALLBACK_RE.match(raw_line)
        if c_fb and _is_next_expected_letter(c_fb.group(1), current_q["choices"]):
            current_choice = _split_and_store_choices(c_fb.group(2), c_fb.group(1), current_q["choices"])
            continue

        if current_choice:
            # Handle wrapped two-column choices rare case? Most wrapped choices are single-column.
            current_q["choices"][current_choice] += " " + line
        else:
            current_q["question"] += " " + line

    flush_current()

    # Backfill subelement/key_topic titles if any question appeared before a header change
    sub_titles: dict[str, str] = {}
    kt_titles: dict[int, str] = {}
    for q in questions_by_id.values():
        if q["subelement_title"]:
            sub_titles[q["subelement"]] = q["subelement_title"]
        if q["key_topic_title"]:
            kt_titles[q["key_topic"]] = q["key_topic_title"]
    for q in questions_by_id.values():
        if not q["subelement_title"]:
            q["subelement_title"] = sub_titles.get(q["subelement"], "")
        if not q["key_topic_title"]:
            q["key_topic_title"] = kt_titles.get(q["key_topic"], "")

    # Attach answers and validate
    questions = sorted(
        questions_by_id.values(),
        key=lambda q: (
            _parse_id_parts(q["id"])[1],
            _parse_id_parts(q["id"])[2],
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
            f"{', '.join(missing_choices[:15])}"
        )
    if missing_answers:
        raise ValueError(
            f"Element {element}: missing official answer key for {len(missing_answers)} questions: "
            f"{', '.join(missing_answers[:15])}"
        )

    meta = ELEMENT_META[element]
    return {
        "element": element,
        "title": meta["title"],
        "source": source_label or meta["source_label"],
        "source_url": meta["source_url"],
        "pool_date": meta["pool_date"],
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
    sample_e3 = """
FCC Commercial Element 3 Question Pool (approved 25 June 2009)
Subelement B – Principles: 8 Key Topics, 8 Exam Questions
Key Topic 10: Ohm’s Law-2

3-10B1 What is the peak-to-peak RF voltage on the 50 ohm output of a 100 watt transmitter?
   A. 70 volts.                               C. 140 volts.
   B. 100 volts.                              D. 200 volts.

3-10B2 Which formula uses \uf070?
   A. XL = 2\uf070 f L
   B. I = E / R
   C. P = I * E
   D, None of the above.

Answer Key:     10B1: C       3-10B2: A

2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009)         Page104
"""
    p3 = parse_pool_text(sample_e3, element=3, source_label="self-test E3")
    assert len(p3["questions"]) == 2
    q1, q2 = p3["questions"]
    assert q1["id"] == "3-10B1" and q1["answer"] == "C"
    assert q1["subelement_title"] == "Principles"
    assert q1["choices"] == {
        "A": "70 volts.",
        "B": "100 volts.",
        "C": "140 volts.",
        "D": "200 volts.",
    }
    assert q2["id"] == "3-10B2" and q2["answer"] == "A"
    assert "π" in q2["question"] and "π" in q2["choices"]["A"]
    assert q2["choices"]["D"] == "None of the above."

    sample_e1 = """
Subelement A – Basic Radio Law
Key Topic 3: Watchkeeping

13A3 What channel must all compulsory, non-GMDSS vessels monitor at all times in the open sea?
   A. Channel 8.
   B. Channel 70.
   C. Channel 6.
   D No other channel than 16.

Answer Key:     1-3A3 D

[END OF PROPOSED 2009 FCC COMMERCIAL ELEMENT 1 QUESTION POOL]
"""
    p1 = parse_pool_text(sample_e1, element=1, source_label="self-test E1")
    assert len(p1["questions"]) == 1
    assert p1["questions"][0]["id"] == "1-3A3"
    assert p1["questions"][0]["answer"] == "D"
    assert p1["questions"][0]["choices"]["D"] == "No other channel than 16."

    sample_e8 = """
Subelement A – RADAR Principles
Key Topic 10: Circuits

8-10A3 In the circuit shown in Fig. 8A6, which of the following is true?
   A. Option A.
   B. Option B.
   C. Option C.
   D. Option D.

Answer Key: 8-10A3: B
"""
    p8 = parse_pool_text(sample_e8, element=8, source_label="self-test E8", assets_dir=Path("assets"))
    assert len(p8["questions"]) == 1
    assert p8["questions"][0]["figure"] == "Fig. 8A6"
    assert p8["questions"][0]["figure_image"] == "figures/element8/fig-8a6.jpg"
    assert _resolve_figure_image(3, "Figure 3B1", None) == "figures/element3/fig-3b1.png"
    assert _resolve_figure_image(3, None, Path("assets")) is None

    print("import_pools.py self-test PASSED (2-col choices, PUA symbols, missing hyphen/colon/prefix, comma & no-punct choices, figure_image).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Import official FCC question pools into canonical JSON.")
    parser.add_argument("--input-dir", type=Path, default=Path("sources/pools"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/pools"))
    parser.add_argument("--assets-dir", type=Path, default=Path("assets"))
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
        data = parse_pool_text(
            raw_text,
            element=el,
            source_label=ELEMENT_META[el]["source_label"],
            assets_dir=args.assets_dir,
        )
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
