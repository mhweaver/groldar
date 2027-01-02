#!/usr/bin/env python3
"""Track and audit editorial consistency, tone, structure, and relref links in GROLDAR.

Modes:
  python3 scripts/check_consistency.py --next [--limit N]
      Show the next N unchecked batches from CONSISTENCY_PROGRESS.md.

  python3 scripts/check_consistency.py --audit [path ...] [--strict]
      Validate relref links (hard error on broken/non-root-relative links or raw
      internal Markdown links) and report style diagnostics (excl, body_hr,
      overview_h2, pitfalls_h2, heading_qid, choice_letter, relref_count).
      Pass --strict to exit non-zero on any style flag.

  python3 scripts/check_consistency.py --summary
      Print batch completion count and aggregate style metrics across scopes.

Uses Python 3.12 stdlib only.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACKER_PATH = REPO_ROOT / "CONSISTENCY_PROGRESS.md"
CONTENT_DIR = REPO_ROOT / "content"

BATCH_HEADER_RE = re.compile(r"^### \[(?P<done>[ xX])\] (?P<id>[A-Z0-9-]+): (?P<title>.+)$")
BATCH_FILE_RE = re.compile(r"^- `(?P<path>content/[^`]+\.md)`\s*$")

RELREF_RE = re.compile(r'\{\{<\s*relref\s+"([^"]+)"\s*>\}\}')
RAW_MD_LINK_RE = re.compile(r"\]\(([^)\s]+)")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
SHORTCODE_RE = re.compile(r"\{\{<.*?>\}\}", re.DOTALL)
URL_RE = re.compile(r"https?://\S+")
IMG_MD_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)
QID_RE = re.compile(r"\b[138]-\d+[A-Q]\d+\b")
BODY_HR_RE = re.compile(r"^---\s*$", re.MULTILINE)
OVERVIEW_H2_RE = re.compile(r"^##\s+Overview\b", re.MULTILINE | re.IGNORECASE)
PITFALLS_H2_RE = re.compile(r"^##\s+Common Exam Pitfalls\b", re.MULTILINE | re.IGNORECASE)
CHOICE_LETTER_RE = re.compile(
    r"\b(?:(?:pick|choose|select|read)\s+(?:choice|option|answer)\s+[A-D]|"
    r"choice\s+[A-D]\b|"
    r"distractor\s+[A-D]\b)",
    re.IGNORECASE,
)
SUMMARY_ASCII_MATH_RE = re.compile(r"[A-Za-z]_[A-Za-z0-9]")
SVG_TEXT_RE = re.compile(r"<text[^>]*>(.*?)</text>", re.DOTALL)
SVG_EXAM_META_RE = re.compile(
    r"\b(exam key|exam tip|exam trap|memorize|choice [A-D]|distractor|pool key|answer key|wrong answer|correct answer)\b",
    re.IGNORECASE,
)


@dataclass
class Batch:
    batch_id: str
    title: str
    done: bool
    files: list[str]


@dataclass
class FileAudit:
    rel_path: str
    errors: list[str]
    excl: int = 0
    body_hr: int = 0
    overview_h2: int = 0
    pitfalls_h2: int = 0
    heading_qid: int = 0
    choice_letter: int = 0
    summary_math: int = 0
    relref_count: int = 0

    @property
    def style_flags(self) -> list[str]:
        flags: list[str] = []
        if self.excl > 1:
            flags.append(f"excl={self.excl}")
        if self.body_hr > 0:
            flags.append(f"body_hr={self.body_hr}")
        if self.overview_h2 > 0:
            flags.append(f"overview_h2={self.overview_h2}")
        if self.pitfalls_h2 > 0:
            flags.append(f"pitfalls_h2={self.pitfalls_h2}")
        if self.heading_qid > 0:
            flags.append(f"heading_qid={self.heading_qid}")
        if self.choice_letter > 0:
            flags.append(f"choice_letter={self.choice_letter}")
        if self.summary_math > 0:
            flags.append(f"summary_math={self.summary_math}")
        return flags


def split_frontmatter_and_body(text: str) -> tuple[str, str]:
    """Return (yaml_frontmatter, markdown_body) split on frontmatter delimiters."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---\n", 4)
    if end == -1:
        if text.endswith("\n---"):
            return text[4:-4], ""
        return "", text
    return text[4:end], text[end + 5 :]


