# 术语表策略 / Terminology policy

术语一致性是本题最容易被"写在提示里但没执行"的地方。本 Skill 的做法是：术语表是**数据文件**，由脚本锁定与核验，模型的每个批次都会拿到当批命中的锁定条目。

## 字段

```json
{
  "en": "sub-layer",
  "zh": "子层",
  "source_variants": ["sub-layers", "sublayer", "sublayers"],
  "zh_variants": ["子图层"],
  "first_at": "p032",
  "authoritative": false
}
```

| 字段 | 作用 | 核验时怎么用 |
|---|---|---|
| `en` | 规范英文写法 | 与 `source_variants` 一起构成"原文是否出现该术语"的匹配式（带词边界，`self-attention` 不会误触发 `attention`） |
| `source_variants` | 原文里的其他写法 | 同上，全部折叠到**同一个**中文名 |
| `zh` | 唯一中文名 | 出现在该术语的每一个可译段里，否则计入覆盖缺口 |
| `zh_variants` | **禁止**使用的其他译法 | 一旦在译文出现即 blocker |
| `first_at` | 首现段号 | 供人工抽查；不参与判定 |
| `authoritative` | 来自 `case.json` 的 `terminology` | 不得被模型改写 |

## 三条锁定规则

`glossary.py lock` 会拒绝：

1. **有 `en` 没 `zh`** —— 术语表无法执行等于没有术语表。
2. **一个中文名分给两个术语** —— 映射不可逆，术语失去区分力。
3. **术语重复** —— 同一 `en` 出现两次，覆盖率统计会失真。

`--allow-untranslated` 可放行第 1 条，仅在"要做双语对照但暂时没有中文名"时使用；放行会在 `glossary_term_unlocked` 里留 blocker，属于有意留痕，不是绕过。

## 该锁什么，不该锁什么

**该锁**：领域概念（`self-attention`、`multi-head attention`、`scaled dot-product attention`）、结构组件（`encoder`/`decoder`/`sub-layer`/`feed-forward network`/`residual connection`/`layer normalization`/`positional encoding`）、训练要素（`label smoothing`/`beam search`/`warmup`/`learning rate`）、需要固定形态的缩写（`BLEU`/`WMT`/`GPU`/`RNN`/`ConvS2S`/`FLOPs`）、`case.json` 显式给定的术语。

**不要锁**：`section`、`function`、`information`、`development`、`quality`、`structure`、`performance` 这类通用词。

过度锁定有两个直接后果：

1. 译文僵硬——`function` 在「attention function」里是「函数」，在「functional form」里是「形式」，锁死一个译名必然有一处错。
2. 核验噪声——通用词出现频率高，覆盖缺口会被大量无关段落填满，真正的术语漂移反而被淹没。

判断标准：**这个词是不是这篇文献的领域概念？** 不是就不锁。

## 缩写与自译名

缩写保持英文形态时，`zh` 就写它自己（`BLEU` → `BLEU`）。这不是空操作：它让核验能确认「缩写没有被展开成中文」「没有被换成别的写法」。

## 变体登记

`zh_variants` 是唯一能自动抓到"同一术语两种译法"的手段，因为脚本无法穷举所有中文表达。使用方式：

1. 翻译过程中发现某个术语容易写成第二个名字（如 `representation` 容易被写成「表示」或「表征」），把不采用的那个登记为 `zh_variants`。
2. 核验命中后全文替换为锁定译名。
3. 若发现锁定的译名本身不合适，改 `zh` 并重新 `lock`——**改表，不要让译文各行其是**。

## 与其他资源的关系

- `glossary.py table` 导出的 `terminology.md` 直接进双语稿附录，读者可复核每个英文术语对应哪个中文名、哪些写法被明确排除。
- 术语表是跨稿件可复用的资产：同一研究方向的多篇文献可以共用同一张表，`lock` 的重复检测会阻止漂移。
