#!/usr/bin/env python3
"""Track and generate PROGRESS.md for GROLDAR's 5-stage editorial workflow.

Stages (strict order, stored in each page's YAML frontmatter `status:`):
  stub         -> Needs prose drafted
  draft        -> Drafted; needs AI fact-check
  fact-checked -> AI fact-checked; needs AI review
  ai-reviewed  -> AI reviewed; needs human review/approval
  approved     -> Human reviewed & approved (DRAFT indicator removed)

Usage:
  python3 scripts/progress.py                         # Print summary table
  python3 scripts/progress.py --write                 # Regenerate PROGRESS.md
  python3 scripts/progress.py --check                 # Fail if PROGRESS.md is stale
  python3 scripts/progress.py --element 1 --next      # Show next stub page(s) to draft
  python3 scripts/progress.py --stage fact-checked --next --limit 5
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from verify_coverage import VALID_STATUSES, parse_frontmatter  # noqa: E402

STAGE_RANK = {s: i for i, s in enumerate(VALID_STATUSES)}
PREV_STAGE = {
    "draft": "stub",
    "fact-checked": "draft",
    "ai-reviewed": "fact-checked",
    "approved": "ai-reviewed",
}
STAGE_LABEL = {
    "stub": "DRAFT · Stub",
    "draft": "DRAFT · Drafted",
    "fact-checked": "DRAFT · AI Fact-Checked",
    "ai-reviewed": "DRAFT · AI Reviewed",
    "approved": "Approved",
}


@dataclass(frozen=True)
class PageEntry:
    element: int  # 0 for top-level guide pages, or 1/3/8
    kind: str  # guide | element | subelement | key_topic
    label: str
    rel_path: str
    status: str


def collect_pages(repo_root: Path, elements: tuple[int, ...] = (1, 3, 8)) -> list[PageEntry]:
    entries: list[PageEntry] = []

    # Top-level general guide pages (content/*.md excluding _index.md)
    content_dir = repo_root / "content"
    guide_items: list[tuple[int, str, str, str]] = []
    if content_dir.is_dir():
        for guide_path in sorted(content_dir.glob("*.md")):
            if guide_path.name == "_index.md":
                continue
            fm, _ = parse_frontmatter(guide_path.read_text(encoding="utf-8"))
            weight = int(fm.get("weight", 999))
            title = str(fm.get("title", guide_path.stem)).strip()
            guide_items.append(
                (weight, guide_path.name, title, str(fm.get("status", "stub")))
            )
    guide_items.sort(key=lambda t: (t[0], t[1]))
    for _, fname, title, status in guide_items:
        entries.append(
            PageEntry(
                element=0,
                kind="guide",
                label=title,
                rel_path=(content_dir / fname).relative_to(repo_root).as_posix(),
                status=status,
            )
        )

    for el in elements:
        el_dir = content_dir / f"element-{el}"
        if not el_dir.is_dir():
            continue

        # Element overview page
        el_index = el_dir / "_index.md"
        if el_index.is_file():
            fm, _ = parse_frontmatter(el_index.read_text(encoding="utf-8"))
            entries.append(
                PageEntry(
                    element=el,
                    kind="element",
                    label=f"Element {el} Overview",
                    rel_path=el_index.relative_to(repo_root).as_posix(),
                    status=str(fm.get("status", "stub")),
                )
            )

        # Collect subelements
        subs: list[tuple[int, str, str, str, str]] = []
        for sub_index in sorted(el_dir.glob("subelement-*/_index.md")):
            fm, _ = parse_frontmatter(sub_index.read_text(encoding="utf-8"))
            weight = int(fm.get("weight", 999))
            sub_code = str(fm.get("subelement", "")).strip()
            sub_title = str(fm.get("subelement_title", "")).strip()
            subs.append(
                (
                    weight,
                    sub_code,
                    sub_title,
                    sub_index.relative_to(repo_root).as_posix(),
                    str(fm.get("status", "stub")),
                )
            )
        subs.sort(key=lambda t: (t[0], t[1]))

        # Group key topics by subelement
        kts_by_sub: dict[str, list[tuple[int, str, str, str]]] = defaultdict(list)
        for kt_path in sorted(el_dir.glob("*.md")):
            if kt_path.name == "_index.md":
                continue
            fm, _ = parse_frontmatter(kt_path.read_text(encoding="utf-8"))
            sub_code = str(fm.get("subelement", "")).strip()
            kt_num = int(fm.get("key_topic", 999))
            title = str(fm.get("title", kt_path.stem)).strip()
            kts_by_sub[sub_code].append(
                (kt_num, title, kt_path.relative_to(repo_root).as_posix(), str(fm.get("status", "stub")))
            )

        for _, sub_code, sub_title, sub_rel, sub_status in subs:
            entries.append(
                PageEntry(
                    element=el,
                    kind="subelement",
                    label=f"Subelement {sub_code}: {sub_title}",
                    rel_path=sub_rel,
                    status=sub_status,
                )
            )
            for kt_num, title, kt_rel, kt_status in sorted(kts_by_sub.get(sub_code, [])):
                entries.append(
                    PageEntry(
                        element=el,
                        kind="key_topic",
                        label=f"KT {kt_num:02d}: {title}",
                        rel_path=kt_rel,
                        status=kt_status,
                    )
                )

    return entries


def count_by_status(entries: list[PageEntry]) -> dict[str, int]:
    counts = {s: 0 for s in VALID_STATUSES}
    for e in entries:
        if e.status in counts:
            counts[e.status] += 1
    return counts


def _mark(status: str, required_stage: str) -> str:
    rank = STAGE_RANK.get(status, 0)
    return "[x]" if rank >= STAGE_RANK[required_stage] else "[ ]"


def render_progress_md(entries: list[PageEntry]) -> str:
    lines: list[str] = [
        "# GROLDAR Editorial Progress Tracker",
        "",
        "Generated directly from YAML frontmatter `status:` fields by `python3 scripts/progress.py --write`. Do not edit checkmarks by hand — update the page's frontmatter and rerun the generator.",
        "",
        "## Workflow Stages (Strict Order)",
        "",
        "1. `stub` — Needs prose drafted (`DRAFT · Stub`)",
        "2. `draft` — Prose drafted; needs AI fact-check (`DRAFT · Drafted`)",
        "3. `fact-checked` — AI fact-checked; needs AI review (`DRAFT · AI Fact-Checked`)",
        "4. `ai-reviewed` — AI reviewed; needs human review/approval (`DRAFT · AI Reviewed`)",
        "5. `approved` — Human reviewed & approved (all `DRAFT` indicators removed)",
        "",
        "## Resuming Work",
        "",
        "```bash",
        "# Check the next Element 1 page(s) awaiting prose drafting",
        "python3 scripts/progress.py --element 1 --stage draft --next --limit 5",
        "",
        "# Check the next page(s) awaiting AI fact-check, AI review, or human approval",
        "python3 scripts/progress.py --element 1 --stage fact-checked --next --limit 5",
        "python3 scripts/progress.py --element 1 --stage ai-reviewed --next --limit 5",
        "python3 scripts/progress.py --element 1 --stage approved --next --limit 5",
        "",
        "# Regenerate this file after updating frontmatter",
        "python3 scripts/progress.py --write",
        "```",
        "",
        "## Summary",
        "",
        "| Scope | Total Pages | Stub | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    guide_entries = [e for e in entries if e.element == 0]
    if guide_entries:
        gc = count_by_status(guide_entries)
        lines.append(
            f"| Guide Pages | {len(guide_entries)} | {gc['stub']} | {gc['draft']} | "
            f"{gc['fact-checked']} | {gc['ai-reviewed']} | {gc['approved']} |"
        )

    for el in (1, 3, 8):
        el_entries = [e for e in entries if e.element == el]
        c = count_by_status(el_entries)
        lines.append(
            f"| Element {el} | {len(el_entries)} | {c['stub']} | {c['draft']} | "
            f"{c['fact-checked']} | {c['ai-reviewed']} | {c['approved']} |"
        )
    tc = count_by_status(entries)
    lines.append(
        f"| **Total** | **{len(entries)}** | **{tc['stub']}** | **{tc['draft']}** | "
        f"**{tc['fact-checked']}** | **{tc['ai-reviewed']}** | **{tc['approved']}** |"
    )

    if guide_entries:
        gc = count_by_status(guide_entries)
        done_guide = gc["draft"] + gc["fact-checked"] + gc["ai-reviewed"] + gc["approved"]
        lines.extend(
            [
                "",
                f"## General Guide Pages ({done_guide}/{len(guide_entries)} drafted or further)",
                "",
                "| Page | File | Status | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |",
                "| :--- | :--- | :--- | :---: | :---: | :---: | :---: |",
            ]
        )
        for e in guide_entries:
            lines.append(
                f"| **{e.label}** | `{e.rel_path}` | `{e.status}` | "
                f"{_mark(e.status, 'draft')} | {_mark(e.status, 'fact-checked')} | "
                f"{_mark(e.status, 'ai-reviewed')} | {_mark(e.status, 'approved')} |"
            )

    for el in (1, 3, 8):
        el_entries = [e for e in entries if e.element == el]
        c = count_by_status(el_entries)
        done_draft = c["draft"] + c["fact-checked"] + c["ai-reviewed"] + c["approved"]
        lines.extend(
            [
                "",
                f"## Element {el} ({done_draft}/{len(el_entries)} drafted or further)",
                "",
                "| Page | File | Status | Drafted | AI Fact-Checked | AI Reviewed | Human Approved |",
                "| :--- | :--- | :--- | :---: | :---: | :---: | :---: |",
            ]
        )
        for e in el_entries:
            label = f"**{e.label}**" if e.kind in {"element", "subelement"} else e.label
            lines.append(
                f"| {label} | `{e.rel_path}` | `{e.status}` | "
                f"{_mark(e.status, 'draft')} | {_mark(e.status, 'fact-checked')} | "
                f"{_mark(e.status, 'ai-reviewed')} | {_mark(e.status, 'approved')} |"
            )

    lines.append("")
    return "\n".join(lines)


def print_summary(entries: list[PageEntry]) -> None:
    print("GROLDAR Editorial Progress Summary")
    print("=" * 82)
    print(f"{'Scope':<14} {'Pages':>6}  {'stub':>6} {'draft':>7} {'fact-chk':>9} {'ai-rev':>8} {'approved':>9}")
    print("-" * 82)
    guide_entries = [e for e in entries if e.element == 0]
    if guide_entries:
        gc = count_by_status(guide_entries)
        print(
            f"{'Guide Pages':<14} {len(guide_entries):>6}  "
            f"{gc['stub']:>6} {gc['draft']:>7} {gc['fact-checked']:>9} {gc['ai-reviewed']:>8} {gc['approved']:>9}"
        )
    for el in (1, 3, 8):
        el_entries = [e for e in entries if e.element == el]
        if not el_entries:
            continue
        c = count_by_status(el_entries)
        print(
            f"{'Element ' + str(el):<14} {len(el_entries):>6}  "
            f"{c['stub']:>6} {c['draft']:>7} {c['fact-checked']:>9} {c['ai-reviewed']:>8} {c['approved']:>9}"
        )
    tc = count_by_status(entries)
    print("-" * 82)
    print(
        f"{'Total':<14} {len(entries):>6}  "
        f"{tc['stub']:>6} {tc['draft']:>7} {tc['fact-checked']:>9} {tc['ai-reviewed']:>8} {tc['approved']:>9}"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Track GROLDAR 5-stage editorial progress.")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--element", type=int, choices=(1, 3, 8), default=None)
    parser.add_argument("--stage", choices=("draft", "fact-checked", "ai-reviewed", "approved"), default="draft")
    parser.add_argument("--next", action="store_true", help="List next page(s) ready for --stage")
    parser.add_argument("--limit", type=int, default=5, help="Max pages printed with --next")
    parser.add_argument("--write", action="store_true", help="Write PROGRESS.md from current frontmatter")
    parser.add_argument("--check", action="store_true", help="Verify PROGRESS.md is up to date")
    args = parser.parse_args()

    all_entries = collect_pages(args.repo_root)

    if args.write:
        out_path = args.repo_root / "PROGRESS.md"
        out_path.write_text(render_progress_md(all_entries), encoding="utf-8")
        print(f"[OK] Wrote {out_path.relative_to(args.repo_root)} ({len(all_entries)} pages tracked).")
        return 0

    if args.check:
        out_path = args.repo_root / "PROGRESS.md"
        expected = render_progress_md(all_entries)
        if not out_path.is_file() or out_path.read_text(encoding="utf-8") != expected:
            print("[FAIL] PROGRESS.md is out of date. Run: python3 scripts/progress.py --write", file=sys.stderr)
            return 1
        print("[OK] PROGRESS.md is up to date.")
        return 0

    filtered = [e for e in all_entries if args.element is None or e.element == args.element]
    if args.next:
        needed = PREV_STAGE[args.stage]
        matches = [e for e in filtered if e.status == needed]
        if not matches:
            scope = f"Element {args.element}" if args.element is not None else "all elements"
            print(f"No pages in {scope} waiting for `{args.stage}` (with status `{needed}`).")
            return 0
        for e in matches[: args.limit]:
            print(f"{e.rel_path}\t{e.status}\t{e.label}")
        return 0

    print_summary(filtered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