def split_frontmatter(text: str) -> str:
    """Return Markdown body after YAML frontmatter delimiters."""
    return split_frontmatter_and_body(text)[1]


def parse_batches(tracker_path: Path) -> list[Batch]:
    if not tracker_path.is_file():
        raise FileNotFoundError(f"Missing tracker file: {tracker_path}")
    batches: list[Batch] = []
    current: Batch | None = None
    for raw_line in tracker_path.read_text(encoding="utf-8").splitlines():
        m = BATCH_HEADER_RE.match(raw_line.strip())
        if m:
            current = Batch(
                batch_id=m.group("id"),
                title=m.group("title").strip(),
                done=m.group("done").lower() == "x",
                files=[],
            )
            batches.append(current)
            continue
        if current is not None:
            fm = BATCH_FILE_RE.match(raw_line.strip())
            if fm:
                current.files.append(fm.group("path"))
            elif raw_line.startswith("## ") or raw_line.startswith("### "):
                current = None
    return batches


def count_prose_exclamations(body: str) -> int:
    """Count editorial exclamation marks, skipping comments, shortcodes, URLs, images, and math factorials/spacing."""
    cleaned = HTML_COMMENT_RE.sub("", body)
    cleaned = SHORTCODE_RE.sub("", cleaned)
    cleaned = IMG_MD_RE.sub("", cleaned)
    cleaned = URL_RE.sub("", cleaned)
    # Remove fenced code blocks and inline code spans
    cleaned = re.sub(r"```.*?```", "", cleaned, flags=re.DOTALL)
    cleaned = re.sub(r"`[^`]*`", "", cleaned)
    # Remove LaTeX negative thin-space \! and factorials like n! or 5! inside $...$ / $$...$$
    def _strip_math_excl(m: re.Match[str]) -> str:
        s = m.group(0).replace(r"\!", "")
        return re.sub(r"(?<=[0-9a-zA-Z\)\}])!", "", s)

    cleaned = re.sub(r"\$\$[^$]*\$\$", _strip_math_excl, cleaned, flags=re.DOTALL)
    cleaned = re.sub(r"\$[^$\n]+\$", _strip_math_excl, cleaned)
    # Also remove logical !=
    cleaned = cleaned.replace("!=", "")
    return cleaned.count("!")


def audit_svgs(repo_root: Path) -> list[str]:
    """Audit SVG <text> nodes under assets/diagrams/ for exclamation marks and exam-meta wording."""
    diagrams_dir = repo_root / "assets" / "diagrams"
    if not diagrams_dir.is_dir():
        return []
    flags: list[str] = []
    for svg in sorted(diagrams_dir.rglob("*.svg")):
        raw = svg.read_text(encoding="utf-8")
        rel = svg.resolve().relative_to(repo_root.resolve()).as_posix()
        for tx in SVG_TEXT_RE.findall(raw):
            clean = re.sub(r"<[^>]+>", "", tx).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            if "!" in clean:
                flags.append(f"{rel}: svg_excl ({clean.strip()[:80]})")
            if SVG_EXAM_META_RE.search(clean):
                flags.append(f"{rel}: svg_exam_meta ({clean.strip()[:80]})")
    return flags


