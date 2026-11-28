---
name: literature-bilingual-translation
description: >-
  Translate a research paper into a verifiable bilingual deliverable. Use when the
  task is to read a paper (PDF, Markdown, LaTeX or plain text) and produce a
  paragraph-aligned source/target translation with a locked terminology table,
  preserved citations, numbers, units, cross-references and formulas, and a
  machine-checked quality report that points every Chinese paragraph back to its
  page, section and source paragraph. Triggers on: 文献翻译, 论文翻译, 双语对照,
  translate this paper, bilingual translation, paragraph alignment, terminology
  consistency, 术语一致, 长文分段翻译, 译文核验. Do NOT use for summarising only,
  for polishing text that is already in the target language, or for OCR of
  scanned pages with no text layer.
---

# 文献双语翻译 / Literature Bilingual Translation

把一篇真实文献变成**可复核的双语对照产物**：段落一一对应、术语全篇锁定、数字/单位/引用/公式/图表编号原样保留、每段译文都能指回原文的页码与段落，并附一份机器可读的核验报告。

核心纪律：**脚本做机械的事，模型只做语言的事**。分段、术语锁定、数值守恒扫描、覆盖率统计由 `scripts/` 下的确定性脚本完成，模型负责译文本身。这样「术语有没有真的统一」「数字有没有被改」不靠自觉，而是每次都能复算。

## 何时使用 / 何时不用

**使用**：整篇或指定章节的文献翻译；需要术语一致、双语对照、译文可核验的场景；`/input/case.json` 要求输出译文、术语表、对照关系、证据或核验清单的评测任务。

**不用**：只要摘要/总结；原文已是目标语言（那是润色任务）；纯扫描件且无文字层（本 Skill 不做 OCR，会如实返回 `no_text_layer`）。

## 运行前必须知道的四件事

1. **输入不固定**：案例在 `/input/case.json` + `/input/task.md`，也可能附 `.pdf/.md/.tex`。字段名每个案例都可能不同，必须靠 `resolve_case()` 探测（`text/source/manuscript/paper/content/...`、`pdf/pdf_path/file/...`），**不要假设字段名**。
2. **输出契约不固定**：`case.json` 的 `output_contract` 键每个案例都不同。必须按实际键回填（`emit_result.py` 负责映射），**不要硬编码字段**。
3. **工作目录**：过程文件写 `/app/work/`，最终产物与 `result.json` 写 `/app/output/`。
4. **预算**：单次运行模型请求与时间有限。分段后按批翻译（默认每批约 3200 字符），一篇 10 页论文通常 10 批左右。

## 强制流程（七步，按序执行）

### 第 0 步 · 认输入

```bash
python scripts/segment.py --case-json /input/case.json --out work/segments.json --md work/source.md
```

- 若 `--case-json` 找不到材料，再显式 `--input <路径>`。
- 读 `work/source.md` 确认：分段数、可译段数、章节标题、图表题注是否合理。
- 看 `status`：`success` / `partial`（有页被跳过，见 `warnings`）/ `no_text_layer`（无文字层，停止并按异常处理）。
- 这一步同时抽取每段的**守恒要素** `shift`（数字、公式、引用、交叉引用）与 `protected`。

### 第 1 步 · 建并锁定术语表

```bash
python scripts/glossary.py extract --segments work/segments.json --case-terms /input/case.json \
    --out work/terms.candidates.json
# 人工/模型只做一件事：给每个术语填一个中文名（zh），并登记禁止译法（zh_variants）
python scripts/glossary.py lock --glossary work/terms.json --out work/glossary.json
python scripts/glossary.py table --glossary work/glossary.json --md work/terminology.md
```

- **必须先锁定再翻译**。`lock` 会拒绝三类表：有术语没填中文名、同一个中文名分给两个不同术语、术语重复。这是防止「提示里写了术语表但没执行」的第一道闸。
- 术语表口径：`en`（规范英文写法）、`source_variants`（原文里的其他写法，如复数/连字符/缩写）、`zh`（唯一中文名）、`zh_variants`（**禁止**使用的其他译法）。
- 只锁**领域术语与需固定的缩写**。不要把 section/function/information 这类通用词锁成固定译名——过度锁定会让译文僵硬，反而降低正确性。
- `authoritative: true` 的条目来自 `case.json` 的 `terminology`，不得覆盖。

### 第 2 步 · 分批翻译（携带上下文）

