# 复现/运行报告 / Run report

作品：`literature-bilingual-translation` —— Bohrium「阅读03｜文献翻译」参赛 Skill。
提交形态：**Skill 本体 + 真实运行产物 + 轨迹**。评测方把 Skill 安装到 `/skills/weekly-skill`，用官方 DSH 跑固定案例；本报告只记录**本地真实跑过的三例**与它们的处置过程。

## 方法（七步，脚本确定性 + 模型只做语言）

1. `segment.py` 分段：多栏阅读顺序 → 跨页/跨栏续段合并 → 标题/题注/参考文献/表格数值/图内文字/公式分类 → 每段抽守恒要素（数字、单位、公式、引用、交叉引用）。
2. `glossary.py extract` 提候选术语（缩写定义对、领域词尾、复合词、`case.json` 给定项）。
3. 人工/模型给每个术语填唯一中文名 → `glossary.py lock` 冻结（拒绝空译名、一名多词、重复术语）。
4. `translate_io.py split` 按字符预算切批，每批附**当批命中的锁定术语**与**前后文**（`prev_context`/`next_context`，仅续段时）。
5. 逐批翻译 → `translate_io.py merge` 合并（拒绝未知段落号、报告冲突）。
6. `verify.py` 13 类逐段核验 → 有 blocker 回修 → 重跑（最多 3 轮）。
7. `assemble.py` 组装双语对照稿 → `emit_result.py` 按 `case.json` 的 `output_contract` 动态回填 `result.json`。

## 结果

| 例 | 文献 | 段落/可译 | 覆盖率 | 逐段通过 | 阻断/警告 | 术语一致率 | 契约键 |
|---|---|---|---|---|---|---|---|
| caseA | Attention Is All You Need（arXiv:1706.03762，15 页双栏） | 228 / 115 | 100% | 115/115 | 0 / 0 | 100% | 7 / 7 |
| caseB | RoFormer / RoPE（arXiv:2104.09864，数学密集） | 355 / 169 | 100% | 168/169 | 0 / 1 | 98.8% | 5 / 5 |
| R2 | 自造 Markdown（异常契约、内联正文） | 5 / 3 | 100% | 3/3 | 0 / 0 | 100% | 5 / 5 |
| R1 | 自造无文字层 PDF（3 页扫描件） | 0 | — | — | 如实拒绝 | — | — |

核验器自测：`selftest.py` **10/10 护栏**通过（1 条干净译文必须全过、6 条注入单一缺陷必须被抓、2 条术语表必须被拒绝、1 条交叉引用丢失）。

## 核验实际抓到的缺陷（不是假设）

| 例 | 段落 | 问题 | 检查项 | 处置 |
|---|---|---|---|---|
| caseA | p046 | 原文 "identical to our algorithm, **except for** the scaling factor" 译成"唯一的不同在于"，排除语义丢失 | `negation_lost` blocker | 回修为"除缩放因子…之外" |
| caseA | p049 | `dimension` 译成"维"而非锁定的"维度" | `glossary_term_missing` | 回修为"维度" |
| caseB | 32 个块 | 行间公式被 PDF 切成碎片（`Θ,m)⊺Rd`）当成正文送译 | `untranslated` blocker | 新增"公式片段"判据，转为保留原文 |
| caseB | 13 个段落 | 术语表把 `embedding`/`PLMs`/`MLM` 过度锁定，误报术语缺失 | `glossary_term_missing` | 收缩术语表（见下） |
| caseB | p072 / p333 | `Unlikely`（意为"与此不同"）被误判为否定；`limited` 无对应词 | 误报 | 否定词与限定词分开判定，`限制/局限` 计入限定词 |

## 术语表收缩记录（可复现的判断）

| 条目 | 初版 | 改后 | 原因 |
|---|---|---|---|
| `embedding` | → 嵌入 | 删除 | 与 `position embedding`→位置编码 冲突；通用词过度锁定 |
| `pre-trained language model` | 变体含 `PLMs` | 只收全称 | 缩写 `PLMs` 在译文保留是正确做法 |
| `masked language modeling` | → 掩码语言建模，变体含 `MLM` | → 掩码语言模型，去掉 `MLM` | 同上 |
| `query`/`key`/`value` | → 查询/键/值 | 删除 | `key` 也作普通形容词（"the key idea"） |
| `generalization` | 变体含 `generalize` | 只收 `generalisation` | 动词"推广"与名词术语不同义 |

## 保真与边界

- **保留原文**：参考文献、表格数值块、图内文字、公式。两例共 109 + 186 个 `translate:false` 块；擅自翻译会被 `verbatim_altered` 拦下。
- **不做的事**：不 OCR（无文字层直接 `no_text_layer`）、不重建公式 LaTeX、不重建表格结构。
- **诚实性**：`verify.py` 未通过时 `result.json` 的 `status` 为 `partial` 并写明 blocker 数；契约键填不上写进 `unmapped_contract_keys`，不编造。

## 环境

- Python 3.9+，仅 PDF 需要 PyMuPDF（本机 2.2）
- 无网络调用；脚本确定性，同一输入字节得到同一组段落号
- 单篇 15 页论文：11 批翻译请求、≈36k 源字符

---

## 作品公开链接 / Public repository

https://github.com/2602761453-bit/bohrium-reading-03-literature-translation

（Skill 入口 SKILL.md；真实运行产物在 esults/；本仓库可直接匿名访问。）