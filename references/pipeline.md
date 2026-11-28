# 七步流程与产物字段 / Pipeline and artifacts

本文件是 `SKILL.md` 的展开说明。每一步都写清：命令、输入、产物、检查点、失败表现。

## 0. 认输入 — `segment.py`

```bash
python scripts/segment.py --case-json /input/case.json --out work/segments.json --md work/source.md
# 或
python scripts/segment.py --input /input/paper.pdf --out work/segments.json --md work/source.md
```

**做了什么**

1. `resolve_case()` 逐个探测已知字段名找正文或文件路径（`text/source/manuscript/paper/content/document/...`、`pdf/pdf_path/file/path/...`），嵌套容器（`paper.text`、`document.content`）也会进一层；都没有时扫描输入目录里第一个 `.pdf/.md/.txt/.tex`。
2. PDF：用 PyMuPDF 取 block → 按几何切页眉页脚 → 用「覆盖度最低的竖直窄带」找分栏 → 栏序 + 纵坐标排序得到阅读顺序 → 跨页/跨栏续段合并（上一段不到 80 字符不合并，避免把标题和作者连成一段）。
3. 逐块判类型：`heading`（可编号/常见章节名/`\section{}`）、`caption`（`Figure 3:` / `Table 2.`，要求编号后有分隔符，避免把「Table 2 summarizes…」误判题注）、`equation`（符号占比 > 45%）、`title`（首页首标题带，字号最大且非版权/水印块）、`front_matter`（作者、单位、邮箱，不译）、`reference`（`References` 之后，逐条保留）、`table_row`（表格数值块，题注 12 个块内且数字占比 ≥ 35%）、`figure_text`（连续的 ≤3 词短块，判为图内文字）。
4. 每段抽 `shift`（必须守恒的要素）与 `protected`（完整命中列表）。

**产物 `segments.json` 关键字段**

| 字段 | 含义 |
|---|---|
| `status` | `success` / `partial` / `no_text_layer` / `unreadable` / `empty` / `no_input` |
| `status_reason` | 非 success 时必看 |
| `source` | `kind/name/path/sha256/bytes/pages` |
| `layout.page_detail[]` | 每页栏数、正文块数、页眉页脚块数 |
| `stats` | 段落数、可译数、保留原文数、跨页合并数、续段数 |
| `batches` | 建议分批（按字符预算） |
| `segments[].id` | `p000` 起的稳定编号，**全流程唯一主键** |
| `segments[].kind` | 见上表；`translate: false` 表示保留原文 |
| `segments[].section` / `section_level` | 所属章节与层级（用于双语稿的标题层级） |
| `segments[].page_start/page_end` | 证据页码，跨页段两端都记 |
| `segments[].continues_prev/next` | 该段被分页/分栏切断 |
| `segments[].shift` | `numbers/formulas/citations/crossrefs` 规范化列表，核验用 |
| `excluded[]` | 被判为页眉页脚/版权声明而剔除的块（附页码与原文，可复查） |

**检查点**：打开 `source.md` 看前 20 个块——标题是否单独成段、作者块是否 `translate: false`、章节标题是否成 `heading`。若标题被拆或被当成正文，先修这里再往下走。

## 1. 术语表 — `glossary.py`

```bash
python scripts/glossary.py extract --segments work/segments.json --case-terms /input/case.json \
        --out work/terms.candidates.json --min-count 2
python scripts/glossary.py lock --glossary work/terms.json --out work/glossary.json
python scripts/glossary.py table --glossary work/glossary.json --md work/terminology.md
```

`extract` 的候选来源（`why` 字段会写明）：`acronym_definition`（`Full Name (ABC)` 对）、`acronym`、`domain_suffix`（`-tion/-ity/-esis/-ase/-ome/-ics` 等）、`compound`/`compound_phrase`（连字符复合词）、`capitalised_phrase`、`case_supplied`（`case.json` 给定，权威）。

`lock` 的三条拒绝规则：

1. 有术语没填中文名 → 拒绝（术语表无法执行等于没有术语表）。
2. 同一个中文名分配给两个不同英文术语 → 拒绝（映射不可逆，术语就失去约束力）。
3. 术语重复 → 拒绝。

## 2. 翻译 — `translate_io.py`

```bash
python scripts/translate_io.py split --segments work/segments.json --glossary work/glossary.json \
        --outdir work/batches --batch-chars 3200
python scripts/translate_io.py merge --batches work/batches --segments work/segments.json \
        --out work/translations.json
```

每批文件含：`instructions`、`glossary`（只放本批命中的术语）、`segments[]`（`id/kind/section/pages/continues_prev/continues_next/prev_context/next_context/must_survive/text`）。

- `prev_context` / `next_context` 各取相邻段末/首 320 字符，只在 `continues_*` 为真时给出。
- `merge` 校验：段落号不存在 → 记 `unknown_ids`；同一段两个不同译文 → 记 `conflicting_ids` 并保留先到的那个。两者都不静默通过。

**答案文件形状**

```json
{"batch": 3, "translations": {"p041": "……", "p042": "……"}}
```

## 3. 核验 — `verify.py`

见 `references/verification-catalog.md`。核验不通过不是失败，而是回修输入。

## 4. 组装 — `assemble.py`

`bilingual.md` 的块格式：

```
**[p032]** · 正文 / body · §3.4 Embeddings and Softmax · p.5

**EN** Similarly to other sequence transduction models, we use learned embeddings ...

**ZH** 与其他序列转导模型相同，我们使用学习到的嵌入 ...
```

- 被切断的段显示 `> ⤴ 接上段` / `> ⤵ 转下段`。
- 保留原文的段标注「保留原文 / kept verbatim」，并把 `**ZH**` 写成「同上」，**不伪造译文**。
- 文末附术语表、提取告警、不确定项。

## 5. 契约 — `emit_result.py`

见 `references/output-contract.md`。

## 产物目录约定

```
/app/work/            # 过程
  segments.json  source.md  terms.candidates.json  terms.json  glossary.json
  batches/  translations.json  verify.json  verify.md  assembly.json
  out/ bilingual.md  translation.md  terminology.md
/app/output/          # 最终
  result.json  bilingual.md  translation.md  terminology.md  verify.md
```

`result.json` 里的 `deliverables` 指向 `/app/output/` 下的真实文件；路径为空说明该产物没生成。
