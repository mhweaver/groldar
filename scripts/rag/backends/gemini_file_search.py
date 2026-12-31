"""Optional Gemini API File Search backend adapter.

Activates only when explicitly selected via `--backend gemini` with
`GEMINI_API_KEY` (and optional `GEMINI_RAG_STORE`) set in the environment.
The default GROLDAR workflow uses LocalFTS5Backend with zero API cost.
"""

from __future__ import annotations

import os
from collections.abc import Iterable
from typing import Any

from backends.base import SearchBackend
from models import DocumentChunk, SearchResult


class GeminiFileSearchBackend(SearchBackend):
    def __init__(self) -> None:
        self.api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        self.store_name = os.environ.get("GEMINI_RAG_STORE", "").strip()
        if not self.api_key:
            raise RuntimeError(
                "Gemini backend requires GEMINI_API_KEY in the environment. "
                "Omit --backend gemini to use the default zero-cost local SQLite FTS5 backend."
            )

    def _get_client(self) -> Any:
        try:
            from google import genai  # type: ignore[import-not-found]
        except ImportError as exc:
            raise RuntimeError(
                "Gemini backend requires the optional `google-genai` package (`pip install google-genai`)."
            ) from exc
        return genai.Client(api_key=self.api_key)

    def reset_and_index(self, chunks: Iterable[DocumentChunk]) -> int:
        raise NotImplementedError(
            "Remote File Search upload is intentionally opt-in. Upload public-domain PDFs to your "
            "Gemini File Search store and export GEMINI_RAG_STORE=<store_name>, then query with "
            "`rag.py query --backend gemini`."
        )

    def search(
        self,
        query: str,
        *,
        top_k: int = 5,
        source_type: str | None = None,
    ) -> list[SearchResult]:
        if not self.store_name:
            raise RuntimeError(
                "Set GEMINI_RAG_STORE to your Gemini File Search store resource name before querying."
            )
        client = self._get_client()
        prompt = f"Return up to {top_k} cited public-domain excerpts relevant to: {query}"
        if source_type:
            prompt += f" (prefer source type: {source_type})"

        response = client.models.generate_content(
            model=os.environ.get("GEMINI_RAG_MODEL", "gemini-2.5-flash"),
            contents=prompt,
            config={
                "tools": [
                    {
                        "file_search": {
                            "file_search_store_names": [self.store_name],
                        }
                    }
                ]
            },
        )
        text = getattr(response, "text", "") or str(response)
        return [
            SearchResult(
                citation=f"Gemini File Search ({self.store_name})",
                source_type=source_type or "gemini",
                source_file=self.store_name,
                title="Grounded Synthesis",
                snippet=text.strip(),
                score=1.0,
            )
        ]

    def stats(self) -> dict[str, Any]:
        return {
            "backend": "gemini_file_search",
            "api_key_configured": bool(self.api_key),
            "store_name": self.store_name or None,
        }
