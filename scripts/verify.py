#!/usr/bin/env python3
"""Audit a translation against its source, segment by segment.

This is the part that makes a bilingual deliverable checkable instead of merely
plausible. It compares each translated segment with the source segment it claims
to translate and reports, with the exact segment id, every place where something
that must survive did not survive:

  numbers      every numeric token in the source must appear in the translation
  units        SI/unit symbols stay as symbols, and their count must match
  citations    [12] / (Smith, 2020) must be carried over with identical digits
  crossrefs    Fig. 2 / Table 3 / Eq. (4) stay resolvable and keep their number
  formulas     inline math and $...$ spans are byte-identical
  negation     a negation or a limiting condition in the source cannot vanish
  terms        the locked glossary rendering must be used (via glossary.check)
  coverage     every translatable segment has exactly one translation
  residue      leftover untranslated source text, placeholders, TODO markers
  length       a translation far shorter or longer than the source is suspicious

Usage:
    python verify.py --segments segments.json --translations translations.json \
                     --glossary glossary.json --out verify.json --md verify.md
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from glossary import check as glossary_check  # noqa: E402
from tl_common import (  # noqa: E402
    SKILL_NAME,
    VERSION,
    bracket_citations,
    citation_signature,
    citation_years,
    crossref_canonical,
    formula_signature,
    number_signature,
    read_json,
    write_json,
)

RESIDUE_MARKERS = re.compile(r"\{\{.*?\}\}|TODO|FIXME|\?\?\?|\u3010\u5f85\u8bd1\u3011|\[待译\]|<\s*untranslated")

NEGATION_SOURCE = {
    "not": r"\bnot\b|\bn't\b", "no": r"\bno\b", "never": r"\bnever\b",
    "none": r"\bnone\b|\bnothing\b", "cannot": r"\bcannot\b|\bcan't\b",
    "without": r"\bwithout\b", "neither": r"\bneither\b|\bnor\b",
    "only": r"\bonly\b", "unless": r"\bunless\b",
    "except": r"\bexcept\b|\bexcluding\b",
    "fail": r"\bfail(?:s|ed|ure)?\b",
    "limited": r"\blimited\b|\bconstrain(?:ed|t)\b|\bonly when\b",
    # "unlikely" is deliberately absent: in running prose it often means "instead"
    # ("Unlikely, we aim to ..."), so treating it as a negation produces false alarms.
    "rarely": r"\brarely\b|\bseldom\b",
}
# Words containing 不 that do NOT negate the claim: 不同 (different), 不断, 不少,
# 不但 (not only). They must not be able to satisfy a lost-negation check.
NEGATION_FALSE_FRIENDS = re.compile(r"不同|不断|不少|不但|不久前|不锈钢")
NEGATION_WORDS = re.compile(r"不|无|未|非|没|不能|无法|不会|拒绝|缺乏|不具|不再|并无")
LIMITING_WORDS = re.compile(r"仅|只|除非|除|限制|局限|受限|有限|排除|难以|罕")

STRONG_NEGATION = {"not", "no", "never", "none", "cannot", "without", "neither",
                   "fail", "rarely"}
LIMITING = {"only", "unless", "except", "limited"}

# Unit symbols that are conventionally kept as symbols in Chinese academic prose.
UNIT_SYMBOL_ZH = {
    "%": "%", "‰": "‰", "°C": "°C", "°": "°",
}
UNIT_RE = re.compile(
    r"(?<![\w.])[\d.,]+\s*(k?Da|k?bp|[kMG]?Hz|[kMGT]?eV|[kMG]?Pa|[kMGT]?B|[kMG]?W|"
    r"[kM]?J|k?mol|m?mol|nmol|µmol|[mµn]?L|[mµn]?g|[mµn]?m|ms|µs|ns|[kmµn]?s|min|h|"
    r"mol/L|mM|µM|nM|pM|rpm|dpi|ppi|kcal|cal|dL|kb|Mb|Gb|px|fps|FPS)(?![\w])"
)


def _multiset_diff(source: list[str], target: list[str]) -> tuple[list[str], list[str]]:
    source_count, target_count = Counter(source), Counter(target)
    missing = list((source_count - target_count).elements())
    extra = list((target_count - source_count).elements())
    return missing, extra


def _normalize_number(token: str) -> str:
    token = token.replace(",", "").replace("\u00a0", "")
    token = re.sub(r"(?:st|nd|rd|th)$", "", token)
    return token.rstrip(".").strip()


# A translation is allowed to write "8" where the source spells "eight". The value is
# unchanged, so that digit must not be reported as a number the translator invented.
NUMBER_WORDS = {
    "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6",
    "seven": "7", "eight": "8", "nine": "9", "ten": "10", "eleven": "11",
    "twelve": "12", "thirteen": "13", "fourteen": "14", "fifteen": "15",
    "sixteen": "16", "seventeen": "17", "eighteen": "18", "nineteen": "19",
    "twenty": "20", "thirty": "30", "forty": "40", "fifty": "50", "sixty": "60",
    "seventy": "70", "eighty": "80", "ninety": "90", "hundred": "100",
    "thousand": "1000", "million": "1000000", "billion": "1000000000",
}


def _spelled_numbers(text: str) -> set[str]:
    return {value for word, value in NUMBER_WORDS.items()
            if re.search(rf"\b{word}\b", text, re.I)}


def _numbers(text: str) -> list[str]:
    return [_normalize_number(t) for t in number_signature(text)]


def _units(text: str) -> list[str]:
    return [m.group(1) for m in UNIT_RE.finditer(text)]


def _latin_ratio(text: str) -> float:
    letters = [ch for ch in text if ch.isalpha()]
    if not letters:
        return 0.0
    latin = sum(1 for ch in letters if ch.isascii())
    return latin / len(letters)


def _build_index(segments_doc: dict) -> dict:
    return {s["id"]: s for s in segments_doc.get("segments", [])}


def verify(segments_doc: dict, translations_doc: dict, glossary: dict | None = None) -> dict:
    by_id = _build_index(segments_doc)
    translated = {str(k): str(v) for k, v in (translations_doc.get("translations") or {}).items()}
    issues: list[dict] = []
    per_segment: list[dict] = []

    translatable = [s for s in segments_doc.get("segments", []) if s.get("translate")]
    verbatim = [s for s in segments_doc.get("segments", []) if not s.get("translate")]

    missing = [s["id"] for s in translatable if not translated.get(s["id"], "").strip()]
    unknown = [sid for sid in translated if sid not in by_id]
    duplicates_free = [s for s in translatable if translated.get(s["id"], "").strip()]

    if missing:
        issues.append({
            "check": "coverage_missing", "severity": "blocker",
            "detail": f"{len(missing)} translatable segment(s) have no translation at all",
            "segments": missing[:40],
        })
    if unknown:
        issues.append({
            "check": "coverage_unknown_id", "severity": "blocker",
            "detail": "translation keys that do not exist in segments.json (wrong ids, or a "
                      "translation was invented for a segment that was never segmented)",
            "segments": unknown[:40],
        })

    seen_text: dict[str, str] = {}
    for segment in translatable:
        sid = segment["id"]
        source = segment["text"]
        target = translated.get(sid, "").strip()
        record = {"id": sid, "kind": segment["kind"], "source_chars": len(source),
                  "target_chars": len(target), "flags": []}
        if not target:
            per_segment.append(record)
            continue

        # -- numbers -------------------------------------------------------
        source_numbers = _numbers(source)
        target_numbers = _numbers(target)
        lost, spurious = _multiset_diff(source_numbers, target_numbers)
        spelled = _spelled_numbers(source)
        spurious = [token for token in spurious if token not in spelled]
        if lost or spurious:
            severity = "blocker" if lost else "warning"
            record["flags"].append("number_mismatch")
            issues.append({
                "check": "number_mismatch", "severity": severity, "segment": sid,
                "detail": "numeric tokens do not match the source",
                "missing_in_target": lost[:15], "extra_in_target": spurious[:15],
                "source_excerpt": source[:180],
            })

        # -- units ---------------------------------------------------------
        source_units = _units(source)
        target_units = _units(target)
        lost_units, extra_units = _multiset_diff(source_units, target_units)
        if lost_units:
            record["flags"].append("unit_mismatch")
            issues.append({
                "check": "unit_mismatch", "severity": "blocker", "segment": sid,
                "detail": "measurement units present in the source are missing in the translation",
                "missing_in_target": lost_units[:15], "extra_in_target": extra_units[:10],
            })

        source_years = citation_years(source)  # noqa: F841  (years are covered by the number check)
        source_brackets = bracket_citations(source)
        target_brackets = bracket_citations(target)
        lost_brackets, extra_brackets = _multiset_diff(source_brackets, target_brackets)
        if lost_brackets:
            record["flags"].append("citation_missing")
            issues.append({
                "check": "citation_missing", "severity": "blocker", "segment": sid,
                "detail": "bracketed citation markers were dropped or renumbered",
                "missing_in_target": lost_brackets[:15], "extra_in_target": extra_brackets[:10],
            })
        # Author-year citations are re-rendered as "（Smith 等，2020）". The year is a
        # number and is therefore already guarded by the number check; only the
        # presence of a parenthetical marker is checked here.
        if citation_years(source) and not re.search(r"[（(][^）)]{0,80}\d{4}[a-z]?[）)]", target):
            record["flags"].append("citation_year_missing")
            issues.append({
                "check": "citation_year_missing", "severity": "warning", "segment": sid,
                "detail": "the source has an author-year citation but the translation has no "
                          "parenthetical year; keep the year in parentheses",
            })

        # -- cross references ---------------------------------------------
        source_refs = crossref_canonical(source)
        target_refs = crossref_canonical(target)
        lost_refs, _ = _multiset_diff(source_refs, target_refs)
        if lost_refs:
            record["flags"].append("crossref_missing")
            issues.append({
                "check": "crossref_missing", "severity": "warning", "segment": sid,
                "detail": "a figure/table/equation reference lost its identifier "
                          "(keep the number, translate only the word: Figure 3 -> 图 3)",
                "missing_in_target": lost_refs[:10],
            })

        # -- formulas ------------------------------------------------------
        source_formulas = formula_signature(source)
        if source_formulas:
            lost_formulas = [f for f in source_formulas if f not in target]
            if lost_formulas:
                record["flags"].append("formula_changed")
                issues.append({
                    "check": "formula_changed", "severity": "blocker", "segment": sid,
                    "detail": "inline math was altered; formulas are copied byte for byte",
                    "missing_in_target": lost_formulas[:10],
                })

        # -- negation ------------------------------------------------------
        # A negation and a limiting condition are different promises and are checked
        # separately: "does not require" needs 不/无/未, while "only / limited by"
        # needs 仅/只/限制. Requiring the same word set for both would let a
        # translation that kept 限制 but dropped 不 slip through.
        source_negations = [name for name, pattern in NEGATION_SOURCE.items()
                            if re.search(pattern, source, re.I)]
        cleaned_target = NEGATION_FALSE_FRIENDS.sub("", target)
        lost_kinds = []
        if STRONG_NEGATION & set(source_negations) and not NEGATION_WORDS.search(cleaned_target):
            lost_kinds.append("negation")
        if LIMITING & set(source_negations) and not (
            LIMITING_WORDS.search(cleaned_target) or NEGATION_WORDS.search(cleaned_target)
        ):
            lost_kinds.append("limitation")
        if lost_kinds:
            record["flags"].append("negation_lost")
            issues.append({
                "check": "negation_lost", "severity": "blocker", "segment": sid,
                "detail": "the sentence is negative or limiting in the source but reads as "
                          f"plain positive in the translation (lost: {', '.join(lost_kinds)})",
                "source_markers": source_negations,
                "source_excerpt": source[:200],
            })

        # -- residue and untranslated source -------------------------------
        if RESIDUE_MARKERS.search(target):
            record["flags"].append("placeholder_residue")
            issues.append({
                "check": "placeholder_residue", "severity": "blocker", "segment": sid,
                "detail": "the translation still contains a placeholder or a TODO marker",
            })

        latin_ratio = _latin_ratio(target)
        if segment["words"] >= 12 and latin_ratio > 0.75:
            record["flags"].append("untranslated")
            issues.append({
                "check": "untranslated", "severity": "blocker", "segment": sid,
                "detail": f"{latin_ratio:.0%} of the letters in the translation are Latin: the "
                          "segment was copied rather than translated",
                "target_excerpt": target[:180],
            })

        # -- length --------------------------------------------------------
        if len(source) >= 200:
            ratio = len(target) / max(1, len(source))
            if ratio < 0.25 or ratio > 1.6:
                record["flags"].append("length_ratio")
                issues.append({
                    "check": "length_ratio", "severity": "warning", "segment": sid,
                    "detail": f"translation length ratio {ratio:.2f} (chars) is outside 0.25-1.60; "
                              "possible omission or added explanation",
                    "ratio": round(ratio, 3),
                })

        if target in seen_text and len(target) > 40:
            record["flags"].append("duplicate_target")
            issues.append({
                "check": "duplicate_target", "severity": "blocker", "segment": sid,
                "detail": f"identical translation also used for {seen_text[target]}: one of the "
                          "two segments was never really translated",
                "other_segment": seen_text[target],
            })
        seen_text.setdefault(target, sid)
        per_segment.append(record)

    # -- verbatim blocks that the translator must not have touched ---------
    for segment in verbatim:
        sid = segment["id"]
        supplied = translated.get(sid)
        if supplied is not None and supplied.strip() and supplied.strip() != segment["text"].strip():
            issues.append({
                "check": "verbatim_altered", "severity": "blocker", "segment": sid,
                "detail": f"a `{segment['kind']}` block was translated or edited but must stay "
                          "verbatim (reference list, numeric table body, figure label)",
            })

    # -- glossary enforcement ---------------------------------------------
    glossary_report = None
    if glossary and glossary.get("terms"):
        glossary_report = glossary_check(glossary, segments_doc, translations_doc)
        for issue in glossary_report["issues"]:
            issues.append({**issue, "check": "glossary_" + issue["check"]})

    blockers = [i for i in issues if i["severity"] == "blocker"]
    warnings = [i for i in issues if i["severity"] == "warning"]
    total_segments = len(translatable)
    clean = sum(1 for record in per_segment if not record["flags"])
    report = {
        "skill": SKILL_NAME,
        "tool": "verify.py",
        "version": VERSION,
        "status": "pass" if not blockers else "fail",
        "case_id": segments_doc.get("case_id"),
        "stats": {
            "segments_translatable": total_segments,
            "segments_translated": len(duplicates_free),
            "segments_clean": clean,
            "blockers": len(blockers),
            "warnings": len(warnings),
            "coverage": round(len(duplicates_free) / total_segments, 4) if total_segments else 0.0,
            "segment_pass_rate": round(clean / total_segments, 4) if total_segments else 0.0,
            "terminology_consistency": (
                glossary_report["stats"]["terminology_consistency"] if glossary_report else None
            ),
            "numbers_checked": sum(len(_numbers(s["text"])) for s in translatable),
            "citations_checked": sum(len(citation_signature(s["text"])) for s in translatable),
        },
        "per_segment": per_segment,
        "issues": issues,
        "glossary": glossary_report,
        "next_actions": _next_actions(blockers, missing),
    }
    return report


def _next_actions(blockers: list[dict], missing: list[str]) -> list[str]:
    if not blockers and not missing:
        return ["no blocking defect found; review the warning list before delivery"]
    actions = []
    by_check = Counter(issue["check"] for issue in blockers)
    ordered = by_check.most_common()
    advice = {
        "coverage_missing": "translate the remaining segments; do not deliver a partial file as if complete",
        "coverage_unknown_id": "rename orphan translations to real segment ids",
        "number_mismatch": "re-read the source sentence and restore every number exactly",
        "unit_mismatch": "keep unit symbols as symbols and restore the missing measurement",
        "citation_missing": "put the citation marker back where it belongs",
        "negation_lost": "the source negates or limits the statement; restore 不/未/仅/除非",
        "formula_changed": "copy the formula span byte for byte",
        "untranslated": "this segment was not translated",
        "placeholder_residue": "remove the placeholder and write the real text",
        "duplicate_target": "one of these two segments was never translated",
        "verbatim_altered": "restore the verbatim block exactly as segmented",
        "glossary_term_missing": "use the locked Chinese rendering for every occurrence of the term",
        "glossary_term_variant": "replace the banned variant with the locked rendering",
        "glossary_term_unlocked": "fill a Chinese rendering for this term before delivering",
    }
    for check, count in ordered:
        actions.append(f"{count}x {check}: {advice.get(check, 'fix and re-run verify.py')}")
    return actions


def to_markdown(report: dict, checklist_only: bool = False) -> str:
    stats = report["stats"]
    lines = ["# 译文核验报告 / Translation verification", ""]
    lines.append(f"- 状态 status: **{report['status']}**")
    lines.append(f"- 段落覆盖 coverage: {stats['segments_translated']}/{stats['segments_translatable']}"
                 f" ({stats['coverage']:.1%})")
    lines.append(f"- 通过段落 clean segments: {stats['segments_clean']} ({stats['segment_pass_rate']:.1%})")
    lines.append(f"- 阻断项 blockers: {stats['blockers']} · 警告 warnings: {stats['warnings']}")
    if stats.get("terminology_consistency") is not None:
        lines.append(f"- 术语一致率 terminology consistency: {stats['terminology_consistency']:.1%}")
    lines.append("")

    if report["issues"]:
        lines.append("## 需要处理 / Issues")
        lines.append("")
        lines.append("| # | 段落 | 检查项 | 级别 | 说明 |")
        lines.append("|---|---|---|---|---|")
        for index, issue in enumerate(report["issues"], start=1):
            segment_id = issue.get("segment") or ",".join(issue.get("segments", [])[:4]) or "—"
            detail = str(issue.get("detail", "")).replace("|", "/")
            lines.append(f"| {index} | {segment_id} | {issue['check']} | {issue['severity']} | {detail[:160]} |")
        lines.append("")

    if report.get("next_actions"):
        lines.append("## 下一步 / Next actions")
        lines.append("")
        for action in report["next_actions"]:
            lines.append(f"- {action}")
        lines.append("")

    if not checklist_only:
        lines.append("## 逐段通过情况 / Per-segment result")
        lines.append("")
        lines.append("| 段落 | 类型 | 原文长度 | 译文长度 | 结论 |")
        lines.append("|---|---|---|---|---|")
        for record in report["per_segment"]:
            verdict = "通过" if not record["flags"] else "、".join(record["flags"])
            lines.append(f"| {record['id']} | {record['kind']} | {record['source_chars']} "
                         f"| {record['target_chars']} | {verdict} |")
        lines.append("")

    lines.append("## 人工确认清单 / Needs a human")
    lines.append("")
    lines.append("- 术语在语境中是否恰当（脚本只能保证一致，不能保证译名正确）")
    lines.append("- 长难句的指代对象是否与原文一致")
    lines.append("- 图注与正文的因果关系是否被保留")
    lines.append("- 表格数值未翻译是否有意为之")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a translation against its source.")
    parser.add_argument("--segments", type=Path, required=True)
    parser.add_argument("--translations", type=Path, required=True)
    parser.add_argument("--glossary", type=Path, default=None)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--md", type=Path, default=None)
    parser.add_argument("--allow-partial", action="store_true",
                        help="treat missing segments as a warning instead of a blocker")
    args = parser.parse_args()

    if not args.segments.is_file():
        sys.stderr.write(f"segments file not found: {args.segments}\n")
        return 3
    if not args.translations.is_file():
        sys.stderr.write(f"translations file not found: {args.translations}\n")
        return 3

    segments_doc = read_json(args.segments)
    translations_doc = read_json(args.translations)
    glossary = read_json(args.glossary) if args.glossary and args.glossary.is_file() else None

    report = verify(segments_doc, translations_doc, glossary)
    if args.allow_partial:
        for issue in report["issues"]:
            if issue["check"] == "coverage_missing":
                issue["severity"] = "warning"
        blockers = [i for i in report["issues"] if i["severity"] == "blocker"]
        report["stats"]["blockers"] = len(blockers)
        report["stats"]["warnings"] = sum(1 for i in report["issues"] if i["severity"] == "warning")
        report["status"] = "pass" if not blockers else "fail"

    write_json(args.out, report)
    if args.md:
        args.md.parent.mkdir(parents=True, exist_ok=True)
        args.md.write_text(to_markdown(report), encoding="utf-8")

    print(f"status={report['status']} coverage={report['stats']['coverage']} "
          f"clean={report['stats']['segments_clean']}/{report['stats']['segments_translatable']} "
          f"blockers={report['stats']['blockers']} warnings={report['stats']['warnings']} out={args.out}")
    return 0 if report["status"] == "pass" else 6


if __name__ == "__main__":
    raise SystemExit(main())
