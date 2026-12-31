"""Data models for indexed public-domain document chunks and search results."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class DocumentChunk:
    source_type: str  # ecfr | neets | navcen | fcc | other
    source_file: str  # relative path inside sources/
    citation: str     # e.g., "47 CFR § 13.7 — Classification of operator licenses" or "NAVEDTRA_14173.pdf p.42"
    title: str
    content: str
    page: int | None = None
    section: str | None = None


@dataclass(frozen=True)
class SearchResult:
    citation: str
    source_type: str
    source_file: str
    title: str
    snippet: str
    score: float
    page: int | None = None
    section: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
