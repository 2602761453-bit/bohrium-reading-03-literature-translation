# 文献双语翻译 Skill —— 使用与方法说明

- **Skill 名称**：`literature-bilingual-translation`
- **版本**：1.0.0
- **入口**：`SKILL.md`（Agent 加载时读取）；可执行件在 `scripts/`
- **语言方向**：默认英→中，可通过 `case.json` 的 `target_language` 指定目标语言
- **依赖**：Python 3.9+；PDF 输入需要 PyMuPDF（`python -m pip install pymupdf`）。其余仅用标准库，无网络调用

## 1. 这个 Skill 解决什么问题

科研论文翻译的难点不在"能不能翻"，而在**翻了之后还能不能核**：

| 常见失败 | 本 Skill 的对应机制 |
|---|---|
| 同一术语在摘要、正文、图注里三种译法 | 术语表是数据文件，`glossary.py lock` 冻结，`verify.py` 逐段强制 |
| 长文被截断，跨页/跨栏段落漏译或重复 | 分段器合并跨页续段并标 `continues_prev/next`，分批时携带前后文 |
| 数字、单位、引用编号被改动 | 每段抽取 `shift`（数字/公式/引用/交叉引用），核验时多重集比对 |
| 否定与限定条件丢失（"except for" 被译没） | 否定标记守恒检查，且剔除「不同/不断」这类假否定词 |
| 译文好但无法指回原文 | 每段 `[pXXX] + 章节 + 页码`，`evidence` 附原文 sha256 |
| 输出字段对不上平台契约 | `output_contract` 动态回填，不硬编码键名 |

## 2. 环境与输入

### 输入形态（按优先级自动探测）

```
/input/case.json      # 案例输入；字段名每个案例可能不同
/input/task.md        # 人读的任务说明
/input/*.pdf|md|tex   # 随附材料
```

`case.json` 里可识别的字段（不区分大小写，逐个探测）：

| 用途 | 可识别键名 |
|---|---|
| 案例号 | `case_id`, `caseId`, `id`, `task_id` |
| 正文 | `text`, `source_text`, `manuscript`, `paper`, `content`, `document`, `body`, `full_text`, `abstract`, `markdown`, `latex` |
| 文件 | `path`, `file`, `pdf`, `pdf_path`, `source_path`, `url` |
| 目标语言 | `target_language`, `target_lang`, `to`（`zh`/`en`/`ja`/`ko`/`de`/`fr`/`ru`/`es` 及中文名均可） |
| 契约 | `output_contract`, `outputContract`, `contract`, `required_outputs` |
| 术语 | `terminology`, `glossary`, `terms`, `term_table` |

`case.json` 找不到材料时，自动取输入目录第一个 `.pdf/.md/.txt/.tex`，并在 `notes` 里写明这次回退。

### 依赖检查

```bash
python -c "import pymupdf; print(pymupdf.__doc__ or 'pymupdf ok')"
```

## 3. 完整调用步骤

以"一篇 PDF 文献 + 一个 case.json"为例。所有命令在工作目录下执行，脚本路径相对于 Skill 根目录。

```bash
# 工作目录
mkdir -p /app/work /app/output

# ① 分段：得到段落号、页码、章节、守恒要素
python scripts/segment.py --case-json /input/case.json \
    --out /app/work/segments.json --md /app/work/source.md

# ② 提候选术语
python scripts/glossary.py extract --segments /app/work/segments.json \
    --case-terms /input/case.json --out /app/work/terms.candidates.json

# ③ 给术语填中文名（人工或模型），写入 /app/work/terms.json，然后锁定
python scripts/glossary.py lock --glossary /app/work/terms.json \
    --out /app/work/glossary.json
python scripts/glossary.py table --glossary /app/work/glossary.json \
    --md /app/work/terminology.md

# ④ 切批 → 翻译 → 合并
python scripts/translate_io.py split --segments /app/work/segments.json \
    --glossary /app/work/glossary.json --outdir /app/work/batches
#    每个 batch_NN.json 翻成 batch_NN.answer.json
python scripts/translate_io.py merge --batches /app/work/batches \
    --segments /app/work/segments.json --out /app/work/translations.json

# ⑤ 核验（有 blocker 就回到 ④ 回修，最多 3 轮）
python scripts/verify.py --segments /app/work/segments.json \
    --translations /app/work/translations.json --glossary /app/work/glossary.json \
    --out /app/work/verify.json --md /app/work/verify.md

# ⑥ 组装双语对照
python scripts/assemble.py --segments /app/work/segments.json \
    --translations /app/work/translations.json --glossary /app/work/glossary.json \
    --verify /app/work/verify.json --outdir /app/output --report /app/work/assembly.json

# ⑦ 写 result.json（按 case.json 的 output_contract 动态回填）
python scripts/emit_result.py --case-json /input/case.json \
    --workdir /app/work --out /app/output/result.json
```

