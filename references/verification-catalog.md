# 核验项目录 / Verification catalogue

`verify.py` 逐段比对原文与译文。每一项都写明：触发条件、级别、典型误报、正确修法。级别只有两种：`blocker`（`status=fail`，必须修）与 `warning`（记录但不阻断）。

核验的逻辑不是"译文好不好"，而是**原文里必须活下来的东西有没有活下来**。

## 覆盖类

### `coverage_missing` — blocker

**触发**：`segments.json` 中 `translate: true` 的段，在 `translations.json` 里没有非空译文。

**修法**：补译。不要用 `--allow-partial` 把 blocker 降级后宣称完成；部分完成要在 `status` 与 `uncertainty` 里写明。

### `coverage_unknown_id` — blocker

**触发**：译文里出现 `segments.json` 不存在的段落号。

**原因**：批处理时手写编号、跨批合并错位、或对不存在的段自造译文。

**修法**：回到 `batches/` 核对真实 id；`merge` 的 `unknown_ids` 会列出全部可疑键。

### `duplicate_target` — blocker

**触发**：两个不同段落得到完全相同的译文（长度 > 40 字符）。

**原因**：其中一段没真译，直接复制了上一段。

## 数值与单位

### `number_mismatch` — blocker（数字丢失）/ warning（多出数字）

**触发**：数字多重集不等。数字按 `(?<![\w.])\d+…(?![\w])` 抽取，所以 `P100`、`3.5e-5`、`1,024`、`28.4` 都会被正确识别；句末句点会被归一化掉。

**典型误报**：中文序数「第 3 节」而原文是 `Section 3` —— 两侧都含 3，正常。若原文写 `three` 而译文写 `3`，会判为多出数字，属可接受误报，记入 `uncertainty`。

**修法**：逐段按 `missing_in_target` 回填。不要为了"通顺"把 28.4 写成「二十八点四」——数字必须保留阿拉伯数字形态。

### `unit_mismatch` — blocker

**触发**：单位符号（`%`、`ms`、`GB`、`kDa`、`°C`、`mol/L`、`µL`…）在译文里丢失。

**规则**：单位符号**不翻译**。`8 GPUs` → `8 块 GPU` 保留 `GPU`；`12 hours` → `12 小时` 属正常（`hours` 不在单位符号表内，不会被抽取）。

## 引用与交叉引用

### `citation_missing` — blocker

**触发**：方括号引用 `[12]`、`[3, 4]`、`[5–7]` 的多重集不等。

**说明**：方括号引用是语言中立的，必须原样、原位保留。作者-年份式引用（`(Doe et al., 2019)`）会中文重排为「（Doe 等，2019）」，因此只校验括号内年份是否存在（`citation_year_missing`，warning），年份本身已由数字检查覆盖。

### `crossref_missing` — warning

**触发**：`Figure 3` / `Table 2` / `Eq. (4)` / `Section 5.1` 与对应中文形态的**规范化标识**不一致。两侧都归一到 `<kind>:<number>`，所以 `Figure 3` ↔ `图 3`、`Table 2` ↔ `表 2`、`Section 5.1` ↔ `第 5.1 节` 都算一致。

**修法**：译文里保留编号，只翻译"图/表/式/节"这个词。把 `Figure 3` 译成「上图」会丢失标识，判为不一致。

## 公式

### `formula_changed` — blocker

**触发**：`$...$`、`\(...\)` 形式行内公式在译文中不是逐字节存在。

**修法**：公式整段复制。中文行文里可以前后加字，但不能改公式内部。

## 语义守恒

### `negation_lost` — blocker

**触发**：原文含否定/限定标记（`not/no/never/none/cannot/without/neither/only/unless/except/fail/limited/rarely`），但去掉中文里的**假否定词**后译文不再含任何否定形态（`不/无/未/非/没/仅/只/除非/除/不能/无法/不会/拒绝/罕/难以/缺乏/排除`）。

**为什么去掉假否定词**：`不同`（different）、`不断`、`不少`、`不但` 里的「不」不构成否定。若不剔除，「与循环模型不同……需要顺序计算」会因为有「不同」而躲过检查——这是自测里专门验证过的场景。

**修法**：这不是"要不要保留语气"的问题。相关性写成因果、`suggest` 升级成 `demonstrate`、否定句变肯定句，都是对原文主张的篡改。

### `untranslated` — blocker

**触发**：段落 ≥ 12 词且译文里 ≥ 75% 的字母是拉丁字母。

**说明**：中文汉字在 `str.isalpha()` 下也为真，所以该比例是「英文字母 / 全部字母」，中文段落不会误判。

## 保留原文

### `verbatim_altered` — blocker

**触发**：`translate: false` 的段（`reference` / `table_row` / `figure_text` / `equation` / `front_matter`）被填了与原文不同的译文。

**说明**：参考文献要能逐条对上原文编号；表格数值被"翻译"一次就永久失真；图内文字是图像的一部分。这些一旦改写，双语稿的引用核对就断了。

## 术语

### `glossary_term_missing` — blocker（覆盖率 < 70%）/ warning

**触发**：术语在 N 个可译段出现，而锁定的中文名在其中 M 段缺席。

**说明**：缺席率 > 30% 判 blocker。缺席可能有两种原因：被改写成第二个译名，或整句被意译掉了。两种都要修。

### `glossary_term_variant` — blocker

**触发**：译文里出现该术语 `zh_variants` 中登记过的禁止译法。

**修法**：全文替换为锁定译名。这是"术语表真的被执行"的硬证据——不是提示里写了，而是脚本抓到了违规实例。

### `glossary_term_unlocked` — blocker

**触发**：术语表里有 `zh` 为空的条目。

**说明**：没有中文名的术语无法约束任何东西，等于放行任意译法。

## 长度

### `length_ratio` — warning

**触发**：原文 ≥ 200 字符且 `len(译文)/len(原文)` 落在 `[0.25, 1.60]` 之外。

**用途**：抓整段漏译（过短）与自行扩写/加解释（过长）。中文相对英文一般 0.3–0.6，超出范围值得人看一眼。

## 自测

```bash
python scripts/selftest.py --verbose
```

10 条护栏：一条"干净译文必须全过"，六条"注入单一缺陷必须被抓到"，两条"术语表必须被拒绝"，一条交叉引用丢失。任何修改 `verify.py` / `glossary.py` / `tl_common.py` 后必须全 PASS。