def audit_file(path: Path, repo_root: Path) -> FileAudit:
    rel = path.resolve().relative_to(repo_root.resolve()).as_posix()
    fm, body = split_frontmatter_and_body(path.read_text(encoding="utf-8"))
    content_dir = repo_root / "content"
    result = FileAudit(rel_path=rel, errors=[])

    # 1. Validate {{< relref "..." >}} links
    relrefs = RELREF_RE.findall(body)
    result.relref_count = len(relrefs)
    for target in relrefs:
        target_no_anchor = target.split("#", 1)[0]
        if not target_no_anchor.startswith("/"):
            result.errors.append(f'relref "{target}" must be root-relative (start with "/")')
            continue
        candidate = content_dir / target_no_anchor.lstrip("/")
        if not candidate.is_file():
            result.errors.append(f'relref "{target}" does not match a file under content/ ({candidate.relative_to(repo_root).as_posix()})')

    # 2. Catch raw internal Markdown links bypassing relref
    body_no_sc = HTML_COMMENT_RE.sub("", body)
    body_no_sc = IMG_MD_RE.sub("", body_no_sc)
    body_no_sc = SHORTCODE_RE.sub("SHORTCODE", body_no_sc)
    for href in RAW_MD_LINK_RE.findall(body_no_sc):
        if href == "SHORTCODE" or href.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if (
            href.startswith(("/element-", "/introduction", "../", "./"))
            or "kt-" in href
            or "subelement-" in href
            or href.endswith(".md")
        ):
            result.errors.append(f'raw internal link "({href})" should use {{{{< relref "/..." >}}}}')

    # 3. Style diagnostics
    body_no_comments = HTML_COMMENT_RE.sub("", body)
    result.excl = count_prose_exclamations(body)
    result.body_hr = len(BODY_HR_RE.findall(body_no_comments))
    result.overview_h2 = len(OVERVIEW_H2_RE.findall(body_no_comments))
    result.pitfalls_h2 = len(PITFALLS_H2_RE.findall(body_no_comments))
    result.heading_qid = sum(1 for _, heading_text in HEADING_RE.findall(body_no_comments) if QID_RE.search(heading_text))
    result.choice_letter = len(CHOICE_LETTER_RE.findall(body_no_comments))
    m_sum = re.search(r'^summary:\s*"(.*)"', fm, re.MULTILINE)
    if m_sum and SUMMARY_ASCII_MATH_RE.search(m_sum.group(1)):
        result.summary_math = 1
    return result


def scope_for_rel(rel_path: str) -> str:
    if rel_path.startswith("content/element-1/"):
        return "Element 1"
    if rel_path.startswith("content/element-3/"):
        return "Element 3"
    if rel_path.startswith("content/element-8/"):
        return "Element 8"
    return "Guide"


def cmd_next(args: argparse.Namespace) -> int:
    batches = parse_batches(args.tracker)
    done = sum(1 for b in batches if b.done)
    pending = [b for b in batches if not b.done]
    print(f"Consistency progress: {done}/{len(batches)} batches complete ({len(pending)} remaining)\n")
    if not pending:
        print("All batches are checked off!")
        return 0
    for b in pending[: args.limit]:
        print(f"### [ ] {b.batch_id}: {b.title} ({len(b.files)} pages)")
        for f in b.files:
            print(f"  - {f}")
        print()
    return 0


def cmd_audit(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    if args.paths:
        files: list[Path] = []
        for p_str in args.paths:
            p = Path(p_str)
            if not p.is_absolute():
                p = repo_root / p
            if not p.is_file():
                print(f"[ERROR] File not found: {p_str}", file=sys.stderr)
                return 1
            files.append(p)
    else:
        content_dir = repo_root / "content"
        files = sorted(p for p in content_dir.rglob("*.md") if p != content_dir / "_index.md")

    total_errors = 0
    flagged_files = 0
    total_relrefs = 0

    for path in files:
        res = audit_file(path, repo_root)
        total_relrefs += res.relref_count
        if res.errors:
            total_errors += len(res.errors)
            for err in res.errors:
                print(f"[ERROR] {res.rel_path}: {err}", file=sys.stderr)
        flags = res.style_flags
        if flags:
            flagged_files += 1
            print(f"[STYLE] {res.rel_path}: {', '.join(flags)} (relref={res.relref_count})")

    svg_flags: list[str] = []
    if not args.paths:
        svg_flags = audit_svgs(repo_root)
        for sf in svg_flags:
            print(f"[SVG] {sf}")

    print(
        f"\nAudited {len(files)} file(s): {total_errors} link error(s), "
        f"{flagged_files} file(s) with style flags, {len(svg_flags)} SVG flag(s), {total_relrefs} relref link(s)."
    )
    if total_errors > 0:
        return 1
    if args.strict and (flagged_files > 0 or svg_flags):
        return 1
    return 0


def cmd_summary(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    batches = parse_batches(args.tracker)
    done = sum(1 for b in batches if b.done)
    print(f"Batches complete: {done}/{len(batches)}")
    print()

    content_dir = repo_root / "content"
    files = sorted(p for p in content_dir.rglob("*.md") if p != content_dir / "_index.md")
    by_scope: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    total_errors = 0

    for path in files:
        res = audit_file(path, repo_root)
        scope = scope_for_rel(res.rel_path)
        s = by_scope[scope]
        s["pages"] += 1
        s["excl"] += res.excl
        s["excl_gt1"] += 1 if res.excl > 1 else 0
        s["body_hr"] += res.body_hr
        s["overview_h2"] += res.overview_h2
        s["pitfalls_h2"] += res.pitfalls_h2
        s["heading_qid"] += res.heading_qid
        s["choice_letter"] += res.choice_letter
        s["relref"] += res.relref_count
        s["errors"] += len(res.errors)
        total_errors += len(res.errors)

    hdr = f"{'Scope':<11} {'Pages':>5} {'Excl':>5} {'>1!':>4} {'HR':>4} {'OvH2':>5} {'PitH2':>5} {'HQID':>5} {'ChOpt':>5} {'RelRef':>6} {'Err':>4}"
    print(hdr)
    print("-" * len(hdr))
    totals: dict[str, int] = defaultdict(int)
    for scope in ("Guide", "Element 1", "Element 3", "Element 8"):
        s = by_scope[scope]
        for k, v in s.items():
            totals[k] += v
        print(
            f"{scope:<11} {s['pages']:>5} {s['excl']:>5} {s['excl_gt1']:>4} "
            f"{s['body_hr']:>4} {s['overview_h2']:>5} {s['pitfalls_h2']:>5} "
            f"{s['heading_qid']:>5} {s['choice_letter']:>5} {s['relref']:>6} {s['errors']:>4}"
        )
    print("-" * len(hdr))
    print(
        f"{'Total':<11} {totals['pages']:>5} {totals['excl']:>5} {totals['excl_gt1']:>4} "
        f"{totals['body_hr']:>4} {totals['overview_h2']:>5} {totals['pitfalls_h2']:>5} "
        f"{totals['heading_qid']:>5} {totals['choice_letter']:>5} {totals['relref']:>6} {totals['errors']:>4}"
    )
    return 1 if total_errors > 0 else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="GROLDAR editorial consistency tracker and linter.")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--tracker", type=Path, default=TRACKER_PATH)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--next", action="store_true", help="List the next unchecked batch(es)")
    group.add_argument("--audit", nargs="*", metavar="PATH", dest="paths", help="Audit specified files (or all content pages)")
    group.add_argument("--summary", action="store_true", help="Show batch progress and aggregate style metrics")
    parser.add_argument("--limit", type=int, default=6, help="Max pending batches to display for --next")
    parser.add_argument("--strict", action="store_true", help="With --audit, exit non-zero on style flags too")
    args = parser.parse_args()

    if args.next:
        return cmd_next(args)
    if args.summary:
        return cmd_summary(args)
    return cmd_audit(args)


if __name__ == "__main__":
    raise SystemExit(main())