## 4. 每个脚本的输入 / 输出

| 脚本 | 输入 | 输出 | 关键行为 |
|---|---|---|---|
| `segment.py` | PDF/MD/LaTeX/TXT 或 `case.json` | `segments.json`（+ 可选 `source.md`） | 多栏阅读顺序、跨页续段合并、标题/题注/参考文献/表格/图内文字分类、守恒要素抽取 |
| `glossary.py extract` | `segments.json`（+ `case.json`） | `terms.candidates.json` | 缩写定义对、领域词尾、复合词、`case.json` 给定术语 |
| `glossary.py lock` | `terms.json` | `glossary.json` | 拒绝空译名、一名多词、重复术语 |
| `glossary.py check` | `glossary.json` + `segments.json` + `translations.json` | 术语覆盖报告 | 术语在每段是否用了锁定译名、是否出现禁止变体 |
| `glossary.py table` | `glossary.json` | `terminology.md` | Markdown 术语表，直接进双语稿附录 |
| `translate_io.py split` | `segments.json`（+`glossary.json`） | `batches/batch_NN.json` + `index.json` | 按字符预算切批，附前后文与 `must_survive` |
| `translate_io.py merge` | `batches/*.json` | `translations.json` | 拒绝未知段落号、报告冲突 id |
| `verify.py` | `segments.json` + `translations.json`（+`glossary.json`） | `verify.json` + `verify.md` | 13 类检查，blocker/warning 两级 |
| `assemble.py` | 上述 + `verify.json` | `bilingual.md`、`translation.md`、`terminology.md` | 逐段双语对照，保留原文块标注清楚 |
| `emit_result.py` | `case.json` + 工作目录 | `result.json` | 契约动态映射 + 通用字段 |
| `selftest.py` | 无 | 10 条护栏结果 | 修改核验逻辑后必跑 |

## 5. 关键方法（为什么这样做）

### 5.1 分段为什么必须确定性

段落号 `p000…` 是整条流水线的主键：分批、合并、核验、双语组装、证据定位全靠它。分段器不使用任何随机性，同一份输入字节永远得到同一组 id，因此**换人重跑、隔天重跑、增量回修**都不会错位。若输入本身变了（换版 PDF），id 会变，此时应按正文文本重新对齐已完成的译文，而不是重新翻一遍。

### 5.2 跨页/跨栏续段

多栏 PDF 会把一段话切成两段：左栏末尾 + 右栏开头，或页末 + 下页开头。判据是三条同时成立：上一段 ≥ 80 字符（排除标题）、上一段未以句末标点结束、且（上一段以逗号/连词结尾 或 下一段以小写字母开头 或 上一段以连字符结尾）。命中则合并成一段并把 `page_end` 记到下一页，同时标 `continues_prev/next`。

翻译时若一段仍被判为续段（例如跨两页太长无法合并），批次文件会附上前段末 320 字符与后段首 320 字符，要求接着译完而不是重新起句。

### 5.3 术语表要"能被执行"

术语表若只写在提示里，模型会在一百段之后漂移。本 Skill 把术语表变成**被脚本读取的数据**：

- 每个批次文件里只放**当批命中**的术语（约 24 条），模型不需要在长上下文里记住整张表；
- `verify.py` 对每个术语统计"原文出现该词的段"里有多少段的译文包含锁定中文名，覆盖率低于 70% 直接 blocker；
- 登记 `zh_variants` 后，出现第二译法立刻 blocker。

这也是自测里专门验证的场景：把「注意力」换成「关注度」，`glossary_term_variant` 必然触发。

### 5.4 数值守恒的边界

数字比对是**多重集相等**，不看位置。这样"较此前最佳提升 2 BLEU"译成"提升 2 BLEU，为此前最佳"仍然通过——位置可以调，值不能变。

已知的合法差异已显式处理：

- 原文 `eight GPUs` 译成 `8 块 GPU`：英文数词在原文出现时，对应数字不算"凭空多出"；
- 原文 `31st`：序数后缀先归一化再比较；
- 作者-年份引用 `(Doe et al., 2019)` 中文重排为「（Doe 等，2019）」：方括号引用严格比对，作者-年份只要求年份仍在括号内（年份本身已被数字检查覆盖）。

### 5.5 参考文献与表格为什么保留原文

参考文献的价值在于"能逐条对上原文编号"；表格数值被"翻译"一次就永久失真；图内文字是图像的一部分。三类统统一 `translate: false` 原样保留，并在双语稿里明确标注"保留原文"，**不伪造译文**。若契约要求译表格，属于有意越界，需要人工判断，`verify.py` 的 `verbatim_altered` 会拦下来提醒。

