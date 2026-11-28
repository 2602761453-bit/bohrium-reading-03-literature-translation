#!/usr/bin/env python3
"""Segment a paper into translation units with stable IDs and preserved spans.

Reads a PDF, plain text, Markdown or LaTeX file (or a case.json that points at
one) and writes `segments.json`: one record per translatable paragraph, with a
stable id, the page/column evidence it came from, the heading it belongs to, and
the spans that must survive translation unchanged (citations, numbers, units,
cross-references, inline formulas).

The segmenter never translates anything. It is deterministic: the same input
bytes always produce the same ids, which is what makes the bilingual output and
the verification report comparable across runs.

Usage:
    python segment.py --input paper.pdf --out work/segments.json
    python segment.py --case-json /input/case.json --out work/segments.json
    python segment.py --input paper.pdf --out work/segments.json --md work/source.md
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tl_common import (  # noqa: E402
    CONT_NEXT,
    CONT_PREV,
    SKILL_NAME,
    VERSION,
    clean_text,
    citation_signature,
    crossref_canonical,
    dehyphenate,
    extract_protected,
    formula_signature,
    is_sentence_end,
    number_signature,
    resolve_case,
    sha256_file,
    sha256_text,
    write_json,
)

# ---------------------------------------------------------------------------
# Layout tuning (fractions of page width/height so it scales with page size)
# ---------------------------------------------------------------------------
HEADER_BAND = 0.075
FOOTER_BAND = 0.925
GUTTER_SEARCH = (0.18, 0.82)
MIN_GUTTER = 0.020
GUTTER_COVER_RATIO = 0.40
MAX_COLUMNS = 3
MIN_BODY_CHARS = 40          # below this a page counts as having no usable text layer
EQUATION_SYMBOL_RATIO = 0.45  # share of non-alphanumeric chars that marks display math
MAX_SEGMENT_CHARS = 2600      # a longer paragraph is split so one request stays affordable

HEADING_WORDS = re.compile(
    r"^(?:abstract|introduction|background|related work|method(?:s|ology)?|approach"
    r"|experiments?|results?|evaluation|discussion|conclusions?|concluding remarks"
    r"|limitations?|future work|references|bibliography|acknowledge?ments?"
    r"|supplementary material|appendix(?:es)?)\b",
    re.I,
)
CAPTION_START = re.compile(
    r"^(?:Figure|Fig\.?|Table|Tab\.?|Algorithm|Alg\.?|Listing|Scheme|Chart)\s*"
    r"(?:\d+|[IVX]+)[.:\u2014\u2013\-]\s+\S",
    re.I,
)
TABLE_CAPTION = re.compile(r"^(?:Table|Tab\.?)\s*(?:\d+|[IVX]+)[.:\u2014\u2013\-]?\s", re.I)
NUMBERED_HEADING = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+(\S.*)$")
REFERENCE_HEADING = re.compile(r"^(?:references|bibliography|literature cited)$", re.I)


def _norm(value: float, total: float) -> float:
    return round(max(0.0, min(1.0, value / total)), 4)


# ---------------------------------------------------------------------------
# PDF front-end: recover reading order, then turn blocks into paragraphs
# ---------------------------------------------------------------------------


def _page_blocks(page) -> list[dict]:
    width, height = page.rect.width, page.rect.height
    blocks: list[dict] = []
    for raw in page.get_text("dict")["blocks"]:
        if raw.get("type") != 0:
            continue
        lines = []
        sizes = []
        for line in raw["lines"]:
            text = "".join(span["text"] for span in line["spans"])
            if text.strip():
                lines.append(text)
                sizes.extend(span["size"] for span in line["spans"] if span["text"].strip())
        text = "\n".join(lines).strip()
        if not text:
            continue
        x0, y0, x1, y1 = raw["bbox"]
        blocks.append(
            {
                "text": text,
                "bbox": (x0, y0, x1, y1),
                "norm": [_norm(x0, width), _norm(y0, height), _norm(x1, width), _norm(y1, height)],
                "size": round(max(sizes), 1) if sizes else 0.0,
            }
        )
    return blocks


def _centre_x(block: dict) -> float:
    return (block["bbox"][0] + block["bbox"][2]) / 2


def _find_gutter(blocks: list[dict], width: float) -> float | None:
    if len(blocks) < 6:
        return None
    bins = int(width)
    cover = [0] * bins
    for block in blocks:
        x0 = max(0, min(bins - 1, int(block["bbox"][0])))
        x1 = max(0, min(bins, int(block["bbox"][2])))
        for x in range(x0, x1):
            cover[x] += 1
    peak = max(cover) if cover else 0
    if peak < 3:
        return None
    limit = max(1, int(peak * GUTTER_COVER_RATIO))
    lo, hi = int(GUTTER_SEARCH[0] * width), int(GUTTER_SEARCH[1] * width)
    best, run_start = None, None
    for x in range(lo, min(hi, bins)):
        if cover[x] <= limit:
            if run_start is None:
                run_start = x
            if best is None or (x - run_start) > (best[1] - best[0]):
                best = (run_start, x)
        else:
            run_start = None
    if best is None or best[1] - best[0] < MIN_GUTTER * width:
        return None
    gutter = (best[0] + best[1]) / 2
    left = sum(1 for b in blocks if _centre_x(b) < gutter)
    right = sum(1 for b in blocks if _centre_x(b) >= gutter)
    if left < 3 or right < 3:
        return None
    return gutter


def _detect_gutters(blocks: list[dict], width: float, depth: int = 0) -> list[float]:
    if depth > 1 or len(blocks) < 8:
        return []
    gutter = _find_gutter(blocks, width)
    if gutter is None:
        return []
    left = [b for b in blocks if _centre_x(b) < gutter]
    right = [b for b in blocks if _centre_x(b) >= gutter]
    nested = _detect_gutters(left, width, depth + 1) + _detect_gutters(right, width, depth + 1)
    return sorted([gutter] + nested)[: MAX_COLUMNS - 1]


def _order_page(blocks: list[dict], width: float) -> tuple[list[dict], int]:
    gutters = _detect_gutters(blocks, width)
    for block in blocks:
        crosses = any(block["bbox"][0] < g < block["bbox"][2] for g in gutters)
        block["column"] = -1 if crosses else sum(1 for g in gutters if _centre_x(block) > g)
    ordered, run = [], []
    for block in sorted(blocks, key=lambda b: (b["bbox"][1], b["bbox"][0])):
        if block["column"] < 0:
            ordered.extend(sorted(run, key=lambda b: (b["column"], b["bbox"][1], b["bbox"][0])))
            run = []
            ordered.append(block)
        else:
            run.append(block)
    ordered.extend(sorted(run, key=lambda b: (b["column"], b["bbox"][1], b["bbox"][0])))
    return ordered, max(1, len(gutters) + 1)


def _is_furniture(text: str, counts: dict[str, int]) -> bool:
    """Running headers, page numbers and journal furniture repeat on many pages."""
    stripped = text.strip()
    if not stripped:
        return True
    if re.fullmatch(r"[\divxlcIVXLC\.\-\u2013\u2014|/ ]{1,12}", stripped):
        return True                                        # bare page number
    if re.fullmatch(r"(?:page\s*)?\d+\s*(?:of|/)\s*\d+", stripped, re.I):
        return True
    if counts.get(_furniture_key(stripped), 0) >= 3:
        return True                                        # same text on 3+ pages
    if re.search(r"\b(?:arXiv|bioRxiv|medRxiv|preprint|doi|https?://|©|copyright|all rights reserved)\b", stripped, re.I) and len(stripped) < 140:
        return True
    return False


def _furniture_key(text: str) -> str:
    return re.sub(r"\d+", "#", text.lower()).strip()[:90]


def read_pdf(path: Path) -> tuple[list[dict], dict]:
    try:
        import pymupdf  # noqa: F401
    except ImportError:
        try:
            import fitz as pymupdf  # type: ignore
        except ImportError:
            raise SystemExit("segment.py needs PyMuPDF for PDF input: python -m pip install pymupdf")

    document = pymupdf.open(path)
    pages: list[dict] = []
    raw_blocks: list[dict] = []
    warnings: list[str] = []
    uncertainty: list[str] = []
    text_pages = 0

    for pno, page in enumerate(document, start=1):
        width, height = page.rect.width, page.rect.height
        blocks = _page_blocks(page)
        body = [b for b in blocks if HEADER_BAND < b["norm"][1] and b["norm"][3] < FOOTER_BAND + 0.05]
        body_chars = sum(len(b["text"]) for b in body)
        if body_chars < MIN_BODY_CHARS:
            leftovers = page.get_text().strip()
            pages.append({"page": pno, "columns": 0, "body_blocks": 0,
                          "text_chars": len(leftovers), "note": "no usable text layer"})
            warnings.append(
                f"page {pno}: only {len(leftovers)} characters extracted; treated as a scanned "
                "or image-only page and skipped (OCR is out of scope)"
            )
            uncertainty.append(f"page {pno}: content not covered; no OCR fallback")
            continue
        text_pages += 1
        ordered, columns = _order_page(body, width)
        pages.append({"page": pno, "columns": columns, "body_blocks": len(ordered),
                      "furniture_blocks": len(blocks) - len(body), "text_chars": body_chars})
        for block in ordered:
            raw_blocks.append({"page": pno, "column": block["column"], "text": block["text"],
                               "bbox": block["norm"], "size": block.get("size", 0.0)})

    meta = {
        "pages": len(pages),
        "text_pages": text_pages,
        "page_detail": pages,
        "warnings": warnings,
        "uncertainty": uncertainty,
        "columns_max": max((p["columns"] for p in pages), default=0),
    }
    document.close()
    if text_pages == 0:
        meta["status"] = "no_text_layer"
    return raw_blocks, meta


# ---------------------------------------------------------------------------
# Text / Markdown / LaTeX front-end
# ---------------------------------------------------------------------------


def read_text_file(path: Path) -> tuple[list[dict], dict]:
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    suffix = path.suffix.lower()
    blocks: list[dict] = []
    kind = "latex" if suffix == ".tex" else ("markdown" if suffix in (".md", ".markdown") else "text")
    if kind == "latex":
        raw = re.sub(r"(?m)^\s*%.*$", "", raw)          # comments
        chunks = re.split(r"\n\s*\n", raw)
        for chunk in chunks:
            text = chunk.strip()
            if text:
                blocks.append({"page": 1, "column": 0, "text": text, "bbox": None, "kind_hint": "markdown"})
    else:
        chunks = re.split(r"\n\s*\n", raw)
        for chunk in chunks:
            text = chunk.strip()
            if text:
                blocks.append({"page": 1, "column": 0, "text": text, "bbox": None, "kind_hint": "markdown"})
    meta = {"pages": 1, "text_pages": 1, "page_detail": [{"page": 1, "columns": 1,
                                                          "body_blocks": len(blocks),
                                                          "text_chars": len(raw)}],
            "warnings": [], "uncertainty": [], "columns_max": 1, "status": "success",
            "input_kind": kind}
    return blocks, meta


# ---------------------------------------------------------------------------
# Block -> paragraph segmentation
# ---------------------------------------------------------------------------


MATH_SYMBOLS = set("=+×·⋅−-∥Σ∏√≤≥<>^_{}[]|°θαβγδκλμσ ταβ".replace(" ", ""))
MATH_TOKEN = re.compile(r"[=∥·⋅×−^_∑∏√≤≥]")


def _is_math_block(text: str) -> bool:
    """A display formula rather than a sentence.

    PDF extraction turns a matrix or an equation into a block of symbols with almost
    no English words. Counting symbols alone is not enough (digits and variable names
    dilute the ratio), so a block with fewer than three real words and at least two
    mathematical operators is treated as a formula and kept verbatim.
    """
    stripped = text.strip()
    real_words = re.findall(r"[A-Za-z]{4,}", stripped)
    sentence_words = [word for word in real_words
                      if word.lower() not in
                      {"theta", "cdot", "times", "left", "right", "frac", "sqrt"}]
    operators = len(MATH_TOKEN.findall(stripped)) + stripped.count("= ")
    return len(sentence_words) < 3 and operators >= 2


def _block_kind(text: str) -> str:
    stripped = text.strip()
    if not stripped:
        return "blank"
    if re.match(r"^```|^\s*#{1,6}\s|^\\section\{|^\\subsection\{|^\\paragraph\{", stripped):
        return "heading"
    if re.match(r"^\\begin\{(?:equation|align|eqnarray|displaymath|gather)", stripped):
        return "equation"
    if CAPTION_START.match(stripped):
        return "caption"
    if HEADING_WORDS.match(stripped) and len(stripped) < 90 and not is_sentence_end(stripped):
        return "heading"
    if NUMBERED_HEADING.match(stripped) and len(stripped) < 120:
        head, tail = NUMBERED_HEADING.match(stripped).groups()
        if len(tail.split()) <= 12 and not re.search(r"[。.!?]\s", tail):
            return "heading"
    if _is_math_block(stripped):
        return "equation"
    non_alnum = sum(1 for ch in stripped if not ch.isalnum() and not ch.isspace())
    if len(stripped) > 3 and non_alnum / len(stripped) > EQUATION_SYMBOL_RATIO:
        return "equation"
    return "paragraph"


def _heading_level(text: str) -> int:
    stripped = text.strip()
    markdown = re.match(r"^(#{1,6})\s", stripped)
    if markdown:
        return len(markdown.group(1))
    if re.match(r"^\\section\*?\{", stripped):
        return 1
    if re.match(r"^\\subsection\*?\{", stripped):
        return 2
    numbered = NUMBERED_HEADING.match(stripped)
    if numbered:
        return numbered.group(1).count(".") + 1
    return 1


def _heading_label(text: str) -> str:
    stripped = re.sub(r"^#{1,6}\s*", "", text.strip())
    stripped = re.sub(r"^\\(?:sub)*section\*?\{([^}]*)\}.*$", r"\1", stripped)
    stripped = re.sub(r"\s+", " ", stripped).strip()
    return stripped[:110]


def _join_blocks(left: str, right: str) -> str:
    if not left:
        return right
    if left.endswith("-") and right[:1].islower():
        return left[:-1] + right
    return left.rstrip() + " " + right.lstrip()


MIN_CONTINUATION_CHARS = 80   # short blocks are titles/authors, not cut paragraphs


def _should_merge(prev_text: str, next_text: str, prev_kind: str, next_kind: str) -> bool:
    """Cross-page and cross-column continuation: a paragraph cut by layout."""
    if prev_kind not in ("paragraph", "caption") or next_kind != "paragraph":
        return False
    tail = prev_text.rstrip()
    if len(tail) < MIN_CONTINUATION_CHARS:
        return False          # a title, an author line or a label: never a cut paragraph
    if is_sentence_end(tail):
        return False
    return bool(CONT_PREV.search(tail) or CONT_NEXT.match(next_text.strip()) or tail.endswith("-"))


BOILERPLATE = re.compile(
    r"permission|all rights reserved|copyright|©|hereby grants|licensed under|"
    r"under the terms of|reproduce the (?:tables|figures)|preprint\.?$|"
    r"scholarly works|journalistic|"
    r"^\s*arXiv:\d|^\s*bioRxiv\b|\[\s*cs\.[A-Z]{2}\s*\]|"
    r"^\s*(?:doi|https?://|www\.)",
    re.I,
)


def _front_matter_map(blocks: list[dict], enabled: bool, max_blocks: int = 24) -> dict[int, str]:
    """Classify the page-1 title/bylines that sit before the first heading.

    The title is the leading block with the largest type size among non-boilerplate
    blocks; anything else in that band is a byline, affiliation or watermark and is
    never translated (names, emails, licences and identifiers stay verbatim).
    """
    if not enabled:
        return {}
    candidates: list[int] = []
    for index, block in enumerate(blocks):
        text = dehyphenate(clean_text(block["text"]))
        if not text:
            continue
        if block["page"] != 1 or len(candidates) >= max_blocks:
            break
        kind = block.get("kind_hint") or _block_kind(block["text"])
        if kind == "heading":
            break
        candidates.append(index)
    if not candidates:
        return {}

    mapping: dict[int, str] = {}
    for index in candidates:
        text = dehyphenate(clean_text(blocks[index]["text"]))
        if BOILERPLATE.search(text):
            mapping[index] = "boilerplate"

    eligible = [i for i in candidates if i not in mapping]
    if not eligible:
        return mapping

    sizes = {i: blocks[i].get("size", 0.0) for i in eligible}
    body_sizes = sorted(b.get("size", 0.0) for b in blocks if b.get("size"))
    median = body_sizes[len(body_sizes) // 2] if body_sizes else 0.0
    best = max(eligible, key=lambda i: sizes[i])

    for index in eligible:
        if index == best and (median == 0.0 or sizes[index] >= median * 1.15):
            mapping[index] = "title"
        else:
            mapping[index] = "front_matter"
    return mapping


TABLE_CELL = re.compile(r"[A-Za-z][A-Za-z\-]{2,}|\d+(?:\.\d+)?")
REFERENCE_ENTRY = re.compile(r"^\s*(?:\[\s*\d+\s*\]|\d+\.\s+|\[[A-Z][A-Za-z\-']+)")


def _mark_figure_labels(segments: list[dict], min_run: int = 3) -> None:
    """Flag clusters of very short blocks as text baked into a figure.

    Axis ticks, legends and the word-level annotations inside attention plots are
    extracted as a run of one-word blocks. They are part of the image, so they are
    kept verbatim instead of being machine-translated word by word.
    """
    run: list[int] = []

    def close() -> None:
        if len(run) >= min_run:
            for position in run:
                segments[position]["kind"] = "figure_text"
                segments[position]["translate"] = False
                segments[position]["verbatim_reason"] = "short block inside a figure label cluster"
        run.clear()

    for i, segment in enumerate(segments):
        short = (
            segment["kind"] in ("paragraph", "reference")
            and segment["words"] <= 3
            and segment["chars"] <= 32
            and not is_sentence_end(segment["text"])
        )
        if short:
            run.append(i)
            continue
        if segment["kind"] == "heading":
            continue          # a heading between labels does not end the cluster
        close()
    close()


def _mark_equation_fragments(segments: list[dict], max_words: int = 6) -> None:
    """A short wordless block wedged between equations is part of the equation.

    Multi-line matrices and equations are split by the PDF text layer into several
    blocks ("where Rd", "Θ,m)⊺Rd"). They carry no prose, so translating them only
    produces nonsense; they are kept verbatim next to the display math they belong to.
    """
    for i, segment in enumerate(segments):
        if segment["kind"] != "paragraph" or segment["translate"] is False:
            continue
        if segment["words"] > max_words or is_sentence_end(segment["text"]):
            continue
        neighbours = [segments[j]["kind"] for j in (i - 1, i + 1)
                      if 0 <= j < len(segments)]
        if "equation" in neighbours:
            segment["kind"] = "equation"
            segment["translate"] = False
            segment["verbatim_reason"] = "formula fragment between display equations"


def _mark_table_rows(segments: list[dict], near: int = 4, window: int = 12) -> None:
    """Flag table bodies so their cells are kept verbatim instead of 'translated'.

    Two rules, because table blocks arrive in two shapes:
      * a body of numbers: short, number-dense, anywhere in the caption's window;
      * a header row: column labels only, so almost no numbers, but every token is
        short and the block has no sentence punctuation — this must also be close to
        the caption, otherwise an ordinary short paragraph would qualify.
    Translating cell text silently rewrites numbers and headers, so table bodies stay
    as they are; the caption is what carries the meaning.
    """
    caption_positions = [
        i for i, s in enumerate(segments)
        if s["kind"] == "caption" and TABLE_CAPTION.match(s["text"])
    ]
    if not caption_positions:
        return

    for i, segment in enumerate(segments):
        if segment["kind"] != "paragraph":
            continue
        distance = min(abs(i - c) for c in caption_positions)
        if distance > window:
            continue

        tokens = TABLE_CELL.findall(segment["text"])
        if len(tokens) < 6:
            continue
        numeric = sum(1 for t in tokens if re.fullmatch(r"\d+(?:\.\d+)?", t))
        number_dense = len(tokens) <= 120 and numeric / len(tokens) >= 0.35

        words = segment["text"].split()
        short_share = (
            sum(1 for w in words if len(w) <= 6) / len(words) if words else 0.0
        )
        header_row = (
            distance <= near
            and len(words) <= 50
            and short_share >= 0.65
            and not is_sentence_end(segment["text"])
        )

        if number_dense or header_row:
            segment["kind"] = "table_row"
            segment["translate"] = False
            segment["verbatim_reason"] = (
                "numeric table body near a Table caption" if number_dense
                else "table header row near a Table caption"
            )



def build_segments(blocks: list[dict], *, translate_refs: bool = True,
                   front_matter: bool = False) -> tuple[list[dict], list[dict]]:
    segments: list[dict] = []
    excluded: list[dict] = []
    counts: dict[str, int] = {}
    for block in blocks:
        key = _furniture_key(dehyphenate(clean_text(block["text"])))
        counts[key] = counts.get(key, 0) + 1

    front = _front_matter_map(blocks, front_matter)
    section = ""
    section_level = 0
    in_references = False
    pending: dict | None = None

    def flush() -> None:
        nonlocal pending
        if pending is None:
            return
        pending["text"] = re.sub(r"\s{2,}", " ", pending["text"]).strip()
        if pending["text"]:
            segments.append(pending)
        pending = None

    for order, block in enumerate(blocks, start=1):
        index = order - 1
        raw_text = block["text"]
        if _is_furniture(raw_text, counts):
            excluded.append({"page": block["page"], "role": "furniture",
                             "text": raw_text.strip()[:200]})
            continue

        text = dehyphenate(clean_text(raw_text))
        if not text:
            continue
        kind = block.get("kind_hint") or _block_kind(raw_text)

        # Inside the bibliography: a line without a leading [n] is either the tail of
        # the previous entry or a heading that ends the bibliography (an appendix).
        if in_references and kind == "paragraph":
            if REFERENCE_ENTRY.match(text):
                kind = "reference"
            else:
                previous = segments[-1] if segments else None
                if previous and previous["kind"] == "reference" and not is_sentence_end(previous["text"]):
                    previous["text"] = _join_blocks(previous["text"], text)
                    previous["page_end"] = block["page"]
                    continue
                if len(text) < 90 and text[:1].isupper() and not is_sentence_end(text):
                    in_references = False
                    kind = "heading"
                else:
                    kind = "reference"

        if kind == "heading":
            flush()
            label = _heading_label(text)
            section = label
            section_level = _heading_level(text)
            in_references = bool(REFERENCE_HEADING.match(section))
            segments.append({
                "id": None, "kind": "heading", "section": section,
                "section_level": section_level, "page_start": block["page"],
                # Store the label without Markdown/LaTeX heading syntax: assemble.py
                # re-adds the structure, and the translator should see plain text.
                "page_end": block["page"], "text": label, "translate": not in_references,
            })
            continue

        # Page-1 title/byline band, decided up front by type size.
        role = front.get(index)
        if role == "boilerplate":
            excluded.append({"page": block["page"], "role": "boilerplate", "text": text[:200]})
            continue
        if role in ("title", "front_matter"):
            flush()
            segments.append({
                "id": None, "kind": role, "section": "", "section_level": 0,
                "page_start": block["page"], "page_end": block["page"],
                "text": text, "translate": role == "title",
            })
            continue

        candidate = {
            "id": None, "kind": kind, "section": section, "section_level": section_level,
            "page_start": block["page"], "page_end": block["page"], "text": text,
            "translate": translate_refs if kind == "reference" else kind != "equation",
        }

        if kind == "reference":
            flush()
            segments.append(candidate)
            continue

        if pending is not None and _should_merge(pending["text"], text, pending["kind"], kind):
            pending["text"] = _join_blocks(pending["text"], text)
            pending["page_end"] = block["page"]
            continue

        flush()
        pending = candidate

    flush()

    # Split over-long paragraphs so a single translation request stays bounded.
    expanded: list[dict] = []
    for segment in segments:
        if len(segment["text"]) <= MAX_SEGMENT_CHARS:
            expanded.append(segment)
            continue
        pieces = _split_long(segment["text"], MAX_SEGMENT_CHARS)
        for index, piece in enumerate(pieces, start=1):
            clone = dict(segment)
            clone["text"] = piece
            clone["part"] = index
            clone["parts"] = len(pieces)
            expanded.append(clone)

    # A block that cleaned down to nothing must not become a numbered segment: it
    # would show up in the bilingual file as an empty paragraph.
    expanded = [segment for segment in expanded if segment["text"].strip()]

    for index, segment in enumerate(expanded):
        segment["id"] = f"p{index:03d}"
        segment["order"] = index
        segment["chars"] = len(segment["text"])
        segment["words"] = len(segment["text"].split())
        segment["protected"] = extract_protected(segment["text"])
        segment["shift"] = {
            "numbers": number_signature(segment["text"]),
            "formulas": formula_signature(segment["text"]),
            "citations": citation_signature(segment["text"]),
            "crossrefs": crossref_canonical(segment["text"]),
        }
        segment.pop("kind_hint", None)

    _mark_table_rows(expanded)
    _mark_figure_labels(expanded)
    _mark_equation_fragments(expanded)

    # Mark continuation edges so the translator is told to carry context across them.
    for index, segment in enumerate(expanded):
        prev_segment = expanded[index - 1] if index > 0 else None
        segment["continues_prev"] = bool(
            prev_segment
            and prev_segment["kind"] == "paragraph"
            and segment["kind"] == "paragraph"
            and not is_sentence_end(prev_segment["text"])
        )
        segment["continues_next"] = bool(
            index + 1 < len(expanded)
            and segment["kind"] == "paragraph"
            and not is_sentence_end(segment["text"])
        )
    return expanded, excluded


def _split_long(text: str, limit: int) -> list[str]:
    sentences = re.split(r"(?<=[.!?。！？])\s+", text)
    pieces, current = [], ""
    for sentence in sentences:
        if current and len(current) + len(sentence) + 1 > limit:
            pieces.append(current.strip())
            current = sentence
        else:
            current = (current + " " + sentence).strip()
    if current.strip():
        pieces.append(current.strip())
    return pieces or [text[:limit]]


def make_batches(segments: list[dict], batch_chars: int = 3200) -> list[list[str]]:
    """Group translatable segments into bounded batches for one model request each."""
    batches: list[list[str]] = []
    current: list[str] = []
    size = 0
    for segment in segments:
        if not segment["translate"]:
            continue
        length = len(segment["text"])
        if current and size + length > batch_chars:
            batches.append(current)
            current, size = [], 0
        current.append(segment["id"])
        size += length
    if current:
        batches.append(current)
    return batches


def to_markdown(payload: dict) -> str:
    lines = ["# Source segments", ""]
    lines.append(f"status: `{payload['status']}` / segments: {len(payload['segments'])} / "
                 f"pages: {payload['source']['pages']}")
    lines.append("")
    for segment in payload["segments"]:
        tag = "" if segment["translate"] else " _(kept verbatim)_"
        where = f"p.{segment['page_start']}" if segment["page_start"] == segment["page_end"] \
            else f"pp.{segment['page_start']}-{segment['page_end']}"
        cont = ""
        if segment.get("continues_prev"):
            cont += " [continues from previous]"
        if segment.get("continues_next"):
            cont += " [continues in next]"
        lines.append(f"### [{segment['id']}] {segment['kind']} | section "
                     f"{segment['section']} | {where}{cont}{tag}")
        lines.append(segment["text"])
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Segment a paper into translation units.")
    parser.add_argument("--input", type=Path, default=None)
    parser.add_argument("--case-json", type=Path, default=None)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--md", type=Path, default=None)
    parser.add_argument("--translate-references", action="store_true",
                        help="translate the reference list too (default: keep verbatim)")
    parser.add_argument("--max-chars", type=int, default=MAX_SEGMENT_CHARS)
    parser.add_argument("--batch-chars", type=int, default=3200)
    args = parser.parse_args()

    case_view = {"case_id": None, "notes": [], "warnings": []}
    input_path = args.input
    source_text = None
    notes: list[str] = []
    if args.case_json:
        case_view = resolve_case(args.case_json)
        if input_path is None and case_view["source_path"]:
            input_path = Path(case_view["source_path"])
        source_text = case_view["source_text"]
        notes.extend(case_view.get("notes") or [])

    warnings: list[str] = []
    uncertainty: list[str] = []

    if input_path is not None and Path(input_path).is_file():
        path = Path(input_path)
        suffix = path.suffix.lower()
        try:
            if suffix == ".pdf":
                blocks, meta = read_pdf(path)
            else:
                blocks, meta = read_text_file(path)
        except SystemExit as error:
            warnings.append(str(error))
            blocks, meta = [], {"pages": 0, "text_pages": 0, "page_detail": [],
                                "warnings": [str(error)], "uncertainty": [],
                                "columns_max": 0, "status": "unreadable"}
        source_info = {
            "kind": "pdf" if suffix == ".pdf" else (meta.get("input_kind") or "text"),
            "path": str(path),
            "name": path.name,
            "sha256": sha256_file(path),
            "bytes": path.stat().st_size,
            "pages": meta.get("pages", 0),
        }
    elif source_text:
        blocks = [{"page": 1, "column": 0, "text": chunk.strip(), "bbox": None,
                   "kind_hint": None}
                  for chunk in re.split(r"\n\s*\n", source_text) if chunk.strip()]
        meta = {"pages": 1, "text_pages": 1,
                "page_detail": [{"page": 1, "columns": 1, "body_blocks": len(blocks),
                                 "text_chars": len(source_text)}],
                "warnings": [], "uncertainty": [], "columns_max": 1, "status": "success",
                "input_kind": "text"}
        source_info = {"kind": "text", "path": None,
                       "name": (case_view.get("case_id") or "case") + ".text",
                       "sha256": sha256_text(source_text), "bytes": len(source_text.encode()),
                       "pages": 1}
        notes.append("source arrived as inline text in case.json, not as a file")
    else:
        payload = {
            "skill": SKILL_NAME, "tool": "segment.py", "version": VERSION,
            "case_id": case_view.get("case_id"), "status": "no_input",
            "status_reason": "no source file and no inline text found; "
                             "pass --input or --case-json pointing at real material",
            "source": {"kind": None, "path": None, "pages": 0, "bytes": 0, "sha256": None},
            "segments": [], "batches": [], "excluded": [],
            "warnings": warnings, "notes": notes,
            "uncertainty": ["nothing to translate"],
        }
        write_json(args.out, payload)
        print(f"status=no_input segments=0 out={args.out}")
        return 3

    segments, excluded = build_segments(
        blocks,
        translate_refs=args.translate_references,
        front_matter=(source_info["kind"] == "pdf"),
    )
    warnings.extend(meta.get("warnings") or [])
    uncertainty.extend(meta.get("uncertainty") or [])

    order_status = meta.get("status")
    if order_status in ("no_text_layer", "unreadable"):
        status = order_status
        reason = "no usable text layer; this skill never invents text and does not OCR"
    elif not segments:
        status = "empty"
        reason = "text layer present but no paragraph survived segmentation"
    elif warnings:
        status = "partial"
        reason = "some pages or blocks were skipped; see warnings"
    else:
        status = "success"
        reason = ""

    translatable = [s for s in segments if s["translate"]]
    payload = {
        "skill": SKILL_NAME,
        "tool": "segment.py",
        "version": VERSION,
        "case_id": case_view.get("case_id"),
        "status": status,
        "status_reason": reason,
        "source": source_info,
        "target_language": case_view.get("target_language", "zh"),
        "source_language": case_view.get("source_language"),
        "layout": {
            "header_band": HEADER_BAND, "footer_band": FOOTER_BAND,
            "max_columns": MAX_COLUMNS, "columns_max": meta.get("columns_max", 0),
            "page_detail": meta.get("page_detail", []),
        },
        "stats": {
            "segments": len(segments),
            "translatable": len(translatable),
            "verbatim": len(segments) - len(translatable),
            "chars": sum(s["chars"] for s in segments),
            "words": sum(s["words"] for s in segments),
            "headings": sum(1 for s in segments if s["kind"] == "heading"),
            "captions": sum(1 for s in segments if s["kind"] == "caption"),
            "references": sum(1 for s in segments if s["kind"] == "reference"),
            "equations": sum(1 for s in segments if s["kind"] == "equation"),
            "cross_page_merges": sum(1 for s in segments if s["page_end"] > s["page_start"]),
            "continuations": sum(1 for s in segments if s.get("continues_prev")),
        },
        "batches": make_batches(segments, args.batch_chars),
        "segments": segments,
        "excluded": excluded,
        "warnings": warnings,
        "notes": notes,
        "uncertainty": uncertainty,
    }

    write_json(args.out, payload)
    if args.md:
        args.md.parent.mkdir(parents=True, exist_ok=True)
        args.md.write_text(to_markdown(payload), encoding="utf-8")

    print(f"status={status} segments={len(segments)} translatable={len(translatable)} "
          f"batches={len(payload['batches'])} chars={payload['stats']['chars']} out={args.out}")
    return 0 if status in ("success", "partial") else 4


if __name__ == "__main__":
    raise SystemExit(main())
