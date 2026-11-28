#!/usr/bin/env python3
"""Split a paper into translation batches and merge the answers back.

`split` writes one small JSON file per batch. Each batch carries the segments it
owns plus the context a translator needs to keep the prose continuous: the tail of
the previous segment and the head of the next one, the section heading, and an
explicit continuation flag. That is what stops a long paper from being translated
as a pile of unrelated sentences.

`merge` reads the batch answers back into one `translations.json`, in document
order, and refuses ids that do not exist so a misplaced answer cannot silently
overwrite another paragraph.

Batch answer format (what a translator model must write for each batch):
    {"batch": 3, "translations": {"p041": "……", "p042": "……"}}

Usage:
    python translate_io.py split --segments segments.json --outdir work/batches
    python translate_io.py merge --batches work/batches --out work/translations.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tl_common import SKILL_NAME, VERSION, read_json, write_json  # noqa: E402

CONTEXT_CHARS = 320

BATCH_INSTRUCTIONS = [
    "Translate every segment in `segments` into the target language.",
    "Return ONLY one JSON object: {\"batch\": <n>, \"translations\": {\"<id>\": \"<text>\"}}.",
    "Keep every number, unit symbol, citation marker ([12], (Smith, 2020)), cross-reference "
    "(Fig. 1, Table 2, Eq. (3)) and inline formula byte-identical to the source.",
    "Never drop a negation or a limiting condition (not/only/unless/except/cannot).",
    "Use the locked rendering from `glossary` for every glossary term; never invent a second name.",
    "`continues_prev`/`continues_next` mean the paragraph is cut by a page or column break: "
    "read `prev_context`/`next_context` and continue the sentence in the same voice.",
    "Do not add explanations, notes or translator comments inside the translation.",
]

GLOSSARY_SLICE_HINT = 24   # glossary terms put in front of each batch


def _tail(text: str, size: int = CONTEXT_CHARS) -> str:
    text = text.strip()
    return text[-size:] if len(text) > size else text


def _head(text: str, size: int = CONTEXT_CHARS) -> str:
    text = text.strip()
    return text[:size] if len(text) > size else text


def split(segments_doc: dict, outdir: Path, max_chars: int) -> dict:
    segments = segments_doc.get("segments", [])
    glossary = segments_doc.get("glossary") or []
    by_id = {s["id"]: s for s in segments}
    order = [s["id"] for s in segments]

    batches: list[list[dict]] = []
    current: list[dict] = []
    size = 0

    for segment in segments:
        if not segment.get("translate"):
            continue
        length = len(segment["text"])
        if current and size + length > max_chars:
            batches.append(current)
            current, size = [], 0
        current.append(segment)
        size += length
    if current:
        batches.append(current)

    outdir.mkdir(parents=True, exist_ok=True)
    written = []
    for number, batch in enumerate(batches, start=1):
        payload_segments = []
        used_terms: set[str] = set()
        for segment in batch:
            position = order.index(segment["id"])
            prev_segment = by_id.get(order[position - 1]) if position > 0 else None
            next_segment = by_id.get(order[position + 1]) if position + 1 < len(order) else None
            payload_segments.append({
                "id": segment["id"],
                "kind": segment["kind"],
                "section": segment.get("section") or "",
                "pages": [segment["page_start"], segment["page_end"]],
                "continues_prev": bool(segment.get("continues_prev")),
                "continues_next": bool(segment.get("continues_next")),
                "prev_context": _tail(prev_segment["text"]) if segment.get("continues_prev") and prev_segment else "",
                "next_context": _head(next_segment["text"]) if segment.get("continues_next") and next_segment else "",
                "must_survive": (segment.get("shift") or {}),
                "text": segment["text"],
            })
            for term in glossary:
                if term.get("en") and term["en"].lower() in segment["text"].lower():
                    used_terms.add(term["en"])

        payload = {
            "skill": SKILL_NAME, "tool": "translate_io.py split", "version": VERSION,
            "batch": number,
            "total_batches": len(batches),
            "target_language": segments_doc.get("target_language") or "zh",
            "instructions": BATCH_INSTRUCTIONS,
            "glossary": [
                {"en": t["en"], "zh": t.get("zh"), "zh_variants_forbidden": t.get("zh_variants") or []}
                for t in glossary
                if t.get("en") in used_terms
            ][:GLOSSARY_SLICE_HINT],
            "segments": payload_segments,
        }
        path = outdir / f"batch_{number:02d}.json"
        write_json(path, payload)
        written.append({"batch": number, "file": str(path), "segments": len(batch),
                        "chars": sum(len(s["text"]) for s in batch)})

    index = {
        "skill": SKILL_NAME, "tool": "translate_io.py split", "version": VERSION,
        "status": "success" if written else "empty",
        "case_id": segments_doc.get("case_id"),
        "target_language": segments_doc.get("target_language") or "zh",
        "total_batches": len(written),
        "total_segments": sum(item["segments"] for item in written),
        "total_chars": sum(item["chars"] for item in written),
        "outdir": str(outdir),
        "answer_path_naming": "write batch_NN.answer.json next to batch_NN.json, or any "
                              "*.json with a top-level `translations` map",
        "batches": written,
    }
    write_json(outdir / "index.json", index)
    return index


def merge(batches_dir: Path, out: Path, segments_path: Path | None) -> dict:
    segments_doc = read_json(segments_path) if segments_path and segments_path.is_file() else None
    valid_ids = None
    if segments_doc:
        valid_ids = {s["id"] for s in segments_doc.get("segments", [])}

    translations: dict[str, str] = {}
    conflicts: list[str] = []
    unknown: list[str] = []
    sources: list[dict] = []

    candidate_files = sorted(batches_dir.glob("*.json"))
    for path in candidate_files:
        if path.name == "index.json":
            continue
        try:
            payload = read_json(path)
        except Exception as error:
            sources.append({"file": path.name, "status": f"unreadable: {error}"})
            continue
        answers = payload.get("translations")
        if not isinstance(answers, dict):
            continue
        accepted = 0
        for key, value in answers.items():
            sid = str(key).strip()
            text = str(value or "").strip()
            if not text:
                continue
            if valid_ids is not None and sid not in valid_ids:
                unknown.append(sid)
                continue
            if sid in translations and translations[sid] != text:
                conflicts.append(sid)
                continue
            translations[sid] = text
            accepted += 1
        sources.append({"file": path.name, "status": "ok", "accepted": accepted})

    result = {
        "skill": SKILL_NAME, "tool": "translate_io.py merge", "version": VERSION,
        "status": "success" if translations else "empty",
        "case_id": (segments_doc or {}).get("case_id"),
        "target_language": (segments_doc or {}).get("target_language") or "zh",
        "stats": {
            "segments_translated": len(translations),
            "sources_read": len(sources),
            "conflicting_ids": len(set(conflicts)),
            "unknown_ids": len(set(unknown)),
        },
        "sources": sources,
        "conflicting_ids": sorted(set(conflicts))[:40],
        "unknown_ids": sorted(set(unknown))[:40],
        "translations": translations,
    }
    write_json(out, result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Split into batches / merge translations.")
    parser.add_argument("command", choices=["split", "merge"])
    parser.add_argument("--segments", type=Path)
    parser.add_argument("--glossary", type=Path, default=None)
    parser.add_argument("--outdir", type=Path)
    parser.add_argument("--batches", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--batch-chars", type=int, default=3200)
    args = parser.parse_args()

    if args.command == "split":
        if not args.segments or not args.segments.is_file():
            sys.stderr.write("--segments is required for split\n")
            return 3
        if not args.outdir:
            sys.stderr.write("--outdir is required for split\n")
            return 3
        segments_doc = read_json(args.segments)
        if args.glossary and args.glossary.is_file():
            segments_doc["glossary"] = (read_json(args.glossary) or {}).get("terms") or []
        index = split(segments_doc, args.outdir, args.batch_chars)
        print(f"status={index['status']} batches={index['total_batches']} "
              f"segments={index['total_segments']} chars={index['total_chars']} outdir={args.outdir}")
        return 0 if index["status"] == "success" else 4

    if not args.batches or not args.batches.is_dir():
        sys.stderr.write("--batches directory is required for merge\n")
        return 3
    out = args.out or (args.batches / "translations.json")
    result = merge(args.batches, out, args.segments)
    print(f"status={result['status']} translated={result['stats']['segments_translated']} "
          f"conflicts={result['stats']['conflicting_ids']} unknown={result['stats']['unknown_ids']} out={out}")
    return 0 if result["status"] == "success" else 4


if __name__ == "__main__":
    raise SystemExit(main())
