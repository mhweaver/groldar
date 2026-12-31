"""Parsers for public-domain sources: eCFR XML, NEETS/FCC PDFs, and text/Markdown/HTML."""

from __future__ import annotations

import html
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from models import DocumentChunk


def _clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def infer_source_type(rel_path: Path) -> str:
    parts = [p.lower() for p in rel_path.parts]
    if "ecfr" in parts:
        return "ecfr"
    if "neets" in parts:
        return "neets"
    if "navcen" in parts:
        return "navcen"
    if "pools" in parts or "fcc" in parts:
        return "fcc"
    return "other"


def parse_ecfr_xml(path: Path, rel_path: str) -> list[DocumentChunk]:
    """Parse an eCFR Versioner API XML file into section-level chunks."""
    tree = ET.parse(path)
    root = tree.getroot()
    chunks: list[DocumentChunk] = []

    for div8 in root.iter("DIV8"):
        sec_num = div8.attrib.get("N", "").strip()
        head_el = div8.find("HEAD")
        head_text = _clean_text("".join(head_el.itertext())) if head_el is not None else sec_num

        # Gather paragraph text inside the section excluding HEAD
        body_parts: list[str] = []
        for child in div8:
            if child.tag == "HEAD":
                continue
            txt = _clean_text("".join(child.itertext()))
            if txt:
                body_parts.append(txt)

        body = "\n\n".join(body_parts)
        if not body:
            continue

        citation = f"47 CFR {head_text}" if head_text.startswith("§") else f"47 CFR § {sec_num} — {head_text}"
        chunks.append(
            DocumentChunk(
                source_type="ecfr",
                source_file=rel_path,
                citation=citation,
                title=head_text,
                content=body,
                section=sec_num or None,
            )
        )
    return chunks


def parse_pdf(path: Path, rel_path: str, source_type: str) -> list[DocumentChunk]:
    """Extract page-level chunks from a PDF using poppler `pdftotext` (or optional `pypdf`)."""
    pdftotext = shutil.which("pdftotext")
    if pdftotext:
        result = subprocess.run(
            [pdftotext, str(path), "-"],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        raw_pages = result.stdout.split("\f")
    else:
        try:
            import pypdf  # type: ignore[import-not-found]
        except ImportError as exc:
            raise RuntimeError("PDF indexing requires `pdftotext` (poppler-utils) or `pypdf`.") from exc
        reader = pypdf.PdfReader(str(path))
        raw_pages = [page.extract_text() or "" for page in reader.pages]

    chunks: list[DocumentChunk] = []
    for idx, raw_page in enumerate(raw_pages, start=1):
        cleaned = _clean_text(raw_page)
        if len(cleaned) < 40:
            continue
        chunks.append(
            DocumentChunk(
                source_type=source_type,
                source_file=rel_path,
                citation=f"{path.name} p.{idx}",
                title=f"{path.stem} (Page {idx})",
                content=cleaned,
                page=idx,
            )
        )
    return chunks


def parse_text_or_html(path: Path, rel_path: str, source_type: str) -> list[DocumentChunk]:
    """Chunk Markdown, plain text, or HTML files by headings or ~1800-char blocks."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() in {".html", ".htm"}:
        # Strip script/style blocks and tags cleanly with stdlib regex
        raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.IGNORECASE | re.DOTALL)
        raw = re.sub(r"</?(h[1-6]|p|li|br|div|section|article)[^>]*>", "\n", raw, flags=re.IGNORECASE)
        raw = re.sub(r"<[^>]+>", " ", raw)
        raw = html.unescape(raw)

    cleaned = _clean_text(raw)
    if not cleaned:
        return []

    # Split on Markdown headings where present
    sections = re.split(r"(?m)^(?=#{1,3}\s+)", cleaned)
    chunks: list[DocumentChunk] = []
    for i, sec in enumerate(sections, start=1):
        sec = sec.strip()
        if not sec:
            continue
        first_line = sec.splitlines()[0].lstrip("#").strip()
        heading = first_line[:90] if first_line else f"Section {i}"
        if len(sec) <= 2400:
            chunks.append(
                DocumentChunk(
                    source_type=source_type,
                    source_file=rel_path,
                    citation=f"{path.name} — {heading}",
                    title=heading,
                    content=sec,
                    section=heading,
                )
            )
        else:
            paras = sec.split("\n\n")
            buf: list[str] = []
            buf_len = 0
            part_num = 1
            for para in paras:
                if buf and buf_len + len(para) > 2000:
                    chunks.append(
                        DocumentChunk(
                            source_type=source_type,
                            source_file=rel_path,
                            citation=f"{path.name} — {heading} (part {part_num})",
                            title=heading,
                            content="\n\n".join(buf),
                            section=f"{heading} (part {part_num})",
                        )
                    )
                    buf = []
                    buf_len = 0
                    part_num += 1
                buf.append(para)
                buf_len += len(para) + 2
            if buf:
                chunks.append(
                    DocumentChunk(
                        source_type=source_type,
                        source_file=rel_path,
                        citation=f"{path.name} — {heading} (part {part_num})",
                        title=heading,
                        content="\n\n".join(buf),
                        section=f"{heading} (part {part_num})",
                    )
                )
    return chunks


def parse_file(path: Path, sources_dir: Path) -> list[DocumentChunk]:
    rel_path = str(path.relative_to(sources_dir))
    source_type = infer_source_type(Path(rel_path))
    suffix = path.suffix.lower()

    if suffix == ".xml":
        return parse_ecfr_xml(path, rel_path)
    if suffix == ".pdf":
        return parse_pdf(path, rel_path, source_type)
    if suffix in {".txt", ".md", ".html", ".htm"}:
        if path.name.upper() == "MANIFEST.MD":
            return []
        return parse_text_or_html(path, rel_path, source_type)
    return []
