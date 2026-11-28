# 输出契约动态回填 / Output contract adapter

## 问题

平台为每个案例下发 `case.json`，其中 `output_contract` 说明要交回哪些字段。**键名每个案例都可能不同**：

```json
{"output_contract": {"bilingual_alignment": "…", "terminology": "…", "verification": "…"}}
{"output_contract": {"translation": "…", "evidence": "…", "status": "…"}}
{"output_contract": {"paragraphs": "…", "glossary": "…", "notes": "…"}}
```

把 7 个键硬编码进 Skill 是这类任务最常见的失分点：换了案例就少字段。

## 做法

`emit_result.py` 分三步：

1. **读契约**：`resolve_case()` 探测 `output_contract` / `outputContract` / `contract` / `required_outputs`；字典直接用，列表转成 `{key: key}`。
2. **匹配产物**：把每个契约键与 `CONTRACT_ALIASES` 做归一化匹配（小写、去非字母数字）。每个产物有多组别名：

| 产物 | 匹配到的键名（示例） |
|---|---|
| `bilingual` | `bilingual`, `bilingual_alignment`, `parallel`, `side_by_side`, `paragraphs`, `双语`, `双语对照` |
| `translation` | `translation`, `translated_text`, `target_text`, `zh`, `chinese`, `译文` |
| `terminology` | `terminology`, `glossary`, `terms`, `term_table`, `术语表` |
| `evidence` | `evidence`, `segments`, `sources`, `locators`, `provenance`, `依据` |
| `verification` | `verification`, `checks`, `issue`, `audit`, `self_check`, `核验` |
| `uncertainty` | `uncertainty`, `unresolved`, `limitations`, `待确认` |
| `changes` | `changes`, `change_records`, `changelog`, `运行记录` |
| `metadata` | `meta`, `metadata`, `document`, `paper`, `文献信息` |
| `captions` / `statistics` / `status` | 对应同名或近义键 |

   匹配是双向的：`normalised in aliases` 或 `any(alias in normalised)`，因此 `bilingual_paragraph_alignment` 也能命中 `bilingual`。

3. **兜底**：匹配不上的键写入 `unmapped_contract_keys`，并在 `contract_mapping` 里逐条记录 `{contract_key, filled_from, note}`。**不编造内容**——缺就写缺。

## 永远写入的字段

无论契约要求什么，`result.json` 都包含：

| 字段 | 内容 |
|---|---|
| `case_id` | 原样回填 |
| `status` | `success` / `partial` / `failed` |
| `status_reason` | 非 success 时的具体原因 |
| `skill` | `{name, version}` |
| `target_language` | 目标语言代码 |
| `sources[]` | 源文件 `kind/path/name/sha256/pages` |
| `uncertainty[]` | 不确定项（含"核验未通过需人工复核""译名是否合领域习惯需判断"） |
| `change_records[]` | 每一步实际执行的动作与工具 |
| `contract_mapping[]` | 每个契约键由哪个产物填充 |
| `unmapped_contract_keys[]` | 无法填充的键 |
| `deliverables{}` | 各产物真实路径（空串表示未生成） |

## `status` 判定

| 条件 | status |
|---|---|
| 分段失败（无 `segments.json`） | `failed` |
| 有分段但无译文 | `partial` |
| `verify.py` 存在 blocker | `partial`（并写明 blocker 数） |
| 分段 `status` 非 `success`（如 `partial`，有页被跳过） | `partial` |
| 全部译完且核验通过 | `success` |

"整篇译完"指 `translate: true` 的段全部有译文；`translate: false` 的段按设计保留原文，不影响 `success`。

## 契约键与产物内容的对应

- `bilingual` → 段落数组，每项 `{id, kind, section, page_start, page_end, translated, source, target, locator}`。`locator` 形如 `p032 · §3.4 · p.5`，可直接回查原文。
- `translation` → 纯中文连续文本（只含已译的可译段）。
- `terminology` → 锁定术语表数组。
- `evidence` → 每段的 `id/kind/section/pages/verbatim/source_sha256/must_survive{numbers,citations,crossrefs,formulas}/protected_counts`。`source_sha256` 让复核方能确认这段话确实来自该段原文。
- `verification` → `{status, stats, issues[], terminology_check}`。
- `captions` → 图表题注列表（题注是翻译任务里明确的评分要素，单独给出便于核对）。

## 手工调整

`emit_result.py` 产出的是**可用的初稿**，不是不可改的最终稿。允许、也鼓励在以下情况手工修：

- 契约键使用完全不透明的名字（如 `field_a`）：`contract_mapping` 已记录猜测，人工确认后在 `result.json` 里改名即可。
- 契约要求某种嵌套形状（如 `{"paragraphs": [{"src":…, "tgt":…}]}`）：先把产物按该形状写好放在 `work/`，再在 `result.json` 内联。

**唯一不能做的是**：把不存在的产物写进 `deliverables`，或把 `status` 写成 `success` 而核验报告里还有 blocker。
