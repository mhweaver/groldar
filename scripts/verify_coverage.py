#!/usr/bin/env python3
"""Automated QA and coverage validator for GROLDAR.

Validates:
  1. Canonical question pool JSON files under data/pools/element{1,3,8}.json.
  2. Required YAML frontmatter and 5-stage `status` on every Element, Subelement,
     and Key Topic page under content/element-{1,3,8}/.
  3. Every subelement defined in the pool has a corresponding
     content/element-{el}/subelement-{code}/_index.md page with no duplicates.
  4. Every Key Topic frontmatter question ID and inline {{< q "..." >}} shortcode
     resolves to a real question ID in the matching Element pool JSON.
  5. Inline {{< q "..." >}} IDs are declared in that page's frontmatter `questions`.
  6. No duplicate question IDs assigned across multiple pages in the same Element.
  7. Non-stub Key Topic pages include {{< pool-quiz >}}.
  8. Copyright / authoring hygiene: no verbatim official question stem (>= 30 chars)
     is pasted into Markdown prose outside shortcodes on any page.

Uses Python 3.12 stdlib only (no third-party YAML dependency required).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
KT_REQUIRED_KEYS = ("title", "element", "subelement", "key_topic", "status", "questions", "sources")
EL_REQUIRED_KEYS = ("title", "element", "status")
SUB_REQUIRED_KEYS = ("title", "element", "subelement", "subelement_title", "weight", "status")
GUIDE_REQUIRED_KEYS = ("title", "status")
VALID_STATUSES = ("stub", "draft", "fact-checked", "ai-reviewed", "approved")
DRAFTED_STATUSES = {"draft", "fact-checked", "ai-reviewed", "approved"}
INLINE_Q_RE = re.compile(r'\{\{<\s*q\s+"([^"]+)"\s*>\}\}')
POOL_QUIZ_RE = re.compile(r"\{\{<\s*pool-quiz\s*>\}\}")
SHORTCODE_RE = re.compile(r"\{\{<.*?>\}\}", re.DOTALL)


def _strip_quotes(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        inner = val[1:-1]
        if val[0] == '"':
            return inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner.replace("''", "'")
    return val


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Minimal stdlib YAML frontmatter parser supporting scalars and string lists."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError("Missing opening YAML frontmatter delimiter '---'")
    end = text.find("\n---\n", 4)
    if end == -1:
        if text.endswith("\n---"):
            end = len(text) - 4
        else:
            raise ValueError("Missing closing YAML frontmatter delimiter '---'")

    fm_lines = text[4:end].split("\n")
    body = text[end + 5 :] if end + 5 <= len(text) else ""
    data: dict[str, Any] = {}
    current_list_key: str | None = None

    for raw in fm_lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if stripped.startswith("- ") and current_list_key is not None:
            data[current_list_key].append(_strip_quotes(stripped[2:]))
            continue

        current_list_key = None
        if ":" not in raw:
            continue
        key, _, raw_val = raw.partition(":")
        key = key.strip()
        raw_val = raw_val.strip()

        if raw_val == "":
            data[key] = []
            current_list_key = key
        elif raw_val.startswith("[") and raw_val.endswith("]"):
            inner = raw_val[1:-1].strip()
            data[key] = [_strip_quotes(item) for item in inner.split(",") if item.strip()] if inner else []
        elif re.fullmatch(r"-?\d+", raw_val):
            data[key] = int(raw_val)
        elif raw_val.lower() in {"true", "false"}:
            data[key] = raw_val.lower() == "true"
        else:
            data[key] = _strip_quotes(raw_val)

    return data, body


def load_pools(pools_dir: Path) -> dict[int, tuple[dict[str, Any], dict[str, dict[str, Any]]]]:
    pools: dict[int, tuple[dict[str, Any], dict[str, dict[str, Any]]]] = {}
    for el in (1, 3, 8):
        path = pools_dir / f"element{el}.json"
        if not path.exists():
            raise FileNotFoundError(f"Missing canonical pool file: {path}")
        payload = json.loads(path.read_text(encoding="utf-8"))
        qmap: dict[str, dict[str, Any]] = {}
        for q in payload.get("questions", []):
            qid = q["id"]
            if qid in qmap:
                raise ValueError(f"Duplicate question ID {qid} inside {path}")
            qmap[qid] = q
        pools[el] = (payload, qmap)
    return pools


def _norm_for_stem_check(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def _check_retype(rel: Path, body: str, stem_index: list[tuple[str, str]], errors: list[str]) -> None:
    body_no_sc = _norm_for_stem_check(SHORTCODE_RE.sub(" ", body))
    for qid, norm_stem in stem_index:
        if norm_stem in body_no_sc:
            errors.append(
                f"{rel}: appears to retype official FCC question `{qid}` verbatim in Markdown; "
                f"use {{{{< q \"{qid}\" >}}}} and {{{{< pool-quiz >}}}} instead"
            )


def _format_counts(counts: dict[str, int]) -> str:
    return "/".join(str(counts[s]) for s in VALID_STATUSES)


def validate(repo_root: Path, require_complete: bool = False) -> int:
    pools_dir = repo_root / "data" / "pools"
    content_dir = repo_root / "content"
    errors: list[str] = []
    warnings: list[str] = []

    try:
        pools = load_pools(pools_dir)
    except Exception as exc:
        print(f"[ERROR] Failed loading pools: {exc}", file=sys.stderr)
        return 1

    # Track stems >= 30 chars for anti-retype hygiene check & validate figure assets
    stem_index: list[tuple[str, str]] = []
    pool_subelements: dict[int, set[str]] = {1: set(), 3: set(), 8: set()}
    for el, (_, qmap) in pools.items():
        for qid, q in qmap.items():
            pool_subelements[el].add(str(q["subelement"]))
            norm = _norm_for_stem_check(q["question"])
            if len(norm) >= 30:
                stem_index.append((qid, norm))
            fig_label = q.get("figure")
            fig_img = q.get("figure_image")
            if fig_label and not fig_img:
                errors.append(
                    f"data/pools/element{el}.json: question `{qid}` references {fig_label!r} "
                    "but is missing `figure_image`"
                )
            elif fig_img and not fig_label:
                errors.append(
                    f"data/pools/element{el}.json: question `{qid}` sets `figure_image`={fig_img!r} "
                    "but is missing `figure`"
                )
            if fig_img:
                asset_path = repo_root / "assets" / fig_img
                if not asset_path.is_file():
                    errors.append(
                        f"data/pools/element{el}.json: question `{qid}` `figure_image`={fig_img!r} "
                        f"does not exist at {asset_path.relative_to(repo_root)}"
                    )

    covered_by_el: dict[int, dict[str, list[str]]] = {1: defaultdict(list), 3: defaultdict(list), 8: defaultdict(list)}
    el_counts: dict[int, dict[str, int]] = {el: {s: 0 for s in VALID_STATUSES} for el in (1, 3, 8)}
    sub_counts: dict[int, dict[str, int]] = {el: {s: 0 for s in VALID_STATUSES} for el in (1, 3, 8)}
    kt_counts: dict[int, dict[str, int]] = {el: {s: 0 for s in VALID_STATUSES} for el in (1, 3, 8)}

    for el in (1, 3, 8):
        el_dir = content_dir / f"element-{el}"
        if not el_dir.exists():
            errors.append(f"content/element-{el}: directory is missing")
            continue

        # 1. Element overview _index.md
        el_index = el_dir / "_index.md"
        if not el_index.is_file():
            errors.append(f"content/element-{el}/_index.md: missing Element index page")
        else:
            rel = el_index.relative_to(repo_root)
            try:
                fm, body = parse_frontmatter(el_index.read_text(encoding="utf-8"))
            except ValueError as exc:
                errors.append(f"{rel}: {exc}")
            else:
                for key in EL_REQUIRED_KEYS:
                    if key not in fm:
                        errors.append(f"{rel}: missing required frontmatter key `{key}`")
                if fm.get("element") != el:
                    errors.append(f"{rel}: frontmatter element={fm.get('element')!r} does not match element-{el}")
                status = fm.get("status")
                if status not in VALID_STATUSES:
                    errors.append(f"{rel}: invalid status={status!r} (expected one of {list(VALID_STATUSES)})")
                else:
                    el_counts[el][status] += 1
                    if status in DRAFTED_STATUSES and not fm.get("sources"):
                        warnings.append(f"{rel}: `{status}` page has empty or missing `sources` list")
                _check_retype(rel, body, stem_index, errors)

        # 2. Subelement _index.md pages & Key Topic pages
        seen_subs: dict[str, list[str]] = defaultdict(list)
        _, qmap = pools[el]

        for md_path in sorted(el_dir.rglob("*.md")):
            if md_path == el_index:
                continue
            rel = md_path.relative_to(repo_root)
            raw = md_path.read_text(encoding="utf-8")
            try:
                fm, body = parse_frontmatter(raw)
            except ValueError as exc:
                errors.append(f"{rel}: {exc}")
                continue

            is_sub_page = md_path.name == "_index.md"
            if is_sub_page:
                for key in SUB_REQUIRED_KEYS:
                    if key not in fm:
                        errors.append(f"{rel}: missing required frontmatter key `{key}`")
                if fm.get("element") != el:
                    errors.append(f"{rel}: frontmatter element={fm.get('element')!r} does not match element-{el}")
                sub = str(fm.get("subelement", "")).strip()
                if sub:
                    expected_dir = f"subelement-{sub.lower()}"
                    if md_path.parent.parent != el_dir or md_path.parent.name != expected_dir:
                        errors.append(
                            f"{rel}: expected subelement page path content/element-{el}/{expected_dir}/_index.md"
                        )
                    if sub not in pool_subelements[el]:
                        errors.append(f"{rel}: subelement `{sub}` not found in data/pools/element{el}.json")
                    seen_subs[sub].append(str(rel))
                status = fm.get("status")
                if status not in VALID_STATUSES:
                    errors.append(f"{rel}: invalid status={status!r} (expected one of {list(VALID_STATUSES)})")
                else:
                    sub_counts[el][status] += 1
                    if status in DRAFTED_STATUSES and not fm.get("sources"):
                        warnings.append(f"{rel}: `{status}` page has empty or missing `sources` list")
                if "sources" in fm and not isinstance(fm["sources"], list):
                    errors.append(f"{rel}: frontmatter `sources` must be a YAML list")
                _check_retype(rel, body, stem_index, errors)
                continue

            # Key Topic page
            for key in KT_REQUIRED_KEYS:
                if key not in fm:
                    errors.append(f"{rel}: missing required frontmatter key `{key}`")

            fm_el = fm.get("element")
            if fm_el != el:
                errors.append(f"{rel}: frontmatter element={fm_el!r} does not match directory element-{el}")

            status = fm.get("status")
            if status not in VALID_STATUSES:
                errors.append(f"{rel}: invalid status={status!r} (expected one of {list(VALID_STATUSES)})")
            else:
                kt_counts[el][status] += 1

            fm_questions = fm.get("questions", [])
            if not isinstance(fm_questions, list):
                errors.append(f"{rel}: frontmatter `questions` must be a YAML list")
                fm_questions = []

            fm_sources = fm.get("sources", [])
            if not isinstance(fm_sources, list):
                errors.append(f"{rel}: frontmatter `sources` must be a YAML list")

            # Validate frontmatter question IDs
            fm_q_set: set[str] = set()
            seen_in_page: set[str] = set()
            for qid in fm_questions:
                if qid in seen_in_page:
                    errors.append(f"{rel}: duplicate question ID `{qid}` in frontmatter `questions`")
                seen_in_page.add(qid)
                if qid not in qmap:
                    errors.append(f"{rel}: frontmatter question ID `{qid}` not found in data/pools/element{el}.json")
                else:
                    fm_q_set.add(qid)
                    covered_by_el[el][qid].append(str(rel))

            # Validate inline {{< q "ID" >}} shortcodes
            inline_ids = INLINE_Q_RE.findall(body)
            inline_set = set(inline_ids)
            for qid in inline_ids:
                if qid not in qmap:
                    errors.append(f"{rel}: inline {{{{< q \"{qid}\" >}}}} not found in data/pools/element{el}.json")
                elif qid not in fm_q_set:
                    errors.append(
                        f"{rel}: inline {{{{< q \"{qid}\" >}}}} is not listed in frontmatter `questions`"
                    )

            # Check non-stub pages
            if status in DRAFTED_STATUSES:
                if not POOL_QUIZ_RE.search(body):
                    errors.append(f"{rel}: `{status}` page must end with {{{{< pool-quiz >}}}} shortcode")
                uncited = sorted(fm_q_set - inline_set)
                if uncited:
                    warnings.append(
                        f"{rel}: frontmatter question(s) not referenced inline with {{{{< q >}}}}: {', '.join(uncited)}"
                    )
                if not fm_sources:
                    warnings.append(f"{rel}: `{status}` page has empty `sources` list")

            _check_retype(rel, body, stem_index, errors)

        # Ensure every pool subelement has exactly one page
        missing_subs = sorted(pool_subelements[el] - set(seen_subs.keys()))
        for sub in missing_subs:
            errors.append(
                f"Element {el}: missing subelement page content/element-{el}/subelement-{sub.lower()}/_index.md"
            )
        for sub, paths in sorted(seen_subs.items()):
            if len(paths) > 1:
                errors.append(f"Element {el}: duplicate subelement `{sub}` pages: {', '.join(paths)}")

    # Top-level guide pages (content/*.md, e.g. introduction.md)
    guide_counts = {s: 0 for s in VALID_STATUSES}
    for gp in sorted(content_dir.glob("*.md")):
        if gp.name == "_index.md":
            continue
        rel = gp.relative_to(repo_root)
        try:
            fm, body = parse_frontmatter(gp.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"{rel}: {exc}")
            continue
        for key in GUIDE_REQUIRED_KEYS:
            if key not in fm:
                errors.append(f"{rel}: missing required frontmatter key `{key}`")
        status = fm.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{rel}: invalid status={status!r} (expected one of {list(VALID_STATUSES)})")
        else:
            guide_counts[status] += 1
            if status in DRAFTED_STATUSES and not fm.get("sources"):
                warnings.append(f"{rel}: `{status}` page has empty or missing `sources` list")
        if "sources" in fm and not isinstance(fm["sources"], list):
            errors.append(f"{rel}: `sources` must be a list")
        _check_retype(rel, body, stem_index, errors)

    # Duplicate coverage across pages & coverage summary
    print("GROLDAR Question Pool & Editorial Workflow Report")
    print("=" * 94)
    stage_hdr = "/".join(VALID_STATUSES)
    print(f"{'Element':<11} {'Pool':>5} {'Cov':>5} {'Miss':>5} {'Dup':>4}  {'El'}          {'Sub'}           {'KT (' + stage_hdr + ')'}")
    print("-" * 94)

    for el in (1, 3, 8):
        payload, qmap = pools[el]
        total = len(qmap)
        covered_ids = set(covered_by_el[el].keys())
        missing_ids = sorted(set(qmap.keys()) - covered_ids)
        dupes = {qid: pages for qid, pages in covered_by_el[el].items() if len(pages) > 1}
        for qid, pages in sorted(dupes.items()):
            errors.append(f"Element {el}: duplicate assignment of `{qid}` across pages: {', '.join(pages)}")
        if require_complete and missing_ids:
            errors.append(f"Element {el}: {len(missing_ids)} missing question(s): {', '.join(missing_ids[:10])}")

        tag = f"Element {el}" + ("*" if payload.get("is_sample_fixture") else "")
        print(
            f"{tag:<11} {total:>5} {len(covered_ids):>5} {len(missing_ids):>5} {len(dupes):>4}  "
            f"{_format_counts(el_counts[el]):<12} {_format_counts(sub_counts[el]):<14} {_format_counts(kt_counts[el])}"
        )

    print("-" * 94)
    if sum(guide_counts.values()):
        print(f"Guide pages: {_format_counts(guide_counts)}")
    print(f"Stage order: {stage_hdr}")

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nErrors ({len(errors)}):", file=sys.stderr)
        for e in errors:
            print(f"  [FAIL] {e}", file=sys.stderr)
        return 1

    print("\n[OK] Validation passed with 0 errors.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate GROLDAR content coverage and copyright hygiene.")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--require-complete", action="store_true", help="Fail if any pool question is uncovered")
    args = parser.parse_args()
    return validate(args.repo_root, require_complete=args.require_complete)


if __name__ == "__main__":
    raise SystemExit(main())
