#!/usr/bin/env python3
"""Generate idempotent stub pages for every Key Topic across Elements 1, 3, and 8.

Reads canonical question pools from `data/pools/element{1,3,8}.json` and writes
`content/element-{1,3,8}/kt-{kt:02d}-{slug}.md` with full frontmatter and
`{{< pool-quiz >}}` so every official FCC question is immediately accessible.

Safety:
  - Never overwrites or removes existing pages with status `draft` or `verified`.
  - Replaces outdated partial `status: "stub"` files (including removing a stub
    with an old filename slug when generating the canonical filename).

Usage:
  python3 scripts/scaffold_stubs.py
"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from verify_coverage import parse_frontmatter  # noqa: E402


def slugify(title: str) -> str:
    s = title.replace("’", "").replace("'", "").replace('"', "")
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "topic"


def yaml_quote(val: str) -> str:
    escaped = val.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def _question_sort_key(qid: str) -> tuple[int, str, int]:
    m = re.match(r"^[138]-(\d+)([A-Z])(\d+)$", qid)
    if not m:
        return (999, "Z", 999)
    return (int(m.group(1)), m.group(2), int(m.group(3)))


def build_stub_markdown(
    *,
    element: int,
    subelement: str,
    subelement_title: str,
    key_topic: int,
    title: str,
    qids: list[str],
    source_label: str,
) -> str:
    q_first, q_last = qids[0], qids[-1]
    summary = (
        f"Practice all {len(qids)} official FCC questions ({q_first}–{q_last}) for {title} "
        "while full textbook prose is in progress."
    )
    q_lines = "\n".join(f'  - "{qid}"' for qid in qids)
    source_entry = f"{source_label} (Subelement {subelement}, Key Topic {key_topic} — {q_first} through {q_last})"

    return (
        "---\n"
        f"title: {yaml_quote(title)}\n"
        f"element: {element}\n"
        f"subelement: {yaml_quote(subelement)}\n"
        f"subelement_title: {yaml_quote(subelement_title)}\n"
        f"key_topic: {key_topic}\n"
        f"weight: {key_topic}\n"
        'status: "stub"\n'
        f"summary: {yaml_quote(summary)}\n"
        "questions:\n"
        f"{q_lines}\n"
        "sources:\n"
        f"  - {yaml_quote(source_entry)}\n"
        "---\n\n"
        f"> **Status: Stub.** Full original textbook prose and diagrams for **{title}** "
        f"(Element {element}, Subelement {subelement}: {subelement_title}, Key Topic {key_topic}) "
        f"are coming soon. All {len(qids)} official FCC exam questions ({q_first}–{q_last}) "
        "are available right now in the interactive quiz below.\n\n"
        "{{< pool-quiz >}}\n"
    )


def scaffold_element(repo_root: Path, element: int) -> tuple[int, int, int]:
    pool_path = repo_root / "data" / "pools" / f"element{element}.json"
    content_dir = repo_root / "content" / f"element-{element}"
    content_dir.mkdir(parents=True, exist_ok=True)

    pool = json.loads(pool_path.read_text(encoding="utf-8"))
    source_label = pool.get("source", f"FCC Commercial Element {element} Question Pool")

    # Index existing non-_index.md files by key_topic
    existing_by_kt: dict[int, list[tuple[Path, str]]] = defaultdict(list)
    for md in sorted(content_dir.glob("*.md")):
        if md.name == "_index.md":
            continue
        fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
        kt = fm.get("key_topic")
        status = str(fm.get("status", "stub"))
        if isinstance(kt, int):
            existing_by_kt[kt].append((md, status))

    # Group pool questions by key_topic
    grouped: dict[int, list[dict]] = defaultdict(list)
    for q in pool["questions"]:
        grouped[int(q["key_topic"])].append(q)

    written = 0
    preserved = 0
    removed = 0

    for kt in sorted(grouped.keys()):
        qs = sorted(grouped[kt], key=lambda x: _question_sort_key(x["id"]))
        qids = [q["id"] for q in qs]
        sub = qs[0]["subelement"]
        sub_title = qs[0]["subelement_title"]
        kt_title = qs[0]["key_topic_title"]

        existing = existing_by_kt.get(kt, [])
        protected = [p for p, st in existing if st in {"draft", "verified"}]
        if protected:
            preserved += 1
            continue

        target_name = f"kt-{kt:02d}-{slugify(kt_title)}.md"
        target_path = content_dir / target_name

        # Remove any old stub file with a different slug for this Key Topic
        for old_path, _ in existing:
            if old_path != target_path:
                old_path.unlink()
                removed += 1
                print(f"  [-] Removed superseded stub: {old_path.relative_to(repo_root)}")

        rendered = build_stub_markdown(
            element=element,
            subelement=sub,
            subelement_title=sub_title,
            key_topic=kt,
            title=kt_title,
            qids=qids,
            source_label=source_label,
        )
        if not target_path.exists() or target_path.read_text(encoding="utf-8") != rendered:
            target_path.write_text(rendered, encoding="utf-8")
            written += 1

    return written, preserved, removed


def main() -> int:
    total_written = 0
    total_preserved = 0
    total_removed = 0
    for el in (1, 3, 8):
        w, p, r = scaffold_element(REPO_ROOT, el)
        print(f"[OK] Element {el}: wrote/updated {w} stub(s), preserved {p} draft/verified, removed {r} old stub(s)")
        total_written += w
        total_preserved += p
        total_removed += r
    print(f"\nDone: {total_written} stub(s) written, {total_preserved} preserved, {total_removed} removed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
