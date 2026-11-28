#!/usr/bin/env python3
"""Self-test: prove each guard actually fires on a deliberately bad translation.

A checker that never reports anything is worse than no checker. This script builds
a small real-shaped source, then runs the whole pipeline (segment -> glossary lock
-> verify) against one good and six deliberately broken translations, and asserts
that the expected check codes appear. Run it after any edit to `verify.py`,
`glossary.py` or `tl_common.py`.

Usage:
    python selftest.py            # prints one line per case
    python selftest.py --verbose  # also prints the issues found per case
Exit code 0 means every guard fired where it should and stayed quiet where it should not.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from glossary import check as glossary_check  # noqa: E402
from glossary import lock  # noqa: E402
from segment import build_segments  # noqa: E402
from verify import verify  # noqa: E402

SOURCE = [
    "Recent work has shown that the attention mechanism can replace recurrence entirely [12]. "
    "The model reaches 28.4 BLEU on WMT 2014 English-to-German, improving over the previous best "
    "result by more than 2 BLEU.",
    "We train on 8 P100 GPUs for 12 hours. Unlike recurrent models, the architecture does not "
    "require sequential computation, so it is only limited by the number of layers.",
    "Figure 1 shows the encoder and decoder stacks. Self-attention relates different positions of a "
    "single sequence to compute a representation.",
    "This design cannot in principle learn to resolve coreference beyond a fixed window, and it has "
    "not been shown to generalise to longer documents (Doe et al., 2019).",
]

GOOD = {
    "p000": "近期研究已经表明，注意力机制可以完全取代循环结构[12]。该模型在 WMT 2014 英德翻译任务上"
            "达到 28.4 BLEU，比此前最佳结果提升超过 2 BLEU。",
    "p001": "我们在 8 块 P100 GPU 上训练 12 小时。与循环模型不同，该架构不需要顺序计算，"
            "因此只受层数限制。",
    "p002": "图 1 给出了编码器与解码器堆叠结构。自注意力将同一序列中不同位置的表示联系起来，"
            "以计算其表征。",
    "p003": "该设计原则上无法学会解析超出固定窗口的共指关系，也尚未被证明能够泛化到更长的文档"
            "（Doe 等，2019）。",
}

GLOSSARY_TERMS = [
    {"en": "attention", "zh": "注意力", "source_variants": [], "zh_variants": ["关注度"]},
    {"en": "self-attention", "zh": "自注意力", "source_variants": [], "zh_variants": []},
    {"en": "encoder", "zh": "编码器", "source_variants": [], "zh_variants": []},
    {"en": "decoder", "zh": "解码器", "source_variants": [], "zh_variants": []},
]


def build_doc():
    blocks = [{"page": 1, "column": 0, "text": text, "bbox": None, "size": 10.0}
              for text in SOURCE]
    segments, _ = build_segments(blocks, translate_refs=False, front_matter=False)
    return {
        "skill": "literature-bilingual-translation",
        "case_id": "selftest",
        "status": "success",
        "target_language": "zh",
        "source": {"kind": "text", "name": "selftest-source.txt", "pages": 1, "sha256": "selftest"},
        "stats": {"segments": len(segments), "translatable": len(segments)},
        "segments": segments,
        "warnings": [],
        "uncertainty": [],
    }


def run_case(name, doc, glossary, translations, expect_codes, forbid_codes=()):
    report = verify(doc, {"translations": translations}, glossary)
    checks = {issue["check"] for issue in report["issues"]}
    missing = [code for code in expect_codes if code not in checks]
    unexpected = [code for code in forbid_codes if code in checks]
    ok = not missing and not unexpected
    return {
        "case": name,
        "verdict": "PASS" if ok else "FAIL",
        "issues": sorted(checks),
        "missing_expected": missing,
        "unexpected": unexpected,
        "status": report["status"],
        "blockers": report["stats"]["blockers"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Self-test the verification guards.")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    doc = build_doc()
    raw_glossary = {
        "skill": "literature-bilingual-translation", "locked": False,
        "terms": [dict(term) for term in GLOSSARY_TERMS],
    }
    glossary, errors = lock(raw_glossary, require_zh=True)
    if errors:
        print("FATAL glossary lock failed: " + "; ".join(errors))
        return 1

    results = []

    # 1. A faithful translation must come out clean.
    results.append(run_case(
        "good_translation", doc, glossary, GOOD,
        expect_codes=[],
        forbid_codes=("number_mismatch", "negation_lost", "citation_missing",
                      "untranslated", "coverage_missing", "crossref_missing"),
    ))

    # 2. A rounded or invented number must be caught.
    broken = dict(GOOD)
    broken["p000"] = GOOD["p000"].replace("28.4 BLEU", "28 BLEU")
    results.append(run_case("dropped_decimal", doc, glossary, broken,
                            expect_codes=("number_mismatch",)))

    # 3. A dropped citation marker must be caught.
    broken = dict(GOOD)
    broken["p000"] = GOOD["p000"].replace("[12]", "")
    results.append(run_case("dropped_citation", doc, glossary, broken,
                            expect_codes=("citation_missing",)))

    # 4. A vanished negation must be caught.
    broken = dict(GOOD)
    broken["p001"] = "我们在 8 块 P100 GPU 上训练 12 小时。与循环模型不同，该架构需要顺序计算，因此受层数限制。"
    results.append(run_case("lost_negation", doc, glossary, broken,
                            expect_codes=("negation_lost",)))

    # 5. A second rendering of a locked term must be caught.
    broken = dict(GOOD)
    broken["p000"] = GOOD["p000"].replace("注意力机制", "关注度机制")
    results.append(run_case("term_variant", doc, glossary, broken,
                            expect_codes=("glossary_term_variant",)))

    # 6. Copying the source instead of translating must be caught.
    broken = dict(GOOD)
    broken["p002"] = SOURCE[2]
    results.append(run_case("untranslated_copy", doc, glossary, broken,
                            expect_codes=("untranslated",)))

    # 7. A missing segment must be caught.
    broken = dict(GOOD)
    broken.pop("p003")
    results.append(run_case("missing_segment", doc, glossary, broken,
                            expect_codes=("coverage_missing",)))

    # 8. A cross-reference that lost its number must be caught.
    broken = dict(GOOD)
    broken["p002"] = "上图给出了编码器与解码器堆叠结构。自注意力将同一序列中不同位置的表示联系起来。"
    results.append(run_case("crossref_lost", doc, glossary, broken,
                            expect_codes=("crossref_missing",)))

    # 9. A term with no Chinese name must make lock refuse.
    bad_glossary, bad_errors = lock(
        {"terms": [{"en": "attention", "zh": ""}]}, require_zh=True)
    results.append({
        "case": "lock_refuses_empty_zh",
        "verdict": "PASS" if bad_errors and not bad_glossary["locked"] else "FAIL",
        "issues": [], "missing_expected": [], "unexpected": [],
        "status": bad_glossary["status"], "blockers": len(bad_errors),
    })

    # 10. Two different terms sharing one Chinese name must make lock refuse.
    _, collisions = lock({"terms": [{"en": "encoder", "zh": "编码器"},
                                    {"en": "decoder", "zh": "编码器"}]}, require_zh=True)
    results.append({
        "case": "lock_refuses_collision",
        "verdict": "PASS" if collisions else "FAIL",
        "issues": [], "missing_expected": [], "unexpected": [],
        "status": "rejected" if collisions else "locked", "blockers": len(collisions),
    })

    failures = [r for r in results if r["verdict"] != "PASS"]
    for result in results:
        line = f'{result["verdict"]:4s} {result["case"]:26s} status={result["status"]:8s} ' \
               f'blockers={result["blockers"]}'
        if result["verdict"] != "PASS":
            line += f' missing={result["missing_expected"]} unexpected={result["unexpected"]}'
        print(line)
        if args.verbose:
            print("      issues:", ", ".join(result["issues"]) or "none")

    print(f"\n{len(results) - len(failures)}/{len(results)} guards behaved as expected")
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "selftest-report.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
