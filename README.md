# literature-bilingual-translation

科研文献的**可核验双语翻译** Skill。给一篇真实论文（PDF / Markdown / LaTeX / 纯文本），产出一份段落级双语对照稿，外加一份机器可读的核验报告：术语全篇锁定、数字与单位守恒、引用与图表编号可对、否定与限定条件不丢，每段译文都能指回原文页码与段落。

> Bohrium Playground「阅读03｜文献翻译」参赛作品。被测对象是 **Skill 本身**（评测方把它装到 `/skills/weekly-skill`，用官方 DSH 跑固定案例），因此本仓库交付 Skill 与真实运行证据，不交付预先写好的案例答案。

## 目录

```
SKILL.md                       # Skill 入口（Agent 加载时读取）
usage-and-method.md                # 完整调用步骤、关键方法、失败处理、自查
scripts/                       # 8 个确定性脚本（Python 3.9+，仅 PDF 需 PyMuPDF）
  segment.py                   #   分段 + 多栏阅读顺序 + 跨页续段 + 守恒要素抽取
  glossary.py                  #   术语候选提取 / 锁定 / 强制执行核验
  translate_io.py              #   分批（携带上下文）+ 合并（拒绝错位）
  verify.py                    #   13 类逐段核验
  assemble.py                  #   双语对照稿组装
  emit_result.py               #   按 output_contract 动态回填 result.json
  tl_common.py                 #   输入探测、清洗、守恒要素正则
  selftest.py                  #   10 条护栏自测（改核验逻辑后必跑）
references/                    # 方法文档（流程 / 核验目录 / 术语策略 / 契约适配）
examples/
  minimal-example.md           # 最小输入、调用与示意输出（明确标注为示例）
  runs.md                      # 三例真实运行证据与处置记录
results/                       # 真实运行产物（双语稿、核验报告、result.json）
```

## 快速开始

```bash
python scripts/selftest.py                       # 先确认护栏有效：10/10 PASS

python scripts/segment.py --case-json /input/case.json \
    --out work/segments.json --md work/source.md
python scripts/glossary.py extract --segments work/segments.json --out work/terms.candidates.json
#   → 给每个术语填一个中文名（zh），写成 work/terms.json
python scripts/glossary.py lock --glossary work/terms.json --out work/glossary.json
python scripts/translate_io.py split --segments work/segments.json \
    --glossary work/glossary.json --outdir work/batches
python scripts/translate_io.py merge --batches work/batches \
    --segments work/segments.json --out work/translations.json
python scripts/verify.py --segments work/segments.json --translations work/translations.json \
    --glossary work/glossary.json --out work/verify.json --md work/verify.md
python scripts/assemble.py --segments work/segments.json --translations work/translations.json \
    --glossary work/glossary.json --verify work/verify.json --outdir out
python scripts/emit_result.py --case-json /input/case.json --workdir work --out out/result.json
```

## 设计要点

1. **脚本做机械的事，模型只做语言的事。** 分段、术语冻结、数值守恒扫描、覆盖率统计都是确定性的；同一输入字节永远得到同一组段落号，便于重跑、回修与定位。
2. **术语表是数据，不是提示。** 每批只拿到当批命中的锁定条目；`verify.py` 逐段检查锁定译名是否真的出现、禁止译法是否出现。术语表若填不全或一名多词，`lock` 直接拒绝。
3. **核验器自身有测试。** `selftest.py` 用一份干净译文 + 六份注入单一缺陷的译文 + 两条应被拒绝的术语表，确认每条护栏在该响的时候响、该静的时候静。
4. **契约不硬编码。** `output_contract` 的键名逐案例探测并映射；映射不上的写进 `unmapped_contract_keys`，不编造内容。
5. **宁可如实拒绝，也不编造。** 无文字层 PDF 返回 `no_text_layer`；不做 OCR、不重建公式 LaTeX、不翻译表格数值。

## 真实运行结果

| 文献 | 段落/可译 | 覆盖率 | 逐段通过 | 阻断 | 术语一致率 |
|---|---|---|---|---|---|
| Attention Is All You Need（arXiv:1706.03762） | 228 / 115 | 100% | 115/115 | 0 | 100% |
| RoFormer / RoPE（arXiv:2104.09864） | 355 / 169 | 100% | 168/169 | 0 | 98.8% |
| 自造 Markdown（异常契约、内联正文） | 5 / 3 | 100% | 3/3 | 0 | 100% |
| 无文字层 PDF（3 页扫描件） | 0 | — | — | 如实拒绝 | — |

核验器自测：**10/10 护栏通过**。细节与处置记录见 [`examples/runs.md`](examples/runs.md)，原始产物在 `results/`。

## 依赖与环境

- Python 3.9+（脚本仅用标准库）
- PDF 输入需要 PyMuPDF：`python -m pip install pymupdf`
- 无网络调用，无外部服务依赖

## 许可

MIT，见 [LICENSE](LICENSE)。
