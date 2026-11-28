# 真实运行证据 / Run evidence

三个本地实跑（**不是**评测平台的固定案例；平台的 3 个案例在运行时注入，本地不可获取）。每一例都保留了完整产物：`bilingual.md`、`translation.md`、`terminology.md`、`verify.md/json`、`result.json`。

| 例 | 文献 | 输入形态 | 段落 / 可译 | 覆盖率 | 逐段通过 | 阻断 / 警告 | 术语一致率 | 契约键 |
|---|---|---|---|---|---|---|---|---|
| caseA | Attention Is All You Need（arXiv:1706.03762） | 双栏 PDF，15 页 | 228 / 115 | 100% | 115/115 | 0 / 0 | 100% | 7/7 |
| caseB | RoFormer / RoPE（arXiv:2104.09864） | 双栏 PDF，数学密集 | 355 / 169 | 100% | 168/169 | 0 / 1 | 98.8% | 5/5（键名不同） |
| R2 | 自造 Markdown 短文 | `case.json` 内联正文 | 5 / 3 | 100% | 3/3 | 0 / 0 | 100% | 5/5（数组式契约） |
| R1 | 自造无文字层 PDF | 3 页扫描件 | 0 | — | — | 如实拒绝 | — | — |

## caseA — Attention Is All You Need

```
status=success segments=228 translatable=115 batches=10 chars=36341
verify: pass coverage=1.0 clean=115/115 blockers=0 warnings=0
         numbers_checked=191 citations_checked=46 terminology_consistency=1.0
```

处置记录：
- 45 条参考文献、16 个表格数值块、40 个图内文字块、5 处公式片段判为 `translate: false`（保留原文）。
- 术语表 50 条，含 `sub-layer`←`sub-layers/sublayer` 等变体归并。
- **核验抓到的真实缺陷**：`p046` 原文 "identical to our algorithm, **except for** the scaling factor" 被译成"唯一的不同在于"，`except` 的排除语义丢失 → `negation_lost` blocker → 回修后通过。这条是"核验真的在起作用"的直接证据。
- 术语漂移一处：`p049` 把 `dimension` 译成"维"而非锁定的"维度" → `glossary_term_missing` → 回修。

## caseB — RoFormer（数学密集，另一种版式）

```
status=success segments=355 translatable=169 batches=11 chars=43812
verify: pass coverage=1.0 clean=168/169 blockers=0 warnings=1
         numbers_checked=362 citations_checked=77 terminology_consistency=0.988
```

处置记录（这一例暴露的问题最多，也最有用）：
- PDF 把行间公式切成碎片（`Θ,m)⊺Rd`、`where Rd`），初版被当成正文送去翻译。加入"公式片段"判据后 32 个块转为保留原文。
- 初版术语表把 `embedding`→嵌入、`pre-trained language model`←`PLMs`、`masked language modeling`←`MLM` 一起锁定，导致 13 个段落被判术语缺失——实际是**过度锁定**：`position embedding` 已锁为"位置编码"，`PLMs`/`MLM` 作为缩写本应保留。已按 `terminology-policy.md` 的规则收缩（见下）。
- 术语表收缩后仍剩 1 个 warning（`p072` 多出一个"2"），属可接受的代表性差异，保留在报告里而不是抹平。

## 两例共同验证到的机制

| 机制 | 证据 |
|---|---|
| 术语表被真正执行 | caseA `sub-layer` 3 段、caseB `RoPE`/`旋转位置编码` 全篇统一；两例均出现被核验抓出的术语漂移并回修 |
| 数值/单位守恒 | 合计比对 553 个数字、123 个引用标记；`28.4`→`28`、`[8]` 删除在 `selftest.py` 中必然被抓 |
| 否定与限定守恒 | caseA `p046` 的 `except` 丢失被拦下；caseB `p333` 的 `limited` 由"限制"满足（限定词与否定词分开判定） |
| 跨页/跨栏续段 | caseA 3 处跨页合并、14 处续段标记；caseB 续段链 `p030→p031→p032` 在分批时携带上下文 |
| 保留原文块不被改写 | 两例共 109 + 186 个 `translate:false` 块，`verbatim_altered` 可拦下擅自翻译 |
| 契约动态回填 | caseA 七个语义键、caseB 五个不同名键、R2 五个数组式键，全部 0 unmapped |

## R1 — 无文字层 PDF（有意制造的失败）

```
status=no_text_layer segments=0 exit=4
warnings: page 1..3: only 0 characters extracted; treated as a scanned or image-only page
uncertainty: page 1..3: content not covered; no OCR fallback
```

本 Skill **不做 OCR**，也不编造译文。产物里 `status=no_text_layer`、逐页列出缺文本页，`result.json` 的 `status` 为 `partial`（若分段完全失败则 `failed`）。

## R2 — 异常契约与内联正文

`case.json` 用 `caseId`/`from`/`to`/`file`/`terms`/`outputContract`（数组式）+ `document.content` 内联 Markdown：
- `resolve_case` 全部识别，`target_language` 由 `"Chinese"` 归一为 `zh`；
- 输出契约的五个键 `paragraphs/target_text/glossary/checks/notes` 全部映射成功，0 unmapped；
- 参考文献块 `[1] A. Author...` 判为 `translate: false` 保留原文；
- 行内公式 `${R}_{\mathrm{sh}}$`、`Eq. (2)`→`式 (2)`、`Table 1`→`表 1`、`(Liu et al., 2021)`→`（Liu 等，2021）` 全部通过核验。

## 术语表收缩记录（caseB，可复现）

| 条目 | 初版 | 改后 | 原因 |
|---|---|---|---|
| `embedding` | → 嵌入 | 删除 | 与 `position embedding`→位置编码 冲突；通用词过度锁定 |
| `pre-trained language model` | 变体含 `PLMs` | 仅收全称 | 缩写 `PLMs` 在译文中保留是正确做法 |
| `masked language modeling` | → 掩码语言建模，变体含 `MLM` | → 掩码语言模型，去掉 `MLM` | 同上 |
| `query`/`key`/`value` | → 查询/键/值 | 删除 | `key` 在英语里也作普通形容词（"the key idea"） |
| `generalization` | 变体含 `generalize` | 仅收名词形 `generalisation` | 动词"推广"与名词术语不同义 |
