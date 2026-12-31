"""Abstract interface for GROLDAR retrieval backends."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable
from typing import Any

from models import DocumentChunk, SearchResult


class SearchBackend(ABC):
    """Common interface implemented by local SQLite FTS5 and optional Gemini File Search."""

    @abstractmethod
    def reset_and_index(self, chunks: Iterable[DocumentChunk]) -> int:
        """Replace indexed documents and return count of indexed chunks."""

    @abstractmethod
    def search(
        self,
        query: str,
        *,
        top_k: int = 5,
        source_type: str | None = None,
    ) -> list[SearchResult]:
        """Return citation-backed search results ranked by relevance."""

    @abstractmethod
    def stats(self) -> dict[str, Any]:
        """Return index statistics suitable for CLI display."""
