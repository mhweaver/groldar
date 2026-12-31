#!/usr/bin/env python3
"""CLI for GROLDAR's citation-backed public-domain grounding / RAG layer.

Subcommands:
  fetch-ecfr  Download Title 47 eCFR XML files (Parts 13, 80, 87 by default)
  index       Parse files under sources/ into the local SQLite FTS5 index
  query       Search indexed docs and return file/page/section citations
  stats       Show counts of indexed files and chunks

Examples:
  python3 scripts/rag/rag.py fetch-ecfr --parts 13
  python3 scripts/rag/rag.py index
  python3 scripts/rag/rag.py query "Element 3 General Radiotelephone" --top-k 5
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAG_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(RAG_DIR))

from backends.base import SearchBackend  # noqa: E402
from backends.gemini_file_search import GeminiFileSearchBackend  # noqa: E402
from backends.local_fts5 import LocalFTS5Backend  # noqa: E402
from models import DocumentChunk  # noqa: E402
from parsers import parse_file  # noqa: E402

REPO_ROOT = RAG_DIR.parents[1]
DEFAULT_SOURCES = REPO_ROOT / "sources"
DEFAULT_DB = DEFAULT_SOURCES / "index.db"


def get_backend(name: str, db_path: Path) -> SearchBackend:
    if name == "local":
        return LocalFTS5Backend(db_path)
    if name == "gemini":
        return GeminiFileSearchBackend()
    raise ValueError(f"Unknown backend: {name}")


def resolve_ecfr_date(fallback: str = "2026-01-01") -> str:
    url = "https://www.ecfr.gov/api/versioner/v1/titles.json"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "GROLDAR-RAG/1.0", "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        for title in payload.get("titles", []):
            if str(title.get("number")) == "47":
                for key in ("up_to_date_as_of", "latest_issue_date", "latest_amended_on"):
                    val = title.get(key)
                    if val:
                        return str(val)
    except Exception:
        pass
    return fallback


def cmd_fetch_ecfr(args: argparse.Namespace) -> int:
    ecfr_dir = args.sources_dir / "ecfr"
    ecfr_dir.mkdir(parents=True, exist_ok=True)
    issue_date = args.date or resolve_ecfr_date()
    print(f"Using eCFR Title 47 snapshot date: {issue_date}")

    for part in args.parts:
        url = f"https://www.ecfr.gov/api/versioner/v1/full/{issue_date}/title-47.xml?part={part}"
        out_path = ecfr_dir / f"title47-part{part}.xml"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "GROLDAR-RAG/1.0",
                "Accept": "application/xml",
                "Accept-Encoding": "gzip",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
                if resp.headers.get("Content-Encoding", "").lower() == "gzip":
                    data = gzip.decompress(data)
        except urllib.error.HTTPError as exc:
            print(f"[ERROR] Part {part}: HTTP {exc.code} from {url}", file=sys.stderr)
            return 1
        out_path.write_bytes(data)
        print(f"[OK] Downloaded 47 CFR Part {part} ({len(data):,} bytes) -> {out_path}")
    return 0


def cmd_index(args: argparse.Namespace) -> int:
    sources_dir: Path = args.sources_dir
    if not sources_dir.exists():
        print(f"[ERROR] Sources directory does not exist: {sources_dir}", file=sys.stderr)
        return 1

    chunks: list[DocumentChunk] = []
    file_count = 0
    for path in sorted(sources_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name == args.db.name:
            continue
        if path.suffix.lower() not in {".xml", ".pdf", ".txt", ".md", ".html", ".htm"}:
            continue
        parsed = parse_file(path, sources_dir)
        if parsed:
            file_count += 1
            chunks.extend(parsed)
            print(f"  + {path.relative_to(sources_dir)}: {len(parsed)} chunks")

    backend = get_backend("local", args.db)
    total = backend.reset_and_index(chunks)
    print(f"[OK] Indexed {total} chunks from {file_count} file(s) -> {args.db}")
    return 0


def cmd_query(args: argparse.Namespace) -> int:
    backend = get_backend(args.backend, args.db)
    results = backend.search(args.query, top_k=args.top_k, source_type=args.source_type)

    if args.json:
        print(json.dumps([r.to_dict() for r in results], indent=2, ensure_ascii=False))
        return 0

    if not results:
        print("No matching excerpts found.")
        return 0

    for i, r in enumerate(results, start=1):
        print(f"\n[{i}] {r.citation}  ({r.source_type}, score={r.score})")
        print(f"    File: {r.source_file}")
        print(f"    {r.snippet}")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    backend = get_backend(args.backend, args.db)
    print(json.dumps(backend.stats(), indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="GROLDAR public-domain grounding / RAG CLI.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_fetch = sub.add_parser("fetch-ecfr", help="Download eCFR Title 47 XML parts.")
    p_fetch.add_argument("--parts", nargs="+", type=int, default=[13, 80, 87])
    p_fetch.add_argument("--date", type=str, default=None, help="Snapshot date YYYY-MM-DD (auto-detected if omitted)")
    p_fetch.add_argument("--sources-dir", type=Path, default=DEFAULT_SOURCES)
    p_fetch.set_defaults(func=cmd_fetch_ecfr)

    p_idx = sub.add_parser("index", help="Build the local SQLite FTS5 index from sources/.")
    p_idx.add_argument("--sources-dir", type=Path, default=DEFAULT_SOURCES)
    p_idx.add_argument("--db", type=Path, default=DEFAULT_DB)
    p_idx.set_defaults(func=cmd_index)

    p_q = sub.add_parser("query", help="Search indexed public-domain references.")
    p_q.add_argument("query", type=str)
    p_q.add_argument("--top-k", type=int, default=5)
    p_q.add_argument("--source-type", choices=["ecfr", "neets", "navcen", "fcc", "other"], default=None)
    p_q.add_argument("--backend", choices=["local", "gemini"], default="local")
    p_q.add_argument("--db", type=Path, default=DEFAULT_DB)
    p_q.add_argument("--json", action="store_true")
    p_q.set_defaults(func=cmd_query)

    p_s = sub.add_parser("stats", help="Display index statistics.")
    p_s.add_argument("--backend", choices=["local", "gemini"], default="local")
    p_s.add_argument("--db", type=Path, default=DEFAULT_DB)
    p_s.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
