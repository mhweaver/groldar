"""Zero-cost offline SQLite FTS5 + BM25 search backend."""

from __future__ import annotations

import re
import sqlite3
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from backends.base import SearchBackend
from models import DocumentChunk, SearchResult


def _build_fts_query(raw: str) -> str:
    """Turn natural-language user queries into safe FTS5 match expressions."""
    tokens = re.findall(r"[A-Za-z0-9§]+", raw)
    cleaned = [t.replace("§", "") for t in tokens if len(t.replace("§", "")) >= 2]
    if not cleaned:
        return ""
    return " ".join(f'"{tok}"' for tok in cleaned)


class LocalFTS5Backend(SearchBackend):
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_type TEXT NOT NULL,
                    source_file TEXT NOT NULL,
                    citation TEXT NOT NULL,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    page INTEGER,
                    section TEXT
                );
                CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
                    title,
                    citation,
                    content,
                    content='chunks',
                    content_rowid='id',
                    tokenize='porter unicode61'
                );
                CREATE INDEX IF NOT EXISTS idx_chunks_source_type ON chunks(source_type);
                """
            )

    def reset_and_index(self, chunks: Iterable[DocumentChunk]) -> int:
        count = 0
        with self._connect() as conn:
            conn.execute("DELETE FROM chunks")
            conn.execute("DELETE FROM chunks_fts")
            for chunk in chunks:
                cur = conn.execute(
                    """
                    INSERT INTO chunks (source_type, source_file, citation, title, content, page, section)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        chunk.source_type,
                        chunk.source_file,
                        chunk.citation,
                        chunk.title,
                        chunk.content,
                        chunk.page,
                        chunk.section,
                    ),
                )
                rowid = cur.lastrowid
                conn.execute(
                    "INSERT INTO chunks_fts (rowid, title, citation, content) VALUES (?, ?, ?, ?)",
                    (rowid, chunk.title, chunk.citation, chunk.content),
                )
                count += 1
            conn.commit()
        return count

    def search(
        self,
        query: str,
        *,
        top_k: int = 5,
        source_type: str | None = None,
    ) -> list[SearchResult]:
        fts_expr = _build_fts_query(query)
        if not fts_expr:
            return []

        params: list[Any] = [fts_expr]
        filter_sql = ""
        if source_type:
            filter_sql = "AND c.source_type = ?"
            params.append(source_type)
        params.append(top_k)

        sql = f"""
            SELECT
                c.source_type,
                c.source_file,
                c.citation,
                c.title,
                c.page,
                c.section,
                snippet(chunks_fts, 2, '[', ']', ' … ', 36) AS snippet,
                bm25(chunks_fts, 3.0, 2.0, 1.0) AS rank_score
            FROM chunks_fts
            JOIN chunks c ON c.id = chunks_fts.rowid
            WHERE chunks_fts MATCH ?
            {filter_sql}
            ORDER BY rank_score
            LIMIT ?
        """
        with self._connect() as conn:
            try:
                rows = conn.execute(sql, params).fetchall()
            except sqlite3.OperationalError:
                # Fallback to OR query if strict phrase tokens fail
                or_expr = " OR ".join(fts_expr.split())
                params[0] = or_expr
                rows = conn.execute(sql, params).fetchall()

        return [
            SearchResult(
                citation=row["citation"],
                source_type=row["source_type"],
                source_file=row["source_file"],
                title=row["title"],
                snippet=re.sub(r"\s+", " ", row["snippet"]).strip(),
                score=round(-float(row["rank_score"]), 4),
                page=row["page"],
                section=row["section"],
            )
            for row in rows
        ]

    def stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            total = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
            by_type = dict(
                conn.execute(
                    "SELECT source_type, COUNT(*) FROM chunks GROUP BY source_type ORDER BY source_type"
                ).fetchall()
            )
            files = conn.execute("SELECT COUNT(DISTINCT source_file) FROM chunks").fetchone()[0]
        return {
            "backend": "local_fts5",
            "db_path": str(self.db_path),
            "total_chunks": total,
            "total_files": files,
            "by_source_type": by_type,
        }
