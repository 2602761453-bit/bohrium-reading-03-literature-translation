#!/usr/bin/env python3
"""Build, freeze and enforce a terminology table.

The table is the contract between the segmentation pass and the translation pass.
`extract` harvests candidates with evidence, `lock` freezes them (and refuses to
proceed on a table that cannot be enforced), and `check` proves in the translation
that every locked term really was used, everywhere, with one agreed Chinese name.

Usage:
    python glossary.py extract --segments segments.json --out terms.candidates.json
    python glossary.py lock    --glossary terms.json --out glossary.json
    python glossary.py check   --glossary glossary.json --segments segments.json \
                               --translations translations.json --out glossary_check.json
    python glossary.py table   --glossary glossary.json --md terminology.md
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tl_common import (  # noqa: E402
    SKILL_NAME,
    VERSION,
    normalize_lang,
    read_json,
    write_json,
)

# ---------------------------------------------------------------------------
# Candidate harvesting
# ---------------------------------------------------------------------------

ACRONYM = re.compile(r"(?<![\w\-])[A-Z][A-Za-z]*[A-Z][A-Za-z0-9\-]*(?![\w\-])")
ACRONYM_PAIR = re.compile(
    r"([A-Z][A-Za-z0-9\-]*(?:\s+[A-Za-z0-9\-]+){0,5})\s*\(\s*([A-Z][A-Za-z0-9\-]{1,12})\s*\)"
)
DOMAIN_SUFFIX = re.compile(
    r"(?<![\w\-])([a-z][a-z\-]{2,}(?:ion|ity|ness|ism|esis|osis|asis|ase|ome|ics|ance"
    r"|ence|ment|ture|graphy|metry|lysis|phagy|cyte|blast|troph|genic|pathy|emia|uria))"
    r"(?![\w\-])",
    re.I,
)
HYPHEN_TERM = re.compile(r"(?<![\w\-])([a-z][a-z]{2,}(?:-[a-z][a-z]{2,}){1,3})(?![\w\-])")
HYPHEN_PHRASE = re.compile(
    r"(?<![\w\-])((?:[a-z][a-z]{2,}-){1,3}[a-z][a-z]{2,}(?:\s+[a-z][a-z]{2,}){0,2})(?![\w\-])"
)
CAP_PHRASE = re.compile(r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3})\b")
GREEK_OR_SYMBOL_TERM = re.compile(r"(?<![\w])([A-Za-z]+[-\s]?(?:α|β|γ|δ|κ|λ|μ|σ|τ|ω))(?![\w])")

STOP_CAP_PHRASES = {
    "in this", "for example", "on the", "in the", "of the", "figure", "table",
    "however", "moreover", "furthermore", "therefore", "in contrast", "as well",
    "we also", "we use", "we show", "this paper", "our model", "for instance",
    "in order", "due to", "with respect", "for all", "as a", "in addition",
}
STOPWORDS = {
    "the", "a", "an", "of", "and", "or", "to", "in", "on", "for", "with", "by",
    "as", "at", "from", "that", "this", "these", "those", "is", "are", "was",
    "were", "be", "been", "it", "its", "we", "our", "they", "their", "not",
}


def _context(text: str, needle: str, width: int = 60) -> str:
    position = text.lower().find(needle.lower())
    if position < 0:
        return text[: width * 2]
    start = max(0, position - width)
    end = min(len(text), position + len(needle) + width)
    return ("…" if start else "") + text[start:end].replace("\n", " ") + ("…" if end < len(text) else "")


def harvest(segments_doc: dict, extra_terms: dict | None = None,
            min_count: int = 2, max_terms: int = 300) -> dict:
    counts: Counter[str] = Counter()
    first_seen: dict[str, str] = {}
    contexts: dict[str, str] = {}
    evidence: dict[str, set[str]] = defaultdict(set)

    def register(term: str, segment: dict, why: str) -> None:
        term = term.strip().strip(".,;:")
        if len(term) < 3 or term.lower() in STOPWORDS:
            return
        if term.lower() in STOP_CAP_PHRASES:
            return
        counts[term] += 1
        first_seen.setdefault(term, segment["id"])
        contexts.setdefault(term, _context(segment["text"], term))
        evidence[term].add(why)

    segments = [s for s in segments_doc.get("segments", []) if s.get("translate")]
    for segment in segments:
        text = segment["text"]
        for match in ACRONYM_PAIR.finditer(text):
            expansion, acronym = match.group(1).strip(), match.group(2).strip()
            register(acronym, segment, "acronym_definition")
            register(expansion, segment, "acronym_definition")
        for match in ACRONYM.finditer(text):
            token = match.group(0)
            if sum(1 for ch in token if ch.isupper()) >= 2 and len(token) <= 12:
                register(token, segment, "acronym")
        for match in DOMAIN_SUFFIX.finditer(text):
            register(match.group(1).lower(), segment, "domain_suffix")
        for match in HYPHEN_TERM.finditer(text):
            register(match.group(1).lower(), segment, "compound")
        for match in HYPHEN_PHRASE.finditer(text):
            phrase = match.group(1).strip().lower()
            if phrase.split()[-1] in STOPWORDS or len(phrase) > 48:
                continue
            register(phrase, segment, "compound_phrase")
        for match in CAP_PHRASE.finditer(text):
            phrase = match.group(1)
            if phrase.split()[0].lower() in STOPWORDS:
                continue
            register(phrase, segment, "capitalised_phrase")
        for match in GREEK_OR_SYMBOL_TERM.finditer(text):
            register(match.group(1), segment, "symbol_name")

    supplied = {str(k): v for k, v in (extra_terms or {}).items()}
    for term, value in supplied.items():
        register(term, {"id": "case.json", "text": term}, "case_supplied")
        for variant in _as_list(value):
            if variant and variant != term:
                counts.setdefault(variant, 1)

    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0].lower()))
    candidates = []
    for term, count in ranked[:max_terms]:
        if count < min_count and term not in supplied:
            continue
        candidates.append({
            "en": term,
            "count": count,
            "first_at": first_seen.get(term),
            "why": sorted(evidence.get(term, {"case_supplied"})),
            "source_variants": _source_variants(term, supplied),
            "zh": supplied.get(term, "") or "",
            "zh_variants": [],
            "context": contexts.get(term, ""),
        })

    return {
        "skill": SKILL_NAME,
        "tool": "glossary.py extract",
        "version": VERSION,
        "status": "success" if candidates else "empty",
        "locked": False,
        "stats": {
            "candidates": len(candidates),
            "from_case_json": len(supplied),
            "translatable_segments": len(segments),
        },
        "notes": [
            "`zh` is intentionally blank: the translator fills one Chinese name per "
            "term, then `glossary.py lock` freezes the table.",
            "Terms with why=case_supplied are authoritative: they came from case.json "
            "and must not be overridden.",
            "`source_variants` lists accepted spellings seen in the source; they all "
            "collapse to the single locked Chinese name.",
        ],
        "terms": candidates,
    }


def _as_list(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, tuple)):
        return [str(item) for item in value]
    if isinstance(value, dict):
        return [str(v) for v in value.values() if isinstance(v, str)]
    return []


def _source_variants(term: str, supplied: dict) -> list[str]:
    variants: list[str] = []
    for canonical, value in supplied.items():
        if canonical.lower() != term.lower():
            continue
        for variant in _as_list(value):
            if variant and variant != term:
                variants.append(variant)
    return variants


# ---------------------------------------------------------------------------
# Freeze
# ---------------------------------------------------------------------------


def lock(glossary: dict, require_zh: bool = True) -> tuple[dict, list[str]]:
    errors: list[str] = []
    terms = glossary.get("terms") or []
    if not terms:
        errors.append("no terms: nothing to lock, the table would not constrain anything")

    kept, seen = [], {}
    for index, term in enumerate(terms):
        en = str(term.get("en") or "").strip()
        zh = str(term.get("zh") or "").strip()
        if not en:
            errors.append(f"term #{index} has no `en`")
            continue
        key = en.lower()
        if key in seen:
            errors.append(f"duplicate term `{en}` (also #{seen[key]})")
            continue
        seen[key] = index
        if require_zh and not zh:
            errors.append(f"term `{en}` has no `zh`; fill one Chinese name before locking")
        variants = [str(v).strip() for v in (term.get("source_variants") or []) if str(v).strip()]
        zh_variants = [str(v).strip() for v in (term.get("zh_variants") or []) if str(v).strip()]
        if zh in zh_variants:
            zh_variants = [v for v in zh_variants if v != zh]
        kept.append({
            "en": en,
            "zh": zh,
            "source_variants": variants,
            "zh_variants": zh_variants,
            "first_at": term.get("first_at"),
            "authoritative": "case_supplied" in (term.get("why") or []),
        })

    if require_zh:
        collisions: dict[str, list[str]] = defaultdict(list)
        for term in kept:
            if term["zh"]:
                collisions[term["zh"]].append(term["en"])
        for zh, ens in collisions.items():
            if len(ens) > 1:
                errors.append(
                    f"one Chinese name `{zh}` was assigned to several terms: {', '.join(ens)}; "
                    "a single rendering for distinct terms destroys the mapping"
                )

    locked = dict(glossary)
    locked["terms"] = kept
    locked["locked"] = not errors
    locked["status"] = "locked" if not errors else "rejected"
    locked["stats"] = dict(glossary.get("stats") or {})
    locked["stats"].update({"terms": len(kept), "errors": len(errors)})
    return locked, errors


# ---------------------------------------------------------------------------
# Enforce
# ---------------------------------------------------------------------------


def _zh_present(text: str, zh: str) -> bool:
    if not zh:
        return False
    return zh in text


def check(glossary: dict, segments_doc: dict, translations: dict) -> dict:
    """Prove the locked table was actually applied, term by term, segment by segment."""
    by_id = {s["id"]: s for s in segments_doc.get("segments", [])}
    zh_text = {k: str(v) for k, v in (translations.get("translations") or {}).items()}
    terms = glossary.get("terms") or []
    issues: list[dict] = []
    per_term: list[dict] = []

    for term in terms:
        en = term["en"]
        zh = term.get("zh") or ""
        variants = term.get("source_variants") or []
        zh_variants = term.get("zh_variants") or []
        pattern = re.compile(
            r"(?<![\w\-])(?:" + "|".join(re.escape(v) for v in [en] + variants) + r")(?![\w\-])"
        ) if (en or variants) else None
        expected_segments = []
        missing = []
        for segment_id, segment in by_id.items():
            if not segment.get("translate"):
                continue
            if pattern and pattern.search(segment["text"]):
                expected_segments.append(segment_id)
                if not _zh_present(zh_text.get(segment_id, ""), zh):
                    missing.append(segment_id)
        forbidden = []
        for segment_id, text in zh_text.items():
            for variant in zh_variants:
                if variant and variant in text and variant != zh:
                    forbidden.append({"segment": segment_id, "variant": variant})
        coverage = (
            round(1.0 - len(missing) / len(expected_segments), 4) if expected_segments else None
        )
        per_term.append({
            "en": en, "zh": zh,
            "source_segments": len(expected_segments),
            "translated_with_term": len(expected_segments) - len(missing),
            "coverage": coverage,
            "missing_segments": missing[:20],
            "forbidden_variant_hits": forbidden[:20],
        })
        if zh and missing:
            issues.append({
                "check": "term_missing",
                "severity": "blocker" if len(missing) > max(1, 0.3 * len(expected_segments)) else "warning",
                "term": en,
                "expected_zh": zh,
                "segments": missing[:20],
                "detail": (
                    f"`{en}` appears in {len(expected_segments)} source segment(s) but the locked "
                    f"rendering `{zh}` is absent from {len(missing)} of them; either the term was "
                    "paraphrased away or a second rendering crept in"
                ),
            })
        if forbidden:
            issues.append({
                "check": "term_variant",
                "severity": "blocker",
                "term": en,
                "expected_zh": zh,
                "detail": f"a banned variant of `{en}` was used instead of `{zh}`",
                "hits": forbidden[:20],
            })
        if not zh:
            issues.append({
                "check": "term_unlocked",
                "severity": "blocker",
                "term": en,
                "detail": "term has no locked Chinese rendering, so consistency cannot be verified",
            })

    covered = [p for p in per_term if p["coverage"] is not None]
    consistency = round(sum(p["coverage"] for p in covered) / len(covered), 4) if covered else None
    return {
        "skill": SKILL_NAME,
        "tool": "glossary.py check",
        "version": VERSION,
        "status": "pass" if not any(i["severity"] == "blocker" for i in issues) else "fail",
        "locked": bool(glossary.get("locked")),
        "stats": {
            "terms": len(terms),
            "terms_with_coverage": len(covered),
            "blockers": sum(1 for i in issues if i["severity"] == "blocker"),
            "warnings": sum(1 for i in issues if i["severity"] == "warning"),
            "terminology_consistency": consistency,
        },
        "per_term": per_term,
        "issues": issues,
    }


def to_table(glossary: dict) -> str:
    lines = ["| English | 中文 | 原文变体 | 禁止译法 | 首现 |", "|---|---|---|---|---|"]
    for term in glossary.get("terms") or []:
        lines.append(
            "| {en} | {zh} | {sv} | {zv} | {fa} |".format(
                en=term.get("en", ""), zh=term.get("zh", "") or "—",
                sv=", ".join(term.get("source_variants") or []) or "—",
                zv=", ".join(term.get("zh_variants") or []) or "—",
                fa=term.get("first_at") or "—",
            )
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Terminology table for consistent translation.")
    parser.add_argument("command", choices=["extract", "lock", "check", "table"])
    parser.add_argument("--segments", type=Path)
    parser.add_argument("--glossary", type=Path)
    parser.add_argument("--translations", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--md", type=Path)
    parser.add_argument("--case-terms", type=Path, help="case.json to pull terminology from")
    parser.add_argument("--min-count", type=int, default=2)
    parser.add_argument("--max-terms", type=int, default=300)
    parser.add_argument("--allow-untranslated", action="store_true",
                        help="lock a table even if some terms have no Chinese name")
    args = parser.parse_args()

    if args.command == "extract":
        if not args.segments or not args.segments.is_file():
            sys.stderr.write("--segments is required for extract\n")
            return 3
        segments_doc = read_json(args.segments)
        extra = {}
        if args.case_terms and args.case_terms.is_file():
            case = read_json(args.case_terms)
            for key in ("terminology", "glossary", "terms", "term_table", "domain_terms"):
                value = case.get(key)
                if isinstance(value, dict):
                    extra = {str(k): v for k, v in value.items()}
                    break
                if isinstance(value, list):
                    extra = {str(v): [] for v in value}
                    break
        result = harvest(segments_doc, extra, args.min_count, args.max_terms)
        out = args.out or Path("terms.candidates.json")
        write_json(out, result)
        print(f"status={result['status']} candidates={result['stats']['candidates']} out={out}")
        return 0

    if args.command == "lock":
        if not args.glossary or not args.glossary.is_file():
            sys.stderr.write("--glossary is required for lock\n")
            return 3
        glossary = read_json(args.glossary)
        locked, errors = lock(glossary, require_zh=not args.allow_untranslated)
        out = args.out or args.glossary
        write_json(out, locked)
        for error in errors:
            sys.stderr.write(f"error: {error}\n")
        print(f"status={locked['status']} terms={locked['stats'].get('terms', 0)} "
              f"errors={len(errors)} out={out}")
        return 0 if not errors else 5

    if args.command == "check":
        for name, path in (("--glossary", args.glossary), ("--segments", args.segments),
                           ("--translations", args.translations)):
            if not path or not path.is_file():
                sys.stderr.write(f"{name} is required for check\n")
                return 3
        report = check(read_json(args.glossary), read_json(args.segments), read_json(args.translations))
        out = args.out or Path("glossary_check.json")
        write_json(out, report)
        print(f"status={report['status']} terms={report['stats']['terms']} "
              f"consistency={report['stats']['terminology_consistency']} "
              f"blockers={report['stats']['blockers']} out={out}")
        return 0 if report["status"] == "pass" else 6

    # table
    if not args.glossary or not args.glossary.is_file():
        sys.stderr.write("--glossary is required for table\n")
        return 3
    glossary = read_json(args.glossary)
    text = to_table(glossary)
    out = args.md or Path("terminology.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"terms={len(glossary.get('terms') or [])} out={out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