```bash
python scripts/translate_io.py split --segments work/segments.json \
    --glossary work/glossary.json --outdir work/batches --batch-chars 3200
```

每批一个文件 `work/batches/batch_NN.answer.json`，形状固定：

```json
{"batch": 1, "translations": {"p000": "……译文……", "p001": "……"}}
```

翻译时必须遵守批内 `instructions`，其中最关键的四条：

1. **数字、单位、引用标记 `[12]`、交叉引用（`Figure 3`→`图 3`）、行内公式一律原样保留**。
2. **不得丢失否定与限定**（not / only / unless / except / cannot → 不 / 仅 / 除非 / 除…外 / 无法）。
3. **术语严格使用 `glossary` 里锁定的中文名**，不得出现 `zh_variants` 里的写法。
4. `continues_prev` / `continues_next` 表示该段被分页或分栏切断：读 `prev_context` / `next_context` 把句子接着译完，**不要重新起句**。

译完合并：

```bash
python scripts/translate_io.py merge --batches work/batches \
    --segments work/segments.json --out work/translations.json
```

`merge` 会拒绝不存在的段落号并把冲突列出来——防止一次错位覆盖别人的译文。

### 第 3 步 · 核验并回修（不可跳过）

```bash
python scripts/verify.py --segments work/segments.json --translations work/translations.json \
    --glossary work/glossary.json --out work/verify.json --md work/verify.md
```

`verify.py` 逐段比对原文与译文，报告以下问题（都带段落号，可直接回改）：

| 检查项 | 级别 | 含义 |
|---|---|---|
| `coverage_missing` | blocker | 有可译段没有译文 |
| `number_mismatch` | blocker | 数字增删改（含小数、百分比、年份） |
| `unit_mismatch` | blocker | 单位符号丢失或改写成别的单位 |
| `citation_missing` | blocker | `[12]` 一类方括号引用被删或被改号 |
| `negation_lost` | blocker | 原文否定/限定在译文里变成肯定 |
| `formula_changed` | blocker | 行内公式被改写 |
| `untranslated` | blocker | 整段照抄原文没译 |
| `duplicate_target` | blocker | 两段译文完全相同（其中一段没真译） |
| `verbatim_altered` | blocker | 参考文献/表格数值/图内文字被擅自翻译 |
| `glossary_term_missing` / `term_variant` | blocker/warning | 术语没用锁定译名，或用了禁止译法 |
| `crossref_missing` | warning | `Figure 3` 丢了编号 |
| `length_ratio` | warning | 译文长度异常（可能漏译或自行扩写） |

**回修循环**：按 `next_actions` 逐条修 → 重跑 `verify.py`，直到 `blockers` 为 0，或明确记录剩下的是人工判断项。最多迭代 3 轮；仍不通过就在 `result.json` 的 `uncertainty` 里写清未过项，不要假装通过。

### 第 4 步 · 组装双语对照

```bash
python scripts/assemble.py --segments work/segments.json --translations work/translations.json \
    --glossary work/glossary.json --verify work/verify.json \
    --outdir work/out --report work/assembly.json
```

产物：
- `work/out/bilingual.md`：每段 `[p012] · 正文 · §3.2 Attention · p.3`，下面 `**EN**` 原文、`**ZH**` 译文。参考文献、表格数值、图内文字、公式标注为「保留原文」，不会伪装成翻译。
- `work/out/translation.md`：中文单语连续版，保留章节结构。
- `work/out/terminology.md`：术语表。

### 第 5 步 · 按输出契约写 result.json

```bash
python scripts/emit_result.py --case-json /input/case.json --workdir work --out /app/output/result.json
```

- 按 `case.json` 的 `output_contract` **实际键名**回填；映射不上的键记在 `unmapped_contract_keys`，同时把全部产物挂在通用字段下，保证不丢结果。
- 永远写入：`case_id`、`status`、`status_reason`、`sources`、`uncertainty`、`change_records`、`deliverables`。
- 把 `bilingual.md` / `translation.md` / `terminology.md` / `verify.md` 一并放在 `/app/output/`。

### 第 6 步 · 自查后交付