## 6. 失败处理

| 情况 | 表现 | 处置 |
|---|---|---|
| 扫描件、无文字层 | `segment.py` 退出码 4，`status=no_text_layer` | 如实上报，列出缺文本的页码；**不做 OCR** |
| 部分页无文本 | `status=partial`，`warnings[]` 列出页码 | 只处理有文本部分，`uncertainty` 写明缺页 |
| PDF 加密/损坏 | 退出码 4，`status=unreadable` | 上报失败原因，不猜内容 |
| 公式被抽成符号串 | 该段 `kind=equation`，`translate: false` | 保留原位，不重建 LaTeX |
| 参考文献无法解析条目 | 整块保留，逐块分段 | 引用编号可核即可 |
| 原文残缺/多语言混排 | 逐段标 `kind`，只译目标语言段 | `uncertainty` 说明 |
| 术语表被拒绝 | `glossary.py lock` 退出码 5，stderr 逐条列出 | 补中文名或消除重名后重锁 |
| 核验有 blocker | `verify.py` 退出码 6，`next_actions` 给修法 | 回修后重跑，≥3 轮仍未过则写进 `uncertainty` |
| 契约键填不上 | `emit_result.py` 记入 `unmapped_contract_keys` | 人工确认映射；`--strict` 下退出码 7 |
| 长文超预算 | `--batch-chars` 调小，分批推进 | `status_reason` 写进度 |

## 7. 自查方法

```bash
# 1) 核验器自身是否有效（改过 verify/glossary/tl_common 必跑）
python scripts/selftest.py --verbose      # 期望 10/10 guards behaved as expected

# 2) 一次真实运行是否合格
python -c "
import json
v=json.load(open('/app/work/verify.json',encoding='utf-8'))
s=v['stats']
print('status',v['status'],'coverage',s['coverage'],'clean',s['segments_clean'],'/',s['segments_translatable'])
print('blockers',s['blockers'],'warnings',s['warnings'],'terminology',s['terminology_consistency'])
assert v['status']=='pass' or s['blockers']==0
"

# 3) 产物是否齐全
python -c "
import json,os
r=json.load(open('/app/output/result.json',encoding='utf-8'))
print('case_id',r['case_id'],'status',r['status'],'unmapped',r['unmapped_contract_keys'])
for k,v in r['deliverables'].items():
    print(('OK ' if v and os.path.exists(v) else 'MISSING '),k,v)
"
```

人工终审清单（脚本查不了的部分）：

- [ ] 术语译名是否符合本领域习惯（脚本只保证一致，不保证最优）
- [ ] 长难句的指代对象与原文是否一致
- [ ] 图注与正文的因果关系是否被保留
- [ ] 表格保留数值原文是否是本次任务的预期
- [ ] 公式区域是否被误并入正文

## 8. 限制

1. **不做 OCR**。无文字层 PDF 直接如实拒绝，这是设计选择，不是缺陷。
2. **不重建公式**。PDF 抽出的公式是符号串，保留原文位置，不生成 LaTeX。
3. **不重建表格结构**。判为数值块的表格保留原文，不转成 Markdown 表格。
4. **术语一致性 ≠ 术语正确性**。脚本保证"同一术语同一译名"，译名是否最优需人工判断。
5. **核验查守恒不查文采**。`verify.py` 不评价译文是否通顺、是否地道。
6. **最多识别 3 栏**。竖排、右向左版面未验证；加密 PDF 直接失败。
7. **id 会随分段规则变化**。升级分段器后旧译文需按文本重新对齐。

## 9. 维护

| 改动对象 | 必须做的事 |
|---|---|
| `verify.py` / `glossary.py` / `tl_common.py` | 跑 `selftest.py`，10/10 PASS 才允许交付 |
| `segment.py` 分段规则 | 用同一篇 PDF 重跑，确认段落数、可译数、`kind` 分布的变化是有意的 |
| `references/terminology-policy.md` | 术语锁定规则唯一出处，改这里即全局生效 |
| Skill 版本号 | 改 `tl_common.VERSION`，并在 `result.json` 的 `skill.version` 体现 |
| 新增契约别名 | 改 `emit_result.CONTRACT_ALIASES`，并补一条最小示例 |

**已知的坑**：不要在 Windows PowerShell 里用 `Get-Content -Raw` + `Set-Content` 读写本 Skill 的脚本。PowerShell 5.1 默认按本地代码页解码，会把 UTF-8 里的中文（如正则里的 `。！？`、`©`）写成乱码。用编辑器或 Python 写文件。
