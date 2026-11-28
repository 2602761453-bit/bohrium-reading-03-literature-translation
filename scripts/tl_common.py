#!/usr/bin/env python3
"""Shared helpers for the literature-bilingual-translation skill.

Every script in this skill uses only the Python standard library, except that
`segment.py` optionally imports PyMuPDF when the input is a PDF. Keep this module
dependency-free so the skill still runs on a bare Python 3.9+ interpreter.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

VERSION = "1.0.0"
SKILL_NAME = "literature-bilingual-translation"

# ---------------------------------------------------------------------------
# JSON / IO helpers
# ---------------------------------------------------------------------------


def read_json(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def write_json(path: str | Path, payload) -> None:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def emit(payload: dict) -> None:
    """Print one machine-readable line to stdout (the agent parses this)."""
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------
# Case input discovery
#
# The evaluation platform hands over /input/case.json plus whatever material it
# ships. Field names are NOT fixed across cases, so resolve_input probes a list
# of known keys and then falls back to scanning the input directory. Never assume
# one schema.
# ---------------------------------------------------------------------------

TEXT_KEYS = (
    "text", "source_text", "source", "manuscript", "paper", "content", "document",
    "doc", "body", "input", "raw_text", "full_text", "article", "passage",
    "abstract", "markdown", "md", "latex", "tex",
)
PATH_KEYS = (
    "path", "file", "filename", "file_path", "pdf", "pdf_path", "docx", "docx_path",
    "source_path", "input_path", "url", "document_path", "attachment",
)
LIST_KEYS = ("files", "documents", "attachments", "materials", "inputs", "resources")
TARGET_LANG_KEYS = ("target_language", "target_lang", "target", "to_lang", "to")
SOURCE_LANG_KEYS = ("source_language", "source_lang", "from_lang", "from")
CONTRACT_KEYS = ("output_contract", "outputContract", "contract", "outputs_required", "required_outputs")
ID_KEYS = ("case_id", "caseId", "id", "task_id", "instance_id")
TERMINOLOGY_KEYS = ("terminology", "glossary", "terms", "term_table", "domain_terms")


def _looks_like_prose(value: str) -> bool:
    if not isinstance(value, str) or len(value.strip()) < 40:
        return False
    if value.strip().lower().endswith((".pdf", ".md", ".txt", ".tex", ".docx")):
        return False
    letters = sum(1 for ch in value if ch.isalpha())
    return letters >= 30 and (" " in value or "\n" in value)


def _first_key(data: dict, keys: tuple[str, ...]):
    lowered = {str(k).lower(): k for k in data}
    for key in keys:
        for low, original in lowered.items():
            if low == key.lower():
                value = data[original]
                if value not in (None, "", [], {}):
                    return original, value
    return None, None


def resolve_case(case_json: str | Path | None) -> dict:
    """Return a normalized view of the case input.

    The result always has: case_id, case (raw dict or {}), base_dir,
    source_text, source_path, target_language, output_contract, terminology.
    """
    case: dict = {}
    base_dir = Path(".").resolve()
    if case_json:
        path = Path(case_json)
        if path.is_file():
            case = read_json(path)
            base_dir = path.parent.resolve()
        elif path.is_dir():
            base_dir = path.resolve()
            for name in ("case.json", "task.json", "input.json", "instance.json"):
                candidate = base_dir / name
                if candidate.is_file():
                    case = read_json(candidate)
                    break

    view = {
        "case_id": None,
        "case": case,
        "base_dir": str(base_dir),
        "source_text": None,
        "source_path": None,
        "target_language": "zh",
        "source_language": None,
        "output_contract": {},
        "terminology": {},
        "notes": [],
    }

    if case:
        key, value = _first_key(case, ID_KEYS)
        view["case_id"] = str(value) if value is not None else None

        # A prose blob can be nested one level down (e.g. {"paper": {"text": ...}}).
        key, value = _first_key(case, TEXT_KEYS)
        if _looks_like_prose(value):
            view["source_text"] = value
        else:
            for container_key in ("paper", "document", "input", "material", "data"):
                container = case.get(container_key)
                if isinstance(container, dict):
                    inner_key, inner_value = _first_key(container, TEXT_KEYS)
                    if _looks_like_prose(inner_value):
                        view["source_text"] = inner_value
                        break

        key, value = _first_key(case, PATH_KEYS)
        if isinstance(value, str) and value.strip():
            candidate = Path(value)
            if not candidate.is_absolute():
                candidate = base_dir / candidate
            if candidate.is_file():
                view["source_path"] = str(candidate)

        key, value = _first_key(case, TARGET_LANG_KEYS)
        if isinstance(value, str) and value.strip():
            view["target_language"] = normalize_lang(value)

        key, value = _first_key(case, SOURCE_LANG_KEYS)
        if isinstance(value, str) and value.strip():
            view["source_language"] = normalize_lang(value)

        key, value = _first_key(case, CONTRACT_KEYS)
        if isinstance(value, dict):
            view["output_contract"] = value
        elif isinstance(value, list):
            view["output_contract"] = {str(item): str(item) for item in value}

        key, value = _first_key(case, TERMINOLOGY_KEYS)
        if isinstance(value, dict):
            view["terminology"] = value
        elif isinstance(value, list):
            view["terminology"] = {str(item): "" for item in value}

    if view["source_path"] is None and view["source_text"] is None:
        for pattern in ("*.pdf", "*.md", "*.txt", "*.tex", "*.markdown", "*.docx"):
            found = sorted(base_dir.glob(pattern))
            if found:
                view["source_path"] = str(found[0])
                view["notes"].append(
                    f"case.json did not name a source, fell back to {found[0].name}"
                )
                break

    return view


LANG_ALIASES = {
    "zh": "zh", "cn": "zh", "chinese": "zh", "中文": "zh", "汉语": "zh", "简体中文": "zh",
    "zh-cn": "zh", "zh_cn": "zh", "zho": "zh", "cmn": "zh",
    "en": "en", "english": "en", "英文": "en", "英语": "en", "en-us": "en", "eng": "en",
    "ja": "ja", "jp": "ja", "japanese": "ja", "日文": "ja", "日语": "ja",
    "ko": "ko", "korean": "ko", "韩文": "ko", "한국어": "ko",
    "de": "de", "german": "de", "德语": "de",
    "fr": "fr", "french": "fr", "法语": "fr",
    "ru": "ru", "russian": "ru", "俄语": "ru",
    "es": "es", "spanish": "es", "西班牙语": "es",
}


def normalize_lang(value: str) -> str:
    text = str(value).strip().lower()
    for alias, code in LANG_ALIASES.items():
        if text == alias:
            return code
    for alias, code in LANG_ALIASES.items():
        if len(alias) > 2 and alias in text:
            return code
    return text[:8] or "zh"


# ---------------------------------------------------------------------------
# Text normalization
# ---------------------------------------------------------------------------

LIGATURES = {
    "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
    "\ufb05": "st", "\ufb06": "st", "\u00a0": " ", "\u2010": "-", "\u2011": "-",
    "\u2013": "–", "\u2014": "—", "\u2018": "'", "\u2019": "'", "\u201c": '"',
    "\u201d": '"', "\u00ad": "",
}


def clean_text(text: str) -> str:
    for source, target in LIGATURES.items():
        text = text.replace(source, target)
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s*\n\s*", "\n", text)
    return text.strip()


def dehyphenate(text: str) -> str:
    """Join line-wrapped words. Handles hyphenation plus bare line wraps."""
    text = re.sub(r"(?<=[A-Za-z])-\n(?=[a-z])", "", text)
    text = re.sub(r"(?<=[A-Za-z])\n(?=[a-z])", " ", text)
    text = re.sub(r"(?<=[,;:])\n(?=[a-z])", " ", text)
    text = re.sub(r"\n+", " ", text)
    text = re.sub(r" {2,}", " ", text)
    return text.strip()


SENTENCE_END = re.compile(r"[.!?。！？:：]\s*$")
CONT_PREV = re.compile(r"(?:[,;:\-\u2013\u2014]|\b(?:and|or|of|the|in|to|for|with|by|as|that|which|from|on|at|is|are|was|were|be|been|a|an))\s*$", re.I)
CONT_NEXT = re.compile(r"^[a-z0-9(\[]")


def is_sentence_end(text: str) -> bool:
    return bool(SENTENCE_END.search(text.rstrip()))


# ---------------------------------------------------------------------------
# Protection patterns: strings that must survive translation unchanged
# ---------------------------------------------------------------------------

PATTERNS = {
    # [12] [3,4] [5–7] [1, 2, 4]
    "citation_bracket": re.compile(r"\[\s*\d+(?:\s*[,\-\u2013]\s*\d+)*\s*\]"),
    # (Smith, 2020) (Smith et al., 2020) (Smith and Jones, 2019a)
    "citation_author_year": re.compile(
        r"\((?:[A-Z][A-Za-z\-']+(?:\s+(?:and|&)\s+[A-Z][A-Za-z\-']+)?"
        r"(?:\s+et\s+al\.?)?(?:\s+and\s+[A-Z][A-Za-z\-']+)?,?\s*\d{4}[a-z]?"
        r"(?:\s*[;,]\s*[A-Z][A-Za-z\-']+(?:\s+et\s+al\.?)?,?\s*\d{4}[a-z]?)*)\)"
    ),
    # Smith et al. (2020)
    "citation_narrative": re.compile(
        r"\b[A-Z][A-Za-z\-']+(?:\s+(?:and|&)\s+[A-Z][A-Za-z\-']+)?"
        r"(?:\s+et\s+al\.?)?\s*\(\s*\d{4}[a-z]?\s*\)"
    ),
    # Fig. 1 / Figure 2a / Table 3 / Eq. (4) / Section 2.1 / Algorithm 1
    "crossref": re.compile(
        r"\b(?:Figs?\.|Figures?|Tables?|Tabs?\.|Eqs?\.|Equations?|Sections?|Secs?\."
        r"|Algorithms?|Algs?\.|Appendix|Supplementary\s+(?:Fig|Table)s?\.?)"
        r"\s*\(?\s*(?:[A-Z]?\d+(?:\.\d+)*|[IVX]+)[a-z]?\s*\)?",
        re.I,
    ),
    "number": re.compile(
        r"(?<![\w.])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?(?:st|nd|rd|th)?(?![\w])"
    ),
    "formula_inline": re.compile(r"\$[^$\n]{1,200}\$|\\\([^)\n]{1,200}\\\)"),
    "latex_command": re.compile(r"\\[a-zA-Z]{2,}\*?(?:\{[^{}]{0,80}\})*"),
    "acronym": re.compile(r"(?<![\w-])[A-Z][A-Za-z0-9]*(?:[A-Z0-9][A-Za-z0-9]*)*(?![\w-])"),
}

UNIT_TOKENS = [
    # longest first so 'kPa' is not matched as 'Pa'
    "kmol", "mmol", "µmol", "μmol", "nmol", "pmol", "fmol", "mol", "kDa", "kbp",
    "kWh", "MWh", "TeV", "GeV", "MeV", "keV", "MHz", "GHz", "kHz", "THz", "Hz",
    "kPa", "MPa", "GPa", "Pa", "mbar", "kPa", "µL", "μL", "mL", "dL", "L",
    "µg", "μg", "mg", "ng", "pg", "kg", "fg", "g",
    "µm", "μm", "nm", "pm", "mm", "cm", "km", "m", "Å", "A",
    "ms", "µs", "μs", "ns", "ps", "fs", "min", "ms", "h", "s",
    "mV", "kV", "MV", "V", "mA", "µA", "μA", "A", "mW", "kW", "MW", "GW", "W",
    "kJ", "MJ", "mJ", "µJ", "J", "eV", "cal", "kcal",
    "mT", "µT", "μT", "nT", "T", "µF", "μF", "pF", "nF", "F", "Ω", "kΩ", "MΩ",
    "°C", "°F", "K", "%", "‰", "bp", "kb", "Mb", "Gb", "kb", "Da", "bp",
    "dB", "dpi", "ppi", "rpm", "g/mL", "g/L", "mg/L", "µg/mL", "mol/L", "mM", "µM", "μM",
    "nM", "pM", "M", "N", "mN", "kN", "bar", "atm", "torr", "psi", "px", "GB", "MB", "TB", "KB",
]
UNIT_PATTERN = re.compile(
    r"(?<![\w.])[\d.,]+(?:\s*(?:" + "|".join(sorted(set(UNIT_TOKENS), key=len, reverse=True)) + r"))(?![\w])"
)


def extract_protected(text: str) -> dict:
    """Collect the spans a translation must not silently change."""
    found: dict[str, list[str]] = {}
    for name, pattern in PATTERNS.items():
        matches = [m.group(0).strip() for m in pattern.finditer(text)]
        found[name] = matches
    found["number_unit"] = [m.group(0).strip() for m in UNIT_PATTERN.finditer(text)]
    return found


def number_signature(text: str) -> list[str]:
    """Ordered list of numeric tokens, so count/order can be compared across languages."""
    return [m.group(0) for m in PATTERNS["number"].finditer(text)]


def formula_signature(text: str) -> list[str]:
    return [m.group(0) for m in PATTERNS["formula_inline"].finditer(text)]


def citation_signature(text: str) -> list[str]:
    out: list[str] = []
    for name in ("citation_bracket", "citation_author_year", "citation_narrative"):
        out.extend(m.group(0).strip() for m in PATTERNS[name].finditer(text))
    return out


def crossref_signature(text: str) -> list[str]:
    return [m.group(0).strip() for m in PATTERNS["crossref"].finditer(text)]


# A cross-reference keeps its identifier across languages but changes its word:
# "Figure 3" becomes "图 3". Both sides are canonicalised to "<kind>:<number>" so
# the check compares the reference, not the spelling.
CROSSREF_KINDS = {
    "figure": "figure", "fig": "figure", "figs": "figure", "figures": "figure",
    "table": "table", "tab": "table", "tabs": "table", "tables": "table",
    "eq": "equation", "eqs": "equation", "equation": "equation", "equations": "equation",
    "section": "section", "sec": "section", "secs": "section", "sections": "section",
    "algorithm": "algorithm", "alg": "algorithm", "algs": "algorithm",
    "appendix": "appendix",
    "图": "figure", "表": "table", "式": "equation", "公式": "equation",
    "等式": "equation", "节": "section", "小节": "section", "算法": "algorithm",
    "附录": "appendix", "附表": "table", "附图": "figure",
}
CROSSREF_ZH = re.compile(
    r"(图|表|式|公式|等式|节|小节|算法|附录|附表|附图)\s*[（(]?\s*(\d+(?:\.\d+)*|[IVX]+)[a-z]?\s*[）)]?"
)
# Chinese also puts the number first: "第 3.2 节", "第（2）节", "第 23 章".
CROSSREF_ZH_PREFIX = re.compile(
    r"第\s*[（(]?\s*(\d+(?:\.\d+)*)\s*[）)]?\s*(节|小节|章|部分|图|表|式|公式)"
)
CROSSREF_EN = re.compile(
    r"\b(Figs?\.|Figures?|Tables?|Tabs?\.|Eqs?\.|Equations?|Sections?|Secs?\."
    r"|Algorithms?|Algs?\.|Appendix)\s*\(?\s*(\d+(?:\.\d+)*|[IVX]+)[a-z]?\s*\)?",
    re.I,
)


def crossref_canonical(text: str) -> list[str]:
    """Canonical reference identifiers, language independent."""
    out: list[str] = []
    for match in CROSSREF_EN.finditer(text):
        word, number = match.group(1).lower().rstrip("."), match.group(2)
        out.append(f"{CROSSREF_KINDS.get(word, word)}:{number.lower()}")
    for match in CROSSREF_ZH.finditer(text):
        word, number = match.group(1), match.group(2)
        out.append(f"{CROSSREF_KINDS.get(word, word)}:{number.lower()}")
    for match in CROSSREF_ZH_PREFIX.finditer(text):
        number, word = match.group(1), match.group(2)
        out.append(f"{CROSSREF_KINDS.get(word, word)}:{number.lower()}")
    return out


def citation_years(text: str) -> list[str]:
    """Years inside author-year citations, so a Chinese rendering can keep (Smith, 2020)."""
    years: list[str] = []
    for name in ("citation_author_year", "citation_narrative"):
        for match in PATTERNS[name].finditer(text):
            years.extend(re.findall(r"\d{4}[a-z]?", match.group(0)))
    return years


def bracket_citations(text: str) -> list[str]:
    return [m.group(0).strip() for m in PATTERNS["citation_bracket"].finditer(text)]