- [ ] `segments.json` 的 `stats.translatable` 与 `translations.json` 的条数一致
- [ ] `verify.json` 的 `blockers` 为 0，或已在 `uncertainty` 逐条说明
- [ ] `bilingual.md` 里每段都有 `[pXXX]` 编号、章节、页码
- [ ] 术语表每条都有唯一中文名，且译文里没有禁止译法
- [ ] 参考文献、表格数值、公式没有被翻译
- [ ] `result.json` 含 `case_id` 与契约要求的全部键
- [ ] `status` 诚实：整篇译完且核验通过才写 `success`

## 命令速查

| 目的 | 命令 |
|---|---|
| 分段 + 抽守恒要素 | `python scripts/segment.py --case-json /input/case.json --out work/segments.json --md work/source.md` |
| 提候选术语 | `python scripts/glossary.py extract --segments work/segments.json --out work/terms.candidates.json` |
| 锁定术语表 | `python scripts/glossary.py lock --glossary work/terms.json --out work/glossary.json` |
| 切批 | `python scripts/translate_io.py split --segments work/segments.json --glossary work/glossary.json --outdir work/batches` |
| 合并译文 | `python scripts/translate_io.py merge --batches work/batches --segments work/segments.json --out work/translations.json` |
| 核验 | `python scripts/verify.py --segments work/segments.json --translations work/translations.json --glossary work/glossary.json --out work/verify.json --md work/verify.md` |
| 组装 | `python scripts/assemble.py --segments work/segments.json --translations work/translations.json --glossary work/glossary.json --verify work/verify.json --outdir work/out` |
| 写 result.json | `python scripts/emit_result.py --case-json /input/case.json --workdir work --out /app/output/result.json` |
| 自测核验器 | `python scripts/selftest.py` |

## 退出码与异常处理

| 退出码 | 含义 | 处置 |
|---|---|---|
| 0 | 成功 | 继续 |
| 3 | 输入缺失（找不到源文件、无文本、缺必需参数） | 用 `--input` 显式指定，或按 `no_input` 如实上报 |
| 4 | 无法解析（PDF 损坏/加密/无文字层/无段落产出） | 返回 `status=no_text_layer` 或 `unreadable`，说明缺哪些页，**不猜内容** |
| 5 | 术语表被拒绝 | 按 stderr 逐条补齐中文名或消除重名 |
| 6 | 核验存在 blocker | 按 `next_actions` 回修后重跑 |
| 7 | 契约键无法回填（`--strict`） | 在 `result.json` 里显式写明哪些键没有对应产物 |
| 8 | 没有任何可用结果 | 如实上报失败与原因 |

| 情况 | 处置 |
|---|---|
| 扫描件/无文字层 | `status=no_text_layer`，列出缺文本的页码；不做 OCR、不编造译文 |
| 只有部分页有文字 | `status=partial`，只译有文本的页，`uncertainty` 写明缺页 |
| 公式与表格被抽成图片 | 保留原位、留空或标注「公式为图片」，不臆造 LaTeX |
| 参考文献无法解析 | 整块 `translate: false` 原样保留（引用编号必须可核） |
| 原文残缺/多语言混排 | 按段标注语言，只译目标语言段，其余保留并在 `uncertainty` 说明 |
| 输入超长 | 用 `--batch-chars` 调小批量，分段推进，`status_reason` 写明进度 |
| 契约里出现未知键 | `emit_result.py` 记入 `unmapped_contract_keys` 并保留全量产物 |

## 局限（必须如实告知用户）

- 不做 OCR；无文字层的 PDF 只能如实拒绝。
- PDF 行内公式常被抽成符号串，本 Skill 保留原文而不重建 LaTeX。
- 表格若被抽成单元格碎片，会判为数值块保留原文，不做表格结构重建。
- 术语一致性由脚本保证（同一术语同一译名），但**译名是否符合领域习惯仍需人工判断**。
- `verify.py` 查的是守恒与覆盖，不评判译文是否优雅。

## 随附资源

- `references/pipeline.md` —— 七步流程的分步说明与产物字段表
- `references/verification-catalog.md` —— 每个检查项的触发条件、豁免与误报处理
- `references/terminology-policy.md` —— 术语表字段、锁定规则与过度锁定风险
- `references/output-contract.md` —— `output_contract` 动态回填策略与字段别名表
- `examples/minimal-example.md` —— 一组最小输入、调用与**示例**输出（非正式案例）

维护方式：改动 `verify.py` / `glossary.py` / `tl_common.py` 后必须先跑 `python scripts/selftest.py`，10 条护栏全部 PASS 才允许交付。
