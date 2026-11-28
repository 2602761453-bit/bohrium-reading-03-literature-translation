#!/usr/bin/env python3
"""Assemble the bilingual deliverable from segments + translations.

Two outputs, both derived from the same segment ids:

  bilingual.md    paragraph-level source/target interleave, one block per segment,
                  with page, section and segment id on every block so any Chinese
                  paragraph can be located in the original and vice versa.
  translation.md  the Chinese text alone, in document order, with structure kept.

A segment that the segmenter marked `translate: false` (reference list, numeric
table body, figure labels, formulas) is copied verbatim in both files and labelled
as such, so the reader is never told a machine translation of a citation exists.

Usage:
    python assemble.py --segments segments.json --translations translations.json \
                       --glossary glossary.json --outdir out/ [--verify verify.json]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from glossary import to_table  # noqa: E402
from tl_common import SKILL_NAME, VERSION, read_json, write_json  # noqa: E402

HEADING_SYMBOL = {"1": "#", "2": "##", "3": "###", "4": "####"}


def _md_heading(segment: dict, target: str) -> list[str]:
    level = min(4, max(1, int(segment.get("section_level") or 1)))
    hashes = HEADING_SYMBOL[str(level)]
    return [f"{hashes} {target}", ""]


def build_bilingual(segments_doc: dict, translations: dict, verify_report: dict | None,
                    glossary: dict | None) -> str:
    meta = segments_doc.get("source") or {}
    lines: list[str] = []
    title_zh = ""
    for segment in segments_doc.get("segments", []):
        if segment["kind"] == "title":
            title_zh = translations.get(segment["id"], "").strip()
            break
    lines.append(f"# {title_zh or '文献双语对照'}")
    lines.append("")
    lines.append(f"- 原文 / source: `{meta.get('name') or meta.get('path') or 'inline text'}`"
                 f" · {meta.get('pages', '?')} 页 / pages")
    lines.append(f"- 段落 / segments: {len(segments_doc.get('segments', []))}"
                 f" · 可译 / translatable: {segments_doc.get('stats', {}).get('translatable', '?')}")
    lines.append(f"- 生成工具 / tool: `{SKILL_NAME}` v{VERSION} (`segment.py` → `assemble.py`)")
    if segments_doc.get("status") not in (None, "success"):
        lines.append(f"- 提取状态 / extraction status: **{segments_doc['status']}** — "
                     f"{segments_doc.get('status_reason', '')}")
    if verify_report:
        stats = verify_report["stats"]
        lines.append(f"- 核验 / verification: **{verify_report['status']}** · "
                     f"覆盖 {stats['coverage']:.1%} · 阻断 {stats['blockers']} · 警告 {stats['warnings']}")
    lines.append("")
    lines.append("> 阅读方式：每个 `[段落号]` 块给出原文与译文。原文中 `§` 后为章节，`p.` 后为页码。"
                 "标记为「保留原文」的块（参考文献、表格数值、图内文字、公式）不做翻译。")
    lines.append("")

    if verify_report and verify_report.get("issues"):
        lines.append("## ⚠ 已知问题 / Known issues")
        lines.append("")
        lines.append("| 段落 | 检查项 | 级别 | 说明 |")
        lines.append("|---|---|---|---|")
        for issue in verify_report["issues"][:40]:
            segment_id = issue.get("segment") or ",".join(issue.get("segments", [])[:4]) or "—"
            detail = str(issue.get("detail", "")).replace("|", "/")
            lines.append(f"| {segment_id} | {issue['check']} | {issue['severity']} | {detail[:140]} |")
        lines.append("")

    lines.append("---")
    lines.append("")

    for segment in segments_doc.get("segments", []):
        sid = segment["id"]
        source = segment["text"]
        target = translations.get(sid, "").strip()
        if segment["kind"] == "heading":
            lines.extend(_md_heading(segment, target or source))
            continue

        pages = (f"p.{segment['page_start']}" if segment["page_start"] == segment["page_end"]
                 else f"pp.{segment['page_start']}-{segment['page_end']}")
        label = {
            "title": "标题 / title",
            "front_matter": "著者信息，保留原文 / byline, kept verbatim",
            "caption": "图表题注 / caption",
            "reference": "参考文献，保留原文 / reference, kept verbatim",
            "table_row": "表格数值，保留原文 / table body, kept verbatim",
            "figure_text": "图内文字，保留原文 / figure label, kept verbatim",
            "equation": "公式，保留原文 / equation, kept verbatim",
        }.get(segment["kind"], "正文 / body")

        lines.append(f"**[{sid}]** · {label} · §{segment.get('section') or '—'} · {pages}")
        lines.append("")
        if segment.get("continues_prev"):
            lines.append("> ⤴ 接上段 / continues from previous segment")
            lines.append("")
        lines.append(f"**EN** {source}")
        lines.append("")
        if target:
            lines.append(f"**ZH** {target}")
        elif segment.get("translate"):
            lines.append("**ZH** （未译 / not translated — 见核验报告）")
        else:
            lines.append("**ZH** （同上，保留原文 / same as source, kept verbatim）")
        lines.append("")
        if segment.get("continues_next"):
            lines.append("> ⤵ 转下段 / continues in next segment")
            lines.append("")

    if glossary and glossary.get("terms"):
        lines.append("---")
        lines.append("")
        lines.append("## 术语表 / Terminology")
        lines.append("")
        lines.append(to_table(glossary).strip())
        lines.append("")

    if segments_doc.get("warnings"):
        lines.append("## 提取告警 / Extraction warnings")
        lines.append("")
        for warning in segments_doc["warnings"]:
            lines.append(f"- {warning}")
        lines.append("")
    if segments_doc.get("uncertainty"):
        lines.append("## 不确定项 / Uncertainties")
        lines.append("")
        for item in segments_doc["uncertainty"]:
            lines.append(f"- {item}")
        lines.append("")
    return "\n".join(lines)


def build_translation_only(segments_doc: dict, translations: dict) -> str:
    lines: list[str] = []
    for segment in segments_doc.get("segments", []):
        sid = segment["id"]
        target = translations.get(sid, "").strip()
        if segment["kind"] == "heading":
            text = target or segment["text"]
            level = min(4, max(1, int(segment.get("section_level") or 1)))
            lines.extend([f"{HEADING_SYMBOL[str(level)]} {text}", ""])
            continue
        if not target:
            if segment.get("translate"):
                lines.extend([f"〔{sid} 未译〕", ""])
            continue
        lines.extend([target, ""])
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble the bilingual deliverable.")
    parser.add_argument("--segments", type=Path, required=True)
    parser.add_argument("--translations", type=Path, required=True)
    parser.add_argument("--glossary", type=Path, default=None)
    parser.add_argument("--verify", type=Path, default=None)
    parser.add_argument("--outdir", type=Path, required=True)
    parser.add_argument("--report", type=Path, default=None,
                        help="write a machine-readable assembly report here")
    args = parser.parse_args()

    if not args.segments.is_file():
        sys.stderr.write(f"segments file not found: {args.segments}\n")
        return 3
    segments_doc = read_json(args.segments)
    translations_doc = read_json(args.translations) if args.translations.is_file() else {}
    translations = {str(k): str(v) for k, v in (translations_doc.get("translations") or {}).items()}
    glossary = read_json(args.glossary) if args.glossary and args.glossary.is_file() else None
    verify_report = read_json(args.verify) if args.verify and args.verify.is_file() else None

    args.outdir.mkdir(parents=True, exist_ok=True)
    bilingual_path = args.outdir / "bilingual.md"
    translation_path = args.outdir / "translation.md"
    bilingual_path.write_text(
        build_bilingual(segments_doc, translations, verify_report, glossary), encoding="utf-8")
    translation_path.write_text(build_translation_only(segments_doc, translations), encoding="utf-8")

    written = {
        "bilingual_md": str(bilingual_path),
        "translation_md": str(translation_path),
    }
    if glossary and glossary.get("terms"):
        term_path = args.outdir / "terminology.md"
        term_path.write_text(to_table(glossary), encoding="utf-8")
        written["terminology_md"] = str(term_path)

    report = {
        "skill": SKILL_NAME, "tool": "assemble.py", "version": VERSION,
        "status": "success",
        "case_id": segments_doc.get("case_id"),
        "stats": {
            "segments": len(segments_doc.get("segments", [])),
            "translated": sum(1 for s in segments_doc.get("segments", [])
                              if translations.get(s["id"], "").strip()),
            "translatable": segments_doc.get("stats", {}).get("translatable", 0),
            "bilingual_chars": len(bilingual_path.read_text(encoding="utf-8")),
        },
        "files": written,
        "verification_status": (verify_report or {}).get("status"),
    }
    if args.report:
        write_json(args.report, report)
    print(f"status=success bilingual={bilingual_path} translation={translation_path} "
          f"chars={report['stats']['bilingual_chars']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
