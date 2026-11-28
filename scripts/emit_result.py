#!/usr/bin/env python3
"""Write result.json that satisfies whatever output_contract the case declares.

The platform hands over `case.json`; the keys it wants back are NOT fixed across
cases. This script never hardcodes one schema. It reads `output_contract`, matches
each requested key against the artifacts this skill produces, and reports honestly
which keys it could fill from real work and which ones it could not.

Every run also writes the platform's universal fields: case_id, status,
status_reason, sources, uncertainty, change_records and deliverables.

Usage:
    python emit_result.py --case-json /input/case.json --workdir work/ --out result.json
    python emit_result.py ... --strict     # fail if a contract key stays unfilled
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tl_common import (  # noqa: E402
    SKILL_NAME,
    VERSION,
    read_json,
    resolve_case,
    sha256_text,
    write_json,
)

# Aliases are matched by normalised key name (lowercase, non-alphanumerics removed).
# Order matters: earlier aliases win for the same artifact.
CONTRACT_ALIASES: dict[str, tuple[str, ...]] = {
    "bilingual": (
        "bilingual", "bilingualtext", "bilingualoutput", "bilingualalignment",
        "alignment", "parallel", "paralleltext", "sidebyside", "alignedtext",
        "aligned", "paragraphs", "paragraphalignment", "bilingualparagraphs",
        "sourceandtranslation", "interleaved", "对比", "双语", "双语对照",
    ),
    "translation": (
        "translation", "translatedtext", "translated", "targettext", "zh",
        "chinese", "output", "result", "译文", "translationtext", "fulltranslation",
    ),
    "terminology": (
        "terminology", "glossary", "terms", "termtable", "terminologytable",
        "termbase", "术语", "术语表",
    ),
    "evidence": (
        "evidence", "evidencemap", "segments", "sources", "sourcemap",
        "locators", "provenance", "quotes", "citations", "依据", "证据",
    ),
    "verification": (
        "verification", "verify", "checks", "checklist", "issues", "quality",
        "audit", "selfcheck", "reviewchecklist", "核验", "检查",
    ),
    "uncertainty": (
        "uncertainty", "uncertainties", "unresolved", "needsreview",
        "manualreview", "limitations", "notes", "note", "remarks", "caveats",
        "humanreview", "caveat", "风险", "不确定", "待确认",
    ),
    "changes": (
        "changes", "changerecords", "changelog", "decisions", "log",
        "运行记录", "变更记录",
    ),
    "status": ("status", "runstatus", "状态"),
    "metadata": (
        "meta", "metadata", "info", "document", "docinfo", "sourceinfo",
        "paper", "文献信息",
    ),
    "captions": ("captions", "figures", "tables", "figurecaptions", "tablecaptions"),
    "statistics": ("statistics", "stats", "metrics", "numbers", "counts"),
}


def _norm_key(key: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", str(key).lower())


def _load(path: Path | None):
    if path and Path(path).is_file():
        try:
            return read_json(path)
        except Exception:
            return None
    return None


ARTIFACT_FALLBACKS: dict[str, tuple[str, ...]] = {
    "segments.json": ("segments.json", "segment.json", "seg_md.json", "seg_scanned.json"),
    "translations.json": ("translations.json", "translation.json", "merged.json"),
    "glossary.json": ("glossary.json", "terms.json"),
    "verify.json": ("verify.json", "verification.json", "checks.json"),
    "glossary_check.json": ("glossary_check.json",),
    "assembly.json": ("assembly.json",),
    "bilingual.md": ("bilingual.md", "bilingual_alignment.md"),
    "translation.md": ("translation.md", "target_text.md"),
    "terminology.md": ("terminology.md", "glossary.md"),
    "verify.md": ("verify.md", "verification.md"),
}


def _artifact_index(workdir: Path) -> dict[str, Path]:
    """Artifacts may sit in the work directory, its `out/` subdirectory, or use a
    different file name; resolve the canonical name for every artifact we need."""
    found: dict[str, Path] = {}
    for directory in (workdir, workdir / "out", workdir / "output"):
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*")):
            if path.is_file():
                found.setdefault(path.name, path)
    index: dict[str, Path] = dict(found)
    for canonical, candidates in ARTIFACT_FALLBACKS.items():
        if canonical in index:
            continue
        for candidate in candidates:
            if candidate in found:
                index[canonical] = found[candidate]
                break
    return index


def _match_artifact(key: str, index: dict[str, Path]) -> str | None:
    normalised = _norm_key(key)
    for artifact, aliases in CONTRACT_ALIASES.items():
        if normalised in aliases or any(alias in normalised for alias in aliases):
            return artifact
    return None


def _bilingual_record(segments_doc: dict, translations: dict) -> list[dict]:
    out = []
    for segment in segments_doc.get("segments", []):
        target = translations.get(segment["id"], "")
        out.append({
            "id": segment["id"],
            "kind": segment["kind"],
            "section": segment.get("section") or "",
            "page_start": segment["page_start"],
            "page_end": segment["page_end"],
            "translated": bool(str(target).strip()),
            "source": segment["text"],
            "target": str(target),
            "locator": f"{segment['id']} · §{segment.get('section') or '-'} · "
                       f"p.{segment['page_start']}"
                       + (f"-{segment['page_end']}" if segment["page_end"] != segment["page_start"] else ""),
        })
    return out


def _evidence_record(segments_doc: dict, translate_report: dict | None) -> list[dict]:
    out = []
    for segment in segments_doc.get("segments", []):
        protected = segment.get("protected") or {}
        out.append({
            "id": segment["id"],
            "kind": segment["kind"],
            "section": segment.get("section") or "",
            "pages": [segment["page_start"], segment["page_end"]],
            "verbatim": not segment.get("translate", True),
            "source_sha256": sha256_text(segment["text"]),
            "must_survive": {
                "numbers": (segment.get("shift") or {}).get("numbers", [])[:12],
                "citations": (segment.get("shift") or {}).get("citations", [])[:12],
                "crossrefs": (segment.get("shift") or {}).get("crossrefs", [])[:8],
                "formulas": (segment.get("shift") or {}).get("formulas", [])[:8],
            },
            "protected_counts": {name: len(values) for name, values in protected.items() if values},
        })
    return out


def _uncertainties(segments_doc: dict | None, verify_report: dict | None) -> list[str]:
    items = list((segments_doc or {}).get("uncertainty") or [])
    if (verify_report or {}).get("status") == "fail":
        items.append("译文未通过全部自动核验，涉及段落需人工复核后才能作为定稿")
    if verify_report:
        items.append("术语一致性由脚本保证，译名是否最贴合领域习惯仍需人工判断")
    return sorted({item for item in items if item})


def build_result(case_view: dict, workdir: Path, artifacts: dict) -> tuple[dict, dict]:
    segments_doc = _load(artifacts.get("segments.json"))
    translations_doc = _load(artifacts.get("translations.json")) or {}
    glossary = _load(artifacts.get("glossary.json"))
    verify_report = _load(artifacts.get("verify.json"))
    glossary_check = _load(artifacts.get("glossary_check.json"))
    assembly = _load(artifacts.get("assembly.json"))

    translations = {str(k): str(v) for k, v in (translations_doc.get("translations") or {}).items()}
    contract = case_view.get("output_contract") or {}

    if segments_doc is None:
        status, reason = "failed", "segmentation produced no segments.json; nothing was translated"
    elif not translations:
        status, reason = "partial", "segmentation succeeded but no translation was written"
    elif verify_report and verify_report.get("status") == "fail":
        status = "partial"
        reason = (f"{verify_report['stats']['blockers']} blocking verification defect(s) remain; "
                  "the deliverable is usable for review but not as a clean translation")
    elif segments_doc.get("status") not in (None, "success"):
        status = "partial"
        reason = f"source extraction was {segments_doc.get('status')}: {segments_doc.get('status_reason', '')}"
    else:
        status, reason = "success", ""

    produce = {
        "bilingual": lambda: _bilingual_record(segments_doc, translations),
        "translation": lambda: "\n\n".join(
            translations.get(s["id"], "").strip()
            for s in segments_doc.get("segments", [])
            if s.get("translate") and translations.get(s["id"], "").strip()
        ),
        "terminology": lambda: (glossary or {}).get("terms", []),
        "evidence": lambda: _evidence_record(segments_doc, verify_report),
        "verification": lambda: {
            "status": (verify_report or {}).get("status"),
            "stats": (verify_report or {}).get("stats"),
            "issues": (verify_report or {}).get("issues", [])[:80],
            "terminology_check": (glossary_check or {}).get("stats"),
        },
        "uncertainty": lambda: _uncertainties(segments_doc, verify_report),
        "changes": lambda: [
            {"step": "segment", "tool": "segment.py",
             "detail": f"{len(segments_doc.get('segments', []))} segments, "
                       f"{(segments_doc.get('stats') or {}).get('translatable', 0)} translatable"},
            {"step": "glossary", "tool": "glossary.py",
             "detail": f"{len((glossary or {}).get('terms', []))} locked terms"},
            {"step": "translate", "tool": "model", "detail": f"{len(translations)} segments translated"},
            {"step": "verify", "tool": "verify.py",
             "detail": f"status={(verify_report or {}).get('status')}"},
            {"step": "assemble", "tool": "assemble.py", "detail": "bilingual.md + translation.md"},
        ],
        "status": lambda: status,
        "metadata": lambda: {
            "skill": SKILL_NAME, "version": VERSION,
            "target_language": case_view.get("target_language"),
            "source": (segments_doc or {}).get("source"),
            "stats": (segments_doc or {}).get("stats"),
        },
        "captions": lambda: [
            {"id": s["id"], "text": s["text"]}
            for s in (segments_doc or {}).get("segments", []) if s["kind"] == "caption"
        ],
        "statistics": lambda: {
            **(verify_report or {}).get("stats", {}),
            **(segments_doc or {}).get("stats", {}),
        },
    }

    filled: dict = {}
    mapping: list[dict] = []
    unmapped: list[str] = []

    if contract:
        for key in contract:
            artifact = _match_artifact(key, artifacts)
            if artifact is None:
                unmapped.append(key)
                mapping.append({"contract_key": key, "filled_from": None,
                                "note": "no artifact matches this key"})
                continue
            filled[key] = produce[artifact]()
            mapping.append({"contract_key": key, "filled_from": artifact,
                            "note": (contract.get(key) if isinstance(contract.get(key), str) else "")})
    else:
        unmapped = []

    result = {
        "case_id": case_view.get("case_id"),
        "skill": {"name": SKILL_NAME, "version": VERSION},
        "status": status,
        "status_reason": reason,
        "target_language": case_view.get("target_language") or "zh",
    }
    result.update(filled)

    # Universal fields, present no matter what the contract asked for.
    result.setdefault("status", status)
    result["sources"] = [{
        "kind": ((segments_doc or {}).get("source") or {}).get("kind"),
        "path": ((segments_doc or {}).get("source") or {}).get("path"),
        "name": ((segments_doc or {}).get("source") or {}).get("name"),
        "sha256": ((segments_doc or {}).get("source") or {}).get("sha256"),
        "pages": ((segments_doc or {}).get("source") or {}).get("pages"),
    }]
    result.setdefault("uncertainty", produce["uncertainty"]())
    result.setdefault("change_records", produce["changes"]())
    result["contract_mapping"] = mapping
    result["unmapped_contract_keys"] = unmapped
    result["deliverables"] = {
        "bilingual_md": str(artifacts.get("bilingual.md") or ""),
        "translation_md": str(artifacts.get("translation.md") or ""),
        "segments_json": str(artifacts.get("segments.json") or ""),
        "verify_report": str(artifacts.get("verify.json") or ""),
        "verify_md": str(artifacts.get("verify.md") or ""),
        "terminology_md": str(artifacts.get("terminology.md") or ""),
    }
    if not contract:
        # No contract supplied: emit every artifact so nothing is lost.
        for key in ("bilingual", "translation", "terminology", "evidence", "verification"):
            result[key] = produce[key]()
    return result, {"filled": len(filled), "unmapped": unmapped}


def main() -> int:
    parser = argparse.ArgumentParser(description="Emit result.json for any output_contract.")
    parser.add_argument("--case-json", type=Path, default=None)
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--strict", action="store_true",
                        help="exit non-zero when a contract key could not be filled")
    args = parser.parse_args()

    case_view = resolve_case(args.case_json) if args.case_json else {
        "case_id": None, "output_contract": {}, "target_language": "zh",
        "source_language": None, "notes": [],
    }
    workdir = args.workdir
    if not workdir.is_dir():
        sys.stderr.write(f"workdir not found: {workdir}\n")
        return 3
    artifacts = _artifact_index(workdir)
    result, info = build_result(case_view, workdir, artifacts)
    write_json(args.out, result)

    print(f"status={result['status']} contract_keys_filled={info['filled']} "
          f"unmapped={len(info['unmapped'])} out={args.out}")
    if info["unmapped"]:
        sys.stderr.write("unfilled contract keys: " + ", ".join(info["unmapped"]) + "\n")
    if args.strict and info["unmapped"]:
        return 7
    return 0 if result["status"] in ("success", "partial") else 8


if __name__ == "__main__":
    raise SystemExit(main())
