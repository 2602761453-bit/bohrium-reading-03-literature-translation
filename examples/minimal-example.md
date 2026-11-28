# 最小调用示例 / Minimal example

> ⚠️ 本文件是**接口与流程示意**，不是任何正式测试案例，也不含正式案例答案。
> 输入是自造的两段短文，输出只截取关键片段。

## 1. 输入（示例）

`demo-input/case.json`：

```json
{
  "case_id": "demo-001",
  "target_language": "zh",
  "text": "The probe was heated to 300 °C for 2 h under argon [7]. The yield was 87.5 %, which is higher than the 72.1 % reported previously [8].\n\nFigure 2 shows that the conversion does not increase beyond 300 °C, and it is only stable in the absence of oxygen.",
  "terminology": {"probe": ["探针"], "yield": []},
  "output_contract": {
    "bilingual_alignment": "段落级对照",
    "translation": "译文",
    "terminology": "术语表",
    "verification": "核验结果",
    "status": "运行状态"
  }
}
```

## 2. 调用

```bash
python scripts/segment.py --case-json demo-input/case.json --out work/segments.json --md work/source.md
python scripts/glossary.py extract --segments work/segments.json --case-terms demo-input/case.json \
    --out work/terms.candidates.json
# 填 zh 后：
python scripts/glossary.py lock --glossary work/terms.json --out work/glossary.json
python scripts/translate_io.py split --segments work/segments.json --glossary work/glossary.json \
    --outdir work/batches
python scripts/translate_io.py merge --batches work/batches --segments work/segments.json \
    --out work/translations.json
python scripts/verify.py --segments work/segments.json --translations work/translations.json \
    --glossary work/glossary.json --out work/verify.json --md work/verify.md
python scripts/assemble.py --segments work/segments.json --translations work/translations.json \
    --glossary work/glossary.json --verify work/verify.json --outdir work/out
python scripts/emit_result.py --case-json demo-input/case.json --workdir work --out work/out/result.json
```

## 3. 示意输出（示例，非真实结果）

`segment.py`：

```
status=success segments=2 translatable=2 batches=1 chars=352
```

`segments.json` 的两段（节选）：

```json
{
  "id": "p001",
  "kind": "paragraph",
  "section": "",
  "pages": [1, 1],
  "translate": true,
  "shift": {
    "numbers": ["300", "2", "7", "87.5", "72.1", "8"],
    "citations": ["[7]", "[8]"],
    "crossrefs": [],
    "formulas": []
  }
}
```

`translate_io.py split` 生成的 `work/batches/batch_01.json`（节选）：

```json
{
  "batch": 1,
  "instructions": ["Translate every segment in `segments` into the target language.", "..."],
  "glossary": [{"en": "probe", "zh": "探针", "zh_variants_forbidden": []},
               {"en": "yield", "zh": "产率", "zh_variants_forbidden": ["收率"]}],
  "segments": [{"id": "p001", "text": "The probe was heated to 300 °C for 2 h under argon [7]. ..."}]
}
```

译文答案 `batch_01.answer.json`（示例）：

```json
{"batch": 1, "translations": {
  "p001": "探针在氩气气氛下于 300 °C 加热 2 h [7]。产率为 87.5 %，高于此前报道的 72.1 % [8]。",
  "p002": "图 2 表明，超过 300 °C 后转化率不再升高，且该体系仅在无氧条件下稳定。"
}}
```

`verify.py`：

```
status=pass coverage=1.0 clean=2/2 blockers=0 warnings=0
```

`bilingual.md`（节选）：

```markdown
**[p001]** · 正文 / body · §— · p.1

**EN** The probe was heated to 300 °C for 2 h under argon [7]. The yield was 87.5 %, which is
higher than the 72.1 % reported previously [8].

**ZH** 探针在氩气气氛下于 300 °C 加热 2 h [7]。产率为 87.5 %，高于此前报道的 72.1 % [8]。
```

`result.json`（节选）：

```json
{
  "case_id": "demo-001",
  "status": "success",
  "unmapped_contract_keys": [],
  "deliverables": {
    "bilingual_md": "work/out/bilingual.md",
    "translation_md": "work/out/translation.md",
    "terminology_md": "work/out/terminology.md"
  },
  "verification": {"status": "pass", "stats": {"blockers": 0, "coverage": 1.0}}
}
```

## 4. 这个示例想说明什么

1. **全程无网络、无随机性**：同一份 `case.json` 每次得到同一组段落号。
2. **数字与引用是被验证的**：把 `87.5` 写成 `87` 会得到 `number_mismatch`；删掉 `[8]` 会得到 `citation_missing`。
3. **否定是守恒的**：把「不再升高」译成「升高」会得到 `negation_lost`。
4. **契约键是动态的**：这里 `output_contract` 有 5 个键，换一个案例换成别的键名，`emit_result.py` 仍然能按别名回填；填不上的会写进 `unmapped_contract_keys`。
5. **表格/参考文献不会被"翻译"**：本例没有这类段落；真实文献里它们会被标为 `translate: false` 并在双语稿中标注「保留原文」。
