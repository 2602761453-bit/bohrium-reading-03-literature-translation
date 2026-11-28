# ROFORMER：带有旋转的增强型 TRANSFORMER

- 原文 / source: `roformer-2104.09864.pdf` · 14 页 / pages
- 段落 / segments: 355 · 可译 / translatable: 169
- 生成工具 / tool: `literature-bilingual-translation` v1.0.0 (`segment.py` → `assemble.py`)
- 核验 / verification: **pass** · 覆盖 100.0% · 阻断 0 · 警告 1

> 阅读方式：每个 `[段落号]` 块给出原文与译文。原文中 `§` 后为章节，`p.` 后为页码。标记为「保留原文」的块（参考文献、表格数值、图内文字、公式）不做翻译。

## ⚠ 已知问题 / Known issues

| 段落 | 检查项 | 级别 | 说明 |
|---|---|---|---|
| p072 | number_mismatch | warning | numeric tokens do not match the source |

---

**[p000]** · 标题 / title · §— · p.1

**EN** ROFORMER: ENHANCED TRANSFORMER WITH ROTARY

**ZH** ROFORMER：带有旋转的增强型 TRANSFORMER

**[p001]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** POSITION EMBEDDING

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p002]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Jianlin Su Zhuiyi Technology Co., Ltd.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p003]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Yu Lu Zhuiyi Technology Co., Ltd.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p004]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shengfeng Pan Zhuiyi Technology Co., Ltd.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p005]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shenzhen bojonesu@wezhuiyi.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p006]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shenzhen julianlu@wezhuiyi.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p007]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shenzhen nickpan@wezhuiyi.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p008]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Ahmed Murtadha Zhuiyi Technology Co., Ltd.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p009]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Bo Wen Zhuiyi Technology Co., Ltd.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p010]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Yunfeng Liu Zhuiyi Technology Co., Ltd.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p011]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shenzhen mengjiayi@wezhuiyi.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p012]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shenzhen brucewen@wezhuiyi.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p013]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Shenzhen glenliu@wezhuiyi.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p014]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** November 9, 2023

**ZH** （同上，保留原文 / same as source, kept verbatim）

# 摘要

**[p016]** · 正文 / body · §ABSTRACT · p.1

**EN** Position encoding recently has shown effective in the transformer architecture. It enables valuable supervision for dependency modeling between elements at different positions of the sequence. In this paper, we first investigate various methods to integrate positional information into the learning process of transformer-based language models. Then, we propose a novel method named Rotary Position Embedding(RoPE) to effectively leverage the positional information. Specifically, the proposed RoPE encodes the absolute position with a rotation matrix and meanwhile incorporates the explicit relative position dependency in self-attention formulation. Notably, RoPE enables valuable properties, including the flexibility of sequence length, decaying inter-token dependency with increasing relative distances, and the capability of equipping the linear self-attention with relative position encoding. Finally, we evaluate the enhanced transformer with rotary position embedding, also called RoFormer, on various long text classification benchmark datasets. Our experiments show that it consistently overcomes its alternatives. Furthermore, we provide a theoretical analysis to explain some experimental results. RoFormer is already integrated into Huggingface: https://huggingface.co/docs/transformers/model_doc/roformer.

**ZH** 位置编码近期在 Transformer 架构中已被证明是有效的。它能够为序列中不同位置元素之间的依赖建模提供有价值的监督。在本文中，我们首先研究了将位置信息整合到基于 Transformer 的语言模型学习过程中的各种方法。然后，我们提出了一种名为旋转位置编码（RoPE）的新方法，以有效利用位置信息。具体而言，所提出的 RoPE 用旋转矩阵编码绝对位置，同时将显式的相对位置依赖纳入自注意力公式中。值得注意的是，RoPE 带来了若干有价值的性质，包括序列长度的灵活性、词元间依赖随相对距离增大而衰减，以及使线性自注意力具备相对位置编码的能力。最后，我们在多个长文本分类基准数据集上评估了带有旋转位置编码的增强型 Transformer，也称为 RoFormer。我们的实验表明，它始终优于其替代方法。此外，我们提供了理论分析来解释一些实验结果。RoFormer 已被集成到 Huggingface 中：https://huggingface.co/docs/transformers/model_doc/roformer。

**[p017]** · 正文 / body · §ABSTRACT · p.1

**EN** Keywords Pre-trained Language Models · Position Information Encoding · Pre-training · Natural Language Processing.

**ZH** 关键词 预训练语言模型 · 位置信息编码 · 预训练 · 自然语言处理

# 1 引言

**[p019]** · 正文 / body · §1 Introduction · p.1

**EN** The sequential order of words is of great value to natural language understanding. Recurrent neural networks (RRNs) based models encode tokens' order by recursively computing a hidden state along the time dimension. Convolution neural networks (CNNs) based models (CNNs) Gehring et al. [2017] were typically considered position-agnostic, but recent work Islam et al. [2020] has shown that the commonly used padding operation can implicitly learn position information. Recently, the pre-trained language models (PLMs), which were built upon the transformer Vaswani et al. [2017], have achieved the state-of-the-art performance of various natural language processing (NLP) tasks, including context representation learning Devlin et al. [2019], machine translation Vaswani et al. [2017], and language modeling Radford et al. [2019], to name a few. Unlike, RRNs and CNNs-based models, PLMs utilize the self-attention mechanism to semantically capture the contextual representation of a given corpus. As a consequence, PLMs achieve a significant improvement in terms of parallelization over RNNs and improve the modeling ability of longer intra-token relations compared to CNNs1.

**ZH** 词的序列顺序对自然语言理解具有重要价值。基于循环神经网络（RRNs）的模型通过沿时间维度递归计算隐状态来编码词元的顺序。基于卷积神经网络（CNNs）的模型 (CNNs) Gehring et al. [2017] 通常被认为是位置无关的，但近期的工作 Islam et al. [2020] 表明，常用的填充操作可以隐式地学习位置信息。近期，建立在 Transformer Vaswani et al. [2017] 之上的预训练语言模型（PLMs）在各类自然语言处理（NLP）任务上取得了最先进的性能，包括上下文表示学习 Devlin et al. [2019]、机器翻译 Vaswani et al. [2017] 以及语言建模 Radford et al. [2019] 等。与基于 RRNs 和 CNNs 的模型不同，PLMs 利用自注意力机制从语义上捕获给定语料的上下文表示。因此，PLMs 相比 RNNs 在并行化方面取得了显著提升，并且与 CNNs1 相比提升了更长的词元内部关系的建模能力。

**[p020]** · 正文 / body · §1 Introduction · p.1

**EN** 1A stack of multiple CNN layers can also capture longer intra-token relation, here we only consider single layer setting.

**ZH** 1多层 CNN 堆叠也能捕获更长的词元内部关系，此处我们仅考虑单层设置。

**[p021]** · 正文 / body · §1 Introduction · p.2

**EN** It is noteworthy that the self-attention architecture of the current PLMs has shown to be position-agnostic Yun et al. [2020]. Following this claim, various approaches have been proposed to encode the position information into the learning process. On one side, generated absolute position encoding through a pre-defined function Vaswani et al. [2017] was added to the contextual representations, while a trainable absolute position encoding Gehring et al. [2017], Devlin et al. [2019], Lan et al. [2020], Clark et al. [2020], Radford et al. [2019], Radford and Narasimhan [2018]. On the other side, the previous work Parikh et al. [2016], Shaw et al. [2018], Huang et al. [2018], Dai et al. [2019], Yang et al. [2019], Raffel et al. [2020], Ke et al. [2020], He et al. [2020], Huang et al. [2020] focuses on relative position encoding, which typically encodes the relative position information into the attention mechanism. In addition to these approaches, the authors of Liu et al. [2020] have proposed to model the dependency of position encoding from the perspective of Neural ODE Chen et al. [2018a], and the authors of Wang et al. [2020] have proposed to model the position information in complex space. Despite the effectiveness of these approaches, they commonly add the position information to the context representation and thus render them unsuitable for the linear self-attention architecture.

**ZH** 值得注意的是，当前 PLMs 的自注意力架构已被证明是位置无关的 Yun et al. [2020]。遵循这一论断，已有多种方法被提出以将位置信息编码到学习过程中。一方面，通过预定义函数生成的绝对位置编码 Vaswani et al. [2017] 被加到上下文表示中，而可训练的绝对位置编码则见 Gehring et al. [2017], Devlin et al. [2019], Lan et al. [2020], Clark et al. [2020], Radford et al. [2019], Radford and Narasimhan [2018]。另一方面，先前的工作 Parikh et al. [2016], Shaw et al. [2018], Huang et al. [2018], Dai et al. [2019], Yang et al. [2019], Raffel et al. [2020], Ke et al. [2020], He et al. [2020], Huang et al. [2020] 则关注相对位置编码，这类方法通常将相对位置信息编码到注意力机制中。除这些方法之外，Liu et al. [2020] 的作者提出从 Neural ODE Chen et al. [2018a] 的视角对位置编码的依赖性进行建模，Wang et al. [2020] 的作者则提出在复空间中建模位置信息。尽管这些方法有效，但它们通常将位置信息加到上下文表示中，因而使其不适用于线性自注意力架构。

**[p022]** · 正文 / body · §1 Introduction · p.2

**EN** In this paper, we introduce a novel method, namely Rotary Position Embedding(RoPE), to leverage the positional information into the learning process of PLMS. Specifically, RoPE encodes the absolute position with a rotation matrix and meanwhile incorporates the explicit relative position dependency in self-attention formulation. Note that the proposed RoPE is prioritized over the existing methods through valuable properties, including the sequence length flexibility, decaying inter-token dependency with increasing relative distances, and the capability of equipping the linear self-attention with relative position encoding. Experimental results on various long text classification benchmark datasets show that the enhanced transformer with rotary position embedding, namely RoFormer, can give better performance compared to baseline alternatives and thus demonstrates the efficacy of the proposed RoPE.

**ZH** 本文提出一种新颖的方法，即旋转位置编码（RoPE），用以将位置信息引入 PLMS 的学习过程。具体而言，RoPE 通过旋转矩阵对绝对位置进行编码，同时将显式的相对位置依赖融入自注意力公式。值得注意的是，所提出的 RoPE 凭借诸多有价值的性质而优于现有方法，这些性质包括序列长度的灵活性、词元间依赖随相对距离增大而衰减，以及使线性自注意力具备相对位置编码的能力。在各种长文本分类基准数据集上的实验结果表明，采用旋转位置编码的增强 Transformer，即 RoFormer，与基线替代方案相比能够取得更好的性能，从而证明了所提出 RoPE 的有效性。

**[p023]** · 正文 / body · §1 Introduction · p.2

**EN** In brief, our contributions are three-folds as follows:

**ZH** 简而言之，我们的贡献有三方面，如下所示：

**[p024]** · 正文 / body · §1 Introduction · p.2

**EN** • We investigated the existing approaches to the relative position encoding and found that they are mostly built based on the idea of the decomposition of adding position encoding to the context representations. We introduce a novel method, namely Rotary Position Embedding(RoPE), to leverage the positional information into the learning process of PLMS. The key idea is to encode relative position by multiplying the context representations with a rotation matrix with a clear theoretical interpretation.

**ZH** • 我们考察了相对位置编码的现有方法，发现它们大多是基于将位置编码加到上下文表示的分解这一思想构建的。我们提出一种新颖的方法，即旋转位置编码（RoPE），以将位置信息引入 PLMS 的学习过程。其核心思想是通过将上下文表示与具有清晰理论解释的旋转矩阵相乘来编码相对位置。

**[p025]** · 正文 / body · §1 Introduction · p.2

**EN** • We study the properties of RoPE and show that it decays with the relative distance increased, which is desired for natural language encoding. We kindly argue that previous relative position encoding-based approaches are not compatible with linear self-attention.

**ZH** • 我们研究了 RoPE 的性质，并表明它随相对距离的增大而衰减，这正是自然语言编码所期望的。我们在此指出，以往基于相对位置编码的方法与线性自注意力并不兼容。

**[p026]** · 正文 / body · §1 Introduction · p.2

**EN** • We evaluate the proposed RoFormer on various long text benchmark datasets. Our experiments show that it consistently achieves better performance compared to its alternatives. Some experiments with pre-trained language models are available on GitHub: https://github.com/ZhuiyiTechnology/roformer.

**ZH** • 我们在各种长文本基准数据集上评估了所提出的 RoFormer。实验表明，与同类替代方案相比，它始终能取得更好的性能。部分使用预训练语言模型的实验可在 GitHub 上获取：https://github.com/ZhuiyiTechnology/roformer。

**[p027]** · 正文 / body · §1 Introduction · p.2

**EN** The remaining of the paper is organized as follows. We establish a formal description of the position encoding problem in self-attention architecture and revisit previous works in Section (2). We then describe the rotary position encoding (RoPE) and study its properties in Section (3). We report experiments in Section (4). Finally, we conclude this paper in Section (5).

**ZH** 本文其余部分组织如下。我们在自注意力架构中建立位置编码问题的形式化描述，并在第（2）节回顾前人工作。随后在第（3）节描述旋转位置编码（RoPE）并研究其性质。我们在第（4）节报告实验。最后，我们在第（5）节对本文进行总结。

# 2 背景与相关工作

## 2.1 预备知识

**[p030]** · 正文 / body · §2.1 Preliminary · p.2

**EN** i=1 be a sequence of N input tokens with wi being the ith element. The corresponding word embedding of SN is denoted as EN = {xi}N

**ZH** i=1 是由 N 个输入词元构成的序列，其中 wi 为第 i 个元素。SN 对应的词嵌入记为 EN = {xi}N

> ⤵ 转下段 / continues in next segment

**[p031]** · 公式，保留原文 / equation, kept verbatim · §2.1 Preliminary · p.2

**EN** Let SN = {wi}N

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p032]** · 正文 / body · §2.1 Preliminary · p.2

**EN** i=1, where xi ∈Rd is the d-dimensional word embedding vector of token wi without position information. The self-attention first incorporates position information to the word embeddings and transforms them into queries, keys, and value representations.

**ZH** i=1，其中 xi ∈Rd 是词元 wi 的 d 维词嵌入向量，不含位置信息。自注意力首先将位置信息融入词嵌入，并将其变换为查询、键和值的表示。

**[p033]** · 公式，保留原文 / equation, kept verbatim · §2.1 Preliminary · p.2

**EN** qm = fq(xm, m)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p034]** · 公式，保留原文 / equation, kept verbatim · §2.1 Preliminary · p.2

**EN** kn = fk(xn, n) vn = fv(xn, n),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p035]** · 正文 / body · §2.1 Preliminary · pp.2-3

**EN** where qm, kn and vn incorporate the mth and nth positions through fq, fk and fv, respectively. The query and key values are then used to compute the attention weights, while the output is computed as the weighted sum over the value representation.

**ZH** 其中 qm、kn 和 vn 分别通过 fq、fk 和 fv 融入第 m 个和第 n 个位置。随后利用查询和键的值计算注意力权重，而输出则计算为对值表示的加权和。

**[p036]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** exp( q⊺

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p037]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** mkn √

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p038]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** d ) PN

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p039]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** am,n =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p040]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** j=1 exp( q⊺

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p041]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** mkj √

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p042]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** d )

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p043]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** N X

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p044]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** om =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p045]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** am,nvn

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p046]** · 图内文字，保留原文 / figure label, kept verbatim · §2.1 Preliminary · p.3

**EN** n=1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p047]** · 正文 / body · §2.1 Preliminary · p.3

**EN** The existing approaches of transformer-based position encoding mainly focus on choosing a suitable function to form Equation (1).

**ZH** 基于 Transformer 的现有位置编码方法主要关注选择合适的函数来构成式 (1)。

## 2.2 绝对位置编码

**[p049]** · 正文 / body · §2.2 Absolute position embedding · p.3

**EN** A typical choice of Equation (1) is

**ZH** 式 (1) 的一个典型选择为

> ⤵ 转下段 / continues in next segment

**[p050]** · 公式，保留原文 / equation, kept verbatim · §2.2 Absolute position embedding · p.3

**EN** ft:t∈{q,k,v}(xi, i) := W t:t∈{q,k,v}(xi + pi), (3)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p051]** · 正文 / body · §2.2 Absolute position embedding · p.3

**EN** where pi ∈Rd is a d-dimensional vector depending of the position of token xi. Previous work Devlin et al. [2019], Lan et al. [2020], Clark et al. [2020], Radford et al. [2019], Radford and Narasimhan [2018] introduced the use of a set of trainable vectors pi ∈{pt}L t=1, where L is the maximum sequence length. The authors of Vaswani et al. [2017] have proposed to generate pi using the sinusoidal function.

**ZH** 其中 pi ∈Rd 是依赖于词元 xi 位置的 d 维向量。已有工作 Devlin et al. [2019]、Lan et al. [2020]、Clark et al. [2020]、Radford et al. [2019]、Radford and Narasimhan [2018] 引入了使用一组可训练向量 pi ∈{pt}L t=1 的做法，其中 L 为最大序列长度。Vaswani et al. [2017] 的作者提出使用正弦函数生成 pi。

**[p052]** · 公式，保留原文 / equation, kept verbatim · §2.2 Absolute position embedding · p.3

**EN** pi,2t = sin(k/100002t/d) pi,2t+1 = cos(k/100002t/d) (4)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p053]** · 正文 / body · §2.2 Absolute position embedding · p.3

**EN** in which pi,2t is the 2tth element of the d-dimensional vector pi. In the next section, we show that our proposed RoPE is related to this intuition from the sinusoidal function perspective. However, instead of directly adding the position to the context representation, RoPE proposes to incorporate the relative position information by multiplying with the sinusoidal functions.

**ZH** 其中 pi,2t 是 d 维向量 pi 的第 2t 个元素。在下一节中，我们将表明所提出的 RoPE 从正弦函数的角度与这一直觉相关。然而，RoPE 并非将位置直接加到上下文表示上，而是提出通过与正弦函数相乘来融入相对位置信息。

## 2.3 相对位置编码

**[p055]** · 正文 / body · §2.3 Relative position embedding · p.3

**EN** The authors of Shaw et al. [2018] applied different settings of Equation (1) as following:

**ZH** Shaw et al. [2018] 的作者对式 (1) 采用了如下不同的设置：

**[p056]** · 公式，保留原文 / equation, kept verbatim · §2.3 Relative position embedding · p.3

**EN** fq(xm) := W qxm fk(xn, n) := W k(xn + ˜pk

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p057]** · 公式，保留原文 / equation, kept verbatim · §2.3 Relative position embedding · p.3

**EN** r) fv(xn, n) := W v(xn + ˜pv

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p058]** · 公式，保留原文 / equation, kept verbatim · §2.3 Relative position embedding · p.3

**EN** r)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p059]** · 正文 / body · §2.3 Relative position embedding · p.3

**EN** r ∈Rd are trainable relative position embeddings. Note that r = clip(m −n, rmin, rmax) represents the relative distance between position m and n. They clipped the relative distance with the hypothesis that precise relative position information is not useful beyond a certain distance. Keeping the form of Equation (3), the authors Dai et al. [2019] have proposed to decompose q⊺ r, ˜pv where ˜pk mkn of Equation (2) as qW kxn + p⊺ qW kpn + p⊺ qW kpn, (6) the key idea is to replace the absolute position embedding pn with its sinusoid-encoded relative counterpart ˜pm−n, while the absolute position pm in the third and fourth term with two trainable vectors u and v independent of the query positions. Further, W k is distinguished for the content-based and location-based key vectors xn and pn, denoted as W k and f W k, resulting in:

**ZH** r ∈Rd 是可训练的相对位置编码。注意 r = clip(m −n, rmin, rmax) 表示位置 m 与 n 之间的相对距离。他们对该相对距离进行了截断，其假设是：超过一定距离之后，精确的相对位置信息并不有用。沿用式 (3) 的形式，Dai et al. [2019] 的作者提出将式 (2) 中的 q⊺ r, ˜pv 其中 ˜pk mkn 分解为 qW kxn + p⊺ qW kpn + p⊺ qW kpn, (6)，其核心思想是用经正弦编码的相对对应项 ˜pm−n 替换绝对位置编码 pn，同时用两个与查询位置无关的可训练向量 u 和 v 替换第三、四项中的绝对位置 pm。此外，对基于内容的键向量 xn 与基于位置的键向量 pn 所使用的 W k 加以区分，分别记作 W k 和 f W k，由此得到：

**[p060]** · 正文 / body · §2.3 Relative position embedding · p.3

**EN** q f W k˜pm−n + u⊺W ⊺

**ZH** q f W k˜pm−n + u⊺W ⊺

> ⤵ 转下段 / continues in next segment

**[p061]** · 正文 / body · §2.3 Relative position embedding · p.3

> ⤴ 接上段 / continues from previous segment

**EN** qW kxn + v⊺W ⊺

**ZH** qW kxn + v⊺W ⊺

> ⤵ 转下段 / continues in next segment

**[p062]** · 正文 / body · §2.3 Relative position embedding · p.3

> ⤴ 接上段 / continues from previous segment

**EN** q f W k˜pm−n (7)

**ZH** q f W k˜pm−n (7)

> ⤵ 转下段 / continues in next segment

**[p063]** · 正文 / body · §2.3 Relative position embedding · p.3

> ⤴ 接上段 / continues from previous segment

**EN** It is noteworthy that the position information in the value term is removed by setting fv(xj) := W vxj. Later work Raffel et al. [2020], He et al. [2020], Ke et al. [2020], Huang et al. [2020] followed these settings by only encoding the relative position information into the attention weights. However, the authors of Raffel et al. [2020] reformed Equation (6) as:

**ZH** 值得注意的是，通过设置 fv(xj) := W vxj，值项中的位置信息被移除。后续工作 Raffel et al. [2020]、He et al. [2020]、Ke et al. [2020]、Huang et al. [2020] 沿用了这些设置，仅将相对位置信息编码进注意力权重。然而，Raffel et al. [2020] 的作者将式 (6) 改写为：

**[p064]** · 正文 / body · §2.3 Relative position embedding · p.3

**EN** qW kxn + bi,j (8) where bi,j is a trainable bias. The authors of Ke et al. [2020] investigated the middle two terms of Equation (6) and found little correlations between absolute positions and words. The authors of Raffel et al. [2020] proposed to model a pair of words or positions using different projection matrices.

**ZH** qW kxn + bi,j (8) 其中 bi,j 是可训练的偏置。Ke et al. [2020] 的作者研究了式 (6) 的中间两项，发现绝对位置与词之间几乎没有相关性。Raffel et al. [2020] 的作者提出使用不同的投影矩阵对一对词或位置进行建模。

**[p065]** · 正文 / body · §2.3 Relative position embedding · p.3

**EN** qW kxn + p⊺

**ZH** qW kxn + p⊺

> ⤵ 转下段 / continues in next segment

**[p066]** · 正文 / body · §2.3 Relative position embedding · p.3

> ⤴ 接上段 / continues from previous segment

**EN** mU⊺

**ZH** mU⊺

> ⤵ 转下段 / continues in next segment

**[p067]** · 正文 / body · §2.3 Relative position embedding · p.3

> ⤴ 接上段 / continues from previous segment

**EN** qUkpn + bi,j (9)

**ZH** qUkpn + bi,j (9)

> ⤵ 转下段 / continues in next segment

**[p068]** · 正文 / body · §2.3 Relative position embedding · p.4

> ⤴ 接上段 / continues from previous segment

**EN** The authors of He et al. [2020] argued that the relative positions of two tokens could only be fully modeled using the middle two terms of Equation (6). As a consequence, the absolute position embeddings pm and pn were simply replaced with the relative position embeddings ˜pm−n:

**ZH** He et al. [2020] 的作者认为，两个词元的相对位置只能利用式 (6) 的中间两项才能被完整建模。因此，绝对位置编码 pm 和 pn 被简单地替换为相对位置编码 ˜pm−n：

**[p069]** · 正文 / body · §2.3 Relative position embedding · p.4

**EN** qW k˜pm−n + ˜p⊺

**ZH** qW k˜pm−n + ˜p⊺

> ⤵ 转下段 / continues in next segment

**[p070]** · 正文 / body · §2.3 Relative position embedding · p.4

> ⤴ 接上段 / continues from previous segment

**EN** m−nW ⊺

**ZH** m−nW ⊺

> ⤵ 转下段 / continues in next segment

**[p071]** · 正文 / body · §2.3 Relative position embedding · p.4

> ⤴ 接上段 / continues from previous segment

**EN** qW kxn (10)

**ZH** qW kxn (10)

> ⤵ 转下段 / continues in next segment

**[p072]** · 正文 / body · §2.3 Relative position embedding · p.4

> ⤴ 接上段 / continues from previous segment

**EN** A comparison of the four variants of the relative position embeddings Radford and Narasimhan [2018] has shown that the variant similar to Equation (10) is the most efficient among the other three. Generally speaking, all these approaches attempt to modify Equation (6) based on the decomposition of Equation (3) under the self-attention settings in Equation (2), which was originally proposed in Vaswani et al. [2017]. They commonly introduced to directly add the position information to the context representations. Unlikely, our approach aims to derive the relative position encoding from Equation (1) under some constraints. Next, we show that the derived approach is more interpretable by incorporating relative position information with the rotation of context representations.

**ZH** Radford and Narasimhan [2018] 对相对位置编码的四种变体所做的比较表明，与式 (10) 相似的变体在其余三种中最为高效。总体而言，所有这些方法都试图在式 (2) 的自注意力设置下、基于式 (3) 的分解来修改式 (6)，而式 (2) 最初由 Vaswani et al. [2017] 提出。它们通常引入的做法是直接将位置信息加到上下文表示之上。与此不同，我们的方法旨在某些约束下从式 (1) 推导出相对位置编码。接下来我们将展示，通过把相对位置信息与上下文表示的旋转相结合，所推导出的方法具有更强的可解释性。

# 3 提出的方法

**[p074]** · 正文 / body · §3 Proposed approach · p.4

**EN** In this section, we discuss the proposed rotary position embedding (RoPE). We first formulate the relative position encoding problem in Section (3.1), we then derive the RoPE in Section (3.2) and investigate its properties in Section (3.3).

**ZH** 本节讨论我们所提出的旋转位置编码 (RoPE)。我们首先在第 3.1 节中表述相对位置编码问题，然后在第 3.2 节中推导 RoPE，并在第 3.3 节中研究其性质。

## 3.1 问题表述

**[p076]** · 正文 / body · §3.1 Formulation · p.4

**EN** Transformer-based language modeling usually leverages the position information of individual tokens through a selfattention mechanism. As can be observed in Equation (2), q⊺ mkn typically enables knowledge conveyance between tokens at different positions. In order to incorporate relative position information, we require the inner product of query qm and key kn to be formulated by a function g, which takes only the word embeddings xm, xn, and their relative position m −n as input variables. In other words, we hope that the inner product encodes position information only in the relative form:

**ZH** 基于 Transformer 的语言建模通常通过自注意力机制利用各个词元的位置信息。如式 (2) 所示，q⊺ mkn 通常能在不同位置的词元之间传递知识。为了引入相对位置信息，我们要求查询 qm 与键 kn 的内积由函数 g 来表述，而 g 仅以词嵌入 xm、xn 及其相对位置 m −n 作为输入变量。换言之，我们希望内积仅以相对形式来编码位置信息：

**[p077]** · 公式，保留原文 / equation, kept verbatim · §3.1 Formulation · p.4

**EN** ⟨fq(xm, m), fk(xn, n)⟩= g(xm, xn, m −n). (11)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p078]** · 正文 / body · §3.1 Formulation · p.4

**EN** The ultimate goal is to find an equivalent encoding mechanism to solve the functions fq(xm, m) and fk(xn, n) to conform the aforementioned relation.

**ZH** 最终目标是找到一种等价的编码机制，以求解函数 fq(xm, m) 与 fk(xn, n)，从而符合上述关系。

## 3.2 旋转位置编码

### 3.2.1 二维情形

**[p081]** · 正文 / body · §3.2.1 A 2D case · p.4

**EN** We begin with a simple case with a dimension d = 2. Under these settings, we make use of the geometric property of vectors on a 2D plane and its complex form to prove (refer Section (3.4.1) for more details) that a solution to our formulation Equation (11) is:

**ZH** 我们从一个维度 d = 2 的简单情形开始。在此设置下，我们利用二维平面上向量的几何性质及其复数形式来证明（更多细节参见第 3.4.1 节）：我们的表述式 (11) 的一个解为：

**[p082]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** fq(xm, m) = (W qxm)eimθ

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p083]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** fk(xn, n) = (W kxn)einθ

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p084]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** g(xm, xn, m −n) = Re[(W qxm)(W kxn)∗ei(m−n)θ]

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p085]** · 正文 / body · §3.2.1 A 2D case · p.4

**EN** where Re[·] is the real part of a complex number and (W kxn)∗represents the conjugate complex number of (W kxn). θ ∈R is a preset non-zero constant. We can further write f{q,k} in a multiplication matrix:

**ZH** 其中 Re[·] 表示复数的实部，(W kxn)∗ 表示 (W kxn) 的共轭复数。θ ∈R 是预设的非零常数。我们还可以将 f{q,k} 写成矩阵相乘的形式：

**[p086]** · 正文 / body · §3.2.1 A 2D case · p.4

**EN** {q,k} W (12)

**ZH** {q,k} W (12)

> ⤵ 转下段 / continues in next segment

**[p087]** · 正文 / body · §3.2.1 A 2D case · p.4

> ⤴ 接上段 / continues from previous segment

**EN** W (11)

**ZH** W (11)

> ⤵ 转下段 / continues in next segment

**[p088]** · 正文 / body · §3.2.1 A 2D case · p.4

> ⤴ 接上段 / continues from previous segment

**EN** !

**ZH** !

**[p089]** · 正文 / body · §3.2.1 A 2D case · p.4

**EN** !

**ZH** !

**[p090]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** 

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p091]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** x(1)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p092]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** 

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p093]** · 正文 / body · §3.2.1 A 2D case · p.4

**EN** cos mθ −sin mθ sin mθ cos mθ

**ZH** cos mθ −sin mθ sin mθ cos mθ

> ⤵ 转下段 / continues in next segment

**[p094]** · 正文 / body · §3.2.1 A 2D case · p.4

> ⤴ 接上段 / continues from previous segment

**EN** m x(2)

**ZH** m x(2)

> ⤵ 转下段 / continues in next segment

**[p095]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** {q,k} W (21)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p096]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** f{q,k}(xm, m) =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p097]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** {q,k} W (22)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p098]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** m

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p099]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** {q,k}

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p100]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** where (x(1)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p101]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 A 2D case · p.4

**EN** m , x(2)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p102]** · 正文 / body · §3.2.1 A 2D case · p.4

**EN** m ) is xm expressed in the 2D coordinates. Similarly, g can be viewed as a matrix and thus enables the solution of formulation in Section (3.1) under the 2D case. Specifically, incorporating the relative position embedding is straightforward: simply rotate the affine-transformed word embedding vector by amount of angle multiples of its position index and thus interprets the intuition behind Rotary Position Embedding.

**ZH** m) 即为在二维坐标下表示的 xm。类似地，g 可被视为一个矩阵，因而使第 3.1 节中的形式化在二维情形下得以求解。具体而言，引入相对位置编码是直接的：只需将经过仿射变换的词嵌入向量按其位置索引的倍数角度进行旋转，从而解释了旋转位置编码背后的直观含义。

### 3.2.2 一般形式

**[p104]** · 正文 / body · §3.2.2 General form · p.5

**EN** In order to generalize our results in 2D to any xi ∈Rd where d is even, we divide the d-dimension space into d/2 sub-spaces and combine them in the merit of the linearity of the inner product, turning f{q,k} into:

**ZH** 为了将我们在二维情形下的结果推广到任意 xi ∈Rd，其中 d 为偶数，我们将 d 维空间划分为 d/2 个子空间，并借助内积的线性性质将它们组合起来，从而将 f{q,k} 转化为：

**[p105]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** f{q,k}(xm, m) = Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p106]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,mW {q,k}xm (14)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p107]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** where

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p108]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** cos mθ1 −sin mθ1 0 0 · · · 0 0 sin mθ1 cos mθ1 0 0 · · · 0 0 0 0 cos mθ2 −sin mθ2 · · · 0 0 0 0 sin mθ2 cos mθ2 · · · 0 0 ... ... ... ... ... ... ... 0 0 0 0 · · · cos mθd/2 −sin mθd/2 0 0 0 0 · · · sin mθd/2 cos mθd/2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p109]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p110]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p111]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,m =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p112]** · 正文 / body · §3.2.2 General form · p.5

**EN** is the rotary matrix with pre-defined parameters Θ = {θi = 10000−2(i−1)/d, i ∈[1, 2, ..., d/2]}. A graphic illustration of RoPE is shown in Figure (1). Applying our RoPE to self-attention in Equation (2), we obtain:

**ZH** 是旋转矩阵，其预定义参数为 Θ = {θi = 10000−2(i−1)/d, i ∈[1, 2, ..., d/2]}。RoPE 的图示见图 1。将我们的 RoPE 应用于式 (2) 中的自注意力，可得：

**[p113]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,mW qxm)⊺(Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p114]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,nW kxn) = x⊺W qRd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p115]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** mkn = (Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p116]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,n−mW kxn (16)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p117]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,m)⊺Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p118]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,n−m = (Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p119]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** where Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p120]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Θ,n. Note that Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p121]** · 正文 / body · §3.2.2 General form · p.5

**EN** Θ is an orthogonal matrix, which ensures stability during the process of encoding position information. In addition, due to the sparsity of Rd

**ZH** Θ 是正交矩阵，这保证了编码位置信息过程中的稳定性。此外，由于 Rd 的稀疏性

> ⤵ 转下段 / continues in next segment

**[p122]** · 正文 / body · §3.2.2 General form · p.5

> ⤴ 接上段 / continues from previous segment

**EN** Θ, applying matrix multiplication directly as in Equation (16) is not computationally efficient; we provide another realization in theoretical explanation.

**ZH** Θ，如式 (16) 那样直接进行矩阵乘法在计算上并不高效；我们在理论解释中给出了另一种实现方式。

**[p123]** · 正文 / body · §3.2.2 General form · p.5

**EN** In contrast to the additive nature of position embedding method adopted in the previous works, i.e., Equations (3) to (10), our approach is multiplicative. Moreover, RoPE naturally incorporates relative position information through rotation matrix product instead of altering terms in the expanded formulation of additive position encoding when applied with self-attention.

**ZH** 先前工作所采用的位置编码方法是加性的，即式 (3) 至式 (10)；与之相对，我们的方法是乘性的。此外，当应用于自注意力时，RoPE 通过旋转矩阵乘积自然地引入相对位置信息，而不是在加性位置编码的展开式中修改各项。

**[p124]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** θ1 Constant

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p125]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** mθ1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p126]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** x'2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p127]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** x2 (x1, x2)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p128]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** (x'1, x'2)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p129]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** x'1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p130]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Query / Key

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p131]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** Position Encoded Query / Key

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p132]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** m Position

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p133]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** d=2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p134]** · 公式，保留原文 / equation, kept verbatim · §3.2.2 General form · p.5

**EN** θ1 θ2 θd/2-1 θd/2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p135]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** Enhanced

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p136]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** Transformer

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p137]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** with

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p138]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** Rotary

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p139]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** Position

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p140]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** Embedding

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p141]** · 图内文字，保留原文 / figure label, kept verbatim · §3.2.2 General form · p.5

**EN** Query / Key

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p142]** · 正文 / body · §3.2.2 General form · p.5

**EN** Position Encoded Query / Key

**ZH** 位置编码后的查询 / 键

> ⤵ 转下段 / continues in next segment

**[p143]** · 正文 / body · §3.2.2 General form · p.5

> ⤴ 接上段 / continues from previous segment

**EN** Position

**ZH** 位置

> ⤵ 转下段 / continues in next segment

**[p144]** · 图表题注 / caption · §3.2.2 General form · p.5

**EN** Figure 1: Implementation of Rotary Position Embedding(RoPE).

**ZH** 图 1：旋转位置编码(RoPE)的实现。

## 3.3 RoPE 的性质

**[p146]** · 正文 / body · §3.3 Properties of RoPE · p.5

**EN** Long-term decay: Following Vaswani et al. [2017], we set θi = 10000−2i/d. One can prove that this setting provides a long-term decay property (refer to Section (3.4.3) for more details), which means the inner-product will decay when the relative position increase. This property coincides with the intuition that a pair of tokens with a long relative distance should have less connection.

**ZH** 远程衰减：遵循 Vaswani 等 [2017] 的做法，我们设定 θi = 10000−2i/d。可以证明，该设定具有远程衰减性质（详情参见第 3.4.3 节），即当相对位置增大时，内积将会衰减。该性质与如下直觉相符：相对距离较长的一对词元之间应具有较弱的联系。

**[p147]** · 正文 / body · §3.3 Properties of RoPE · p.5

**EN** RoPE with linear attention: The self-attention can be rewritten in a more general form.

**ZH** RoPE 与线性注意力：自注意力可以改写为更一般的形式。

**[p148]** · 正文 / body · §3.3 Properties of RoPE · p.6

**EN** n=1 sim(qm, kn)vn PN

**ZH** n=1 sim(qm, kn)vn PN

> ⤵ 转下段 / continues in next segment

**[p149]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** Attention(Q, K, V)m =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p150]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** . (17)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p151]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** n=1 sim(qm, kn)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p152]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** √

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p153]** · 正文 / body · §3.3 Properties of RoPE · p.6

**EN** The original self-attention chooses sim(qm, kn) = exp(q⊺

**ZH** 原始自注意力选择 sim(qm, kn) = exp(q⊺

> ⤵ 转下段 / continues in next segment

**[p154]** · 正文 / body · §3.3 Properties of RoPE · p.6

> ⤴ 接上段 / continues from previous segment

**EN** mkn/

**ZH** mkn/

> ⤵ 转下段 / continues in next segment

**[p155]** · 正文 / body · §3.3 Properties of RoPE · p.6

> ⤴ 接上段 / continues from previous segment

**EN** d). Note that the original self-attention should compute the inner product of query and key for every pair of tokens, which has a quadratic complexity O(N 2). Follow Katharopoulos et al. [2020], the linear attentions reformulate Equation (17) as n=1 ϕ(qm)⊺φ(kn)vn PN

**ZH** d)。注意，原始自注意力需要为每一对词元计算查询与键的内积，其具有二次复杂度 O(N 2)。遵循 Katharopoulos 等 [2020] 的做法，线性注意力将式 (17) 重新表述为 n=1 ϕ(qm)⊺φ(kn)vn PN

> ⤵ 转下段 / continues in next segment

**[p156]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** , (18)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p157]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** Attention(Q, K, V )m =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p158]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** n=1 ϕ(qm)⊺φ(kn)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p159]** · 正文 / body · §3.3 Properties of RoPE · p.6

**EN** where ϕ(·), φ(·) are usually non-negative functions. The authors of Katharopoulos et al. [2020] have proposed ϕ(x) = φ(x) = elu(x)+1 and first computed the multiplication between keys and values using the associative property of matrix multiplication. A softmax function is used in Shen et al. [2021] to normalize queries and keys separately before the inner product, which is equivalent to ϕ(qi) = softmax(qi) and ϕ(kj) = exp(kj). For more details about linear attention, we encourage readers to refer to original papers. In this section, we focus on discussing incorporating RoPE with Equation (18). Since RoPE injects position information by rotation, which keeps the norm of hidden representations unchanged, we can combine RoPE with linear attention by multiplying the rotation matrix with the outputs of the non-negative functions.

**ZH** 其中 ϕ(·)、φ(·) 通常是非负函数。Katharopoulos 等 [2020] 的作者提出了 ϕ(x) = φ(x) = elu(x)+1，并首先利用矩阵乘法的结合性质计算键与值之间的乘积。Shen 等 [2021] 使用 softmax 函数，在内积之前分别对查询和键进行归一化，这等价于 ϕ(qi) = softmax(qi) 与 ϕ(kj) = exp(kj)。关于线性注意力的更多细节，我们建议读者参阅原始论文。在本节中，我们着重讨论将 RoPE 与式 (18) 相结合。由于 RoPE 通过旋转注入位置信息，而旋转保持隐藏表示的范数不变，因此我们可以通过将旋转矩阵与非负函数的输出相乘，把 RoPE 与线性注意力结合起来。

**[p160]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** ⊺ 

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p161]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** 

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p162]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN**  

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p163]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** vn PN

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p164]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** Θ,nφ(kn)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p165]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** Θ,mϕ(qm)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p166]** · 图内文字，保留原文 / figure label, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** n=1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p167]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** Attention(Q, K, V)m =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p168]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** . (19)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p169]** · 公式，保留原文 / equation, kept verbatim · §3.3 Properties of RoPE · p.6

**EN** n=1 ϕ(qm)⊺φ(kn)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p170]** · 正文 / body · §3.3 Properties of RoPE · p.6

**EN** It is noteworthy that we keep the denominator unchanged to avoid the risk of dividing zero, and the summation in the numerator could contain negative terms. Although the weights for each value vi in Equation (19) are not strictly probabilistic normalized, we kindly argue that the computation can still model the importance of values.

**ZH** 值得注意的是，我们保持分母不变，以避免除零的风险，而分子中的求和可能包含负项。尽管式 (19) 中每个值 vi 的权重并未严格按照概率归一化，但我们认为该计算仍然能够刻画值的重要性。

## 3.4 理论解释

### 3.4.1 二维情形下 RoPE 的推导

**[p173]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** Under the case of d = 2, we consider two-word embedding vectors xq, xk corresponds to query and key and their position m and n, respectively. According to eq. (1), their position-encoded counterparts are:

**ZH** 在 d = 2 的情形下，我们考虑两个词嵌入向量 xq 与 xk，它们分别对应查询与键，位置分别为 m 与 n。根据式 (1)，它们经位置编码后的对应向量为：

**[p174]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** qm = fq(xq, m),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p175]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** kn = fk(xk, n), (20)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p176]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** where the subscripts of qm and kn indicate the encoded positions information. Assume that there exists a function g that defines the inner product between vectors produced by f{q,k}:

**ZH** 其中 qm 与 kn 的下标表示已编码的位置信息。假设存在一个函数 g，它定义了由 f{q,k} 所生成向量之间的内积：

**[p177]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** mkn = ⟨fq(xm, m), fk(xn, n)⟩= g(xm, xn, n −m), (21)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p178]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** we further require below initial condition to be satisfied:

**ZH** 我们进一步要求满足以下初始条件：

**[p179]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** q = fq(xq, 0), k = fk(xk, 0), (22)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p180]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** which can be read as the vectors with empty position information encoded. Given these settings, we attempt to find a solution of fq, fk. First, we take advantage of the geometric meaning of vector in 2D and its complex counter part, decompose functions in Equations (20) and (21) into:

**ZH** 该式可被理解为编码了空位置信息的向量。给定这些设定，我们尝试求出 fq、fk 的一个解。首先，我们利用二维中向量的几何意义及其复数对应形式，将式 (20) 与式 (21) 中的函数分解为：

**[p181]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** fq(xq, m) = Rq(xq, m)eiΘq(xq,m),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p182]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** fk(xk, n) = Rk(xk, n)eiΘk(xk,n),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p183]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** g(xq, xk, n −m) = Rg(xq, xk, n −m)eiΘg(xq,xk,n−m),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p184]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** where Rf, Rg and Θf, Θg are the radical and angular components for f{q,k} and g, respectively. Plug them into Equation (21), we get the relation:

**ZH** 其中 Rf、Rg 以及 Θf、Θg 分别是 f{q,k} 与 g 的径向分量和角向分量。将它们代入式 (21)，我们得到如下关系：

**[p185]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.6

**EN** Rq(xq, m)Rk(xk, n) = Rg(xq, xk, n −m), Θk(xk, n) −Θq(xq, m) = Θg(xq, xk, n −m), (24)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p186]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** with the corresponding initial condition as:

**ZH** 相应的初始条件为：

**[p187]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** q = ∥q∥eiθq = Rq(xq, 0)eiΘq(xq,0),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p188]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** k = ∥k∥eiθk = Rk(xk, 0)eiΘk(xk,0),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p189]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** where ∥q∥, ∥k∥and θq, θk are the radial and angular part of q and k on the 2D plane.

**ZH** 其中 ∥q∥、∥k∥ 与 θq、θk 分别是 q 和 k 在二维平面上的径向部分与角向部分。

**[p190]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Next, we set m = n in Equation (24) and take into account initial conditions in Equation (25):

**ZH** 接下来，我们在式 (24) 中令 m = n，并考虑式 (25) 中的初始条件：

**[p191]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Rq(xq, m)Rk(xk, m) = Rg(xq, xk, 0) = Rq(xq, 0)Rk(xk, 0) = ∥q∥∥k∥, (26a) Θk(xk, m) −Θq(xq, m) = Θg(xq, xk, 0) = Θk(xk, 0) −Θq(xq, 0) = θk −θq. (26b)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p192]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** On one hand, from, a straightforward solution of Rf could be formed from Equation (26a) :

**ZH** 一方面，由式 (26a) 可以构造出 Rf 的一个直接解：

**[p193]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Rq(xq, m) = Rq(xq, 0) = ∥q∥

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p194]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Rk(xk, n) = Rk(xk, 0) = ∥k∥ Rg(xq, xk, n −m) = Rg(xq, xk, 0) = ∥q∥∥k∥

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p195]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** which interprets the radial functions Rq, Rk and Rg are independent from the position information. On the other hand, as can be noticed in Equation (26b), Θq(xq, m) −θq = Θk(xk, m) −θk indicates that the angular functions does not dependent on query and key, we set them to Θf := Θq = Θk and term Θf(x{q,k}, m) −θ{q,k} is a function of position m and is independent of word embedding x{q,k}, we denote it as ϕ(m), yielding:

**ZH** 这表明径向函数 Rq、Rk 与 Rg 与位置信息无关。另一方面，正如在式 (26b) 中所注意到的，Θq(xq, m) −θq = Θk(xk, m) −θk 表明角向函数并不依赖于查询和键，我们令它们为 Θf := Θq = Θk，而项 Θf(x{q,k}, m) −θ{q,k} 是位置 m 的函数且与词嵌入 x{q,k} 无关，我们将其记为 ϕ(m)，从而得到：

**[p196]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Θf(x{q,k}, m) = ϕ(m) + θ{q,k}, (28)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p197]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Further, by plugging n = m + 1 to Equation (24) and consider the above equation, we can get:

**ZH** 进一步，将 n = m + 1 代入式 (24) 并结合上式，我们可以得到：

**[p198]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** ϕ(m + 1) −ϕ(m) = Θg(xq, xk, 1) + θq −θk, (29)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p199]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Since RHS is a constant irrelevant to m, ϕ(m) with continuous integer inputs produce an arithmetic progression:

**ZH** 由于 RHS 是一个与 m 无关的常数，因此以连续整数为输入的 ϕ(m) 构成一个等差数列：

**[p200]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** ϕ(m) = mθ + γ, (30)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p201]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** where θ, γ ∈R are constants and θ is non-zero. To summarize our solutions from Equations (27) to (30):

**ZH** 其中 θ, γ ∈R 为常数且 θ 非零。为总结我们从式 (27) 到式 (30) 的解：

**[p202]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** fq(xq, m) = ∥q∥eiθq+mθ+γ = qei(mθ+γ),

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p203]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** fk(xk, n) = ∥k∥eiθk+nθ+γ = kei(nθ+γ).

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p204]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Note that we do not apply any constrains to fq and fk of Equation (22), thus fq(xm, 0) and fk(xn, 0) are left to choose freely. To make our results comparable to Equation (3), we define:

**ZH** 注意，我们并未对式 (22) 中的 fq 和 fk 施加任何约束，因此 fq(xm, 0) 与 fk(xn, 0) 可以自由选择。为使我们的结果与式 (3) 可比，我们定义：

**[p205]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** q = fq(xm, 0) = W qxn,

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p206]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** k = fk(xn, 0) = W kxn. (32)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p207]** · 正文 / body · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** Then, we simply set γ = 0 in Equation (31) of the final solution:

**ZH** 然后，我们简单地将最终解的式 (31) 中的 γ 设为 0：

**[p208]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** fq(xm, m) = (W qxm)eimθ,

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p209]** · 公式，保留原文 / equation, kept verbatim · §3.4.1 Derivation of RoPE under 2D · p.7

**EN** fk(xn, n) = (W kxn)einθ.

**ZH** （同上，保留原文 / same as source, kept verbatim）

### 3.4.2 旋转矩阵乘法的计算高效实现

**[p211]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** Taking the advantage of the sparsity of Rd

**ZH** 利用 Rd

> ⤵ 转下段 / continues in next segment

**[p212]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

> ⤴ 接上段 / continues from previous segment

**EN** Θ,m in Equation (15), a more computational efficient realization of a multiplication of Rd

**ZH** Θ,m 在式 (15) 中的稀疏性，可以得到一种计算效率更高的 Rd

> ⤵ 转下段 / continues in next segment

**[p213]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

> ⤴ 接上段 / continues from previous segment

**EN** Θ and x ∈Rd is:

**ZH** Θ 与 x ∈Rd 之乘法的实现，具体为：

**[p214]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** sin mθ1 sin mθ1 sin mθ2 sin mθ2

**ZH** sin mθ1 sin mθ1 sin mθ2 sin mθ2

> ⤵ 转下段 / continues in next segment

**[p215]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

> ⤴ 接上段 / continues from previous segment

**EN** cos mθ1 cos mθ1 cos mθ2 cos mθ2

**ZH** cos mθ1 cos mθ1 cos mθ2 cos mθ2

> ⤵ 转下段 / continues in next segment

**[p216]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

> ⤴ 接上段 / continues from previous segment

**EN** −x2

**ZH** −x2

> ⤵ 转下段 / continues in next segment

**[p217]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

> ⤴ 接上段 / continues from previous segment

**EN** x1 x2 x3 x4

**ZH** x1 x2 x3 x4

> ⤵ 转下段 / continues in next segment

**[p218]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** x1 −x4

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p219]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p220]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p221]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p222]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p223]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p224]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p225]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p226]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN**         

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p227]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** ⊗

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p228]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** ⊗

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p229]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** +

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p230]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** Θ,mx =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p231]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** ... sin mθd/2 sin mθd/2

**ZH** ... sin mθd/2 sin mθd/2

> ⤵ 转下段 / continues in next segment

**[p232]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** ... cos mθd/2 cos mθd/2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p233]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** ... −xd xd−1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p234]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** ... xd−1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p235]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.7

**EN** xd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p236]** · 公式，保留原文 / equation, kept verbatim · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.8

**EN** relative upper bound

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p237]** · 正文 / body · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.8

**EN** 50 100 150 200 250 relative distance

**ZH** 50 100 150 200 250 相对距离

> ⤵ 转下段 / continues in next segment

**[p238]** · 图表题注 / caption · §3.4.2 Computational efficient realization of rotary matrix multiplication · p.8

**EN** Figure 2: Long-term decay of RoPE.

**ZH** 图 2：RoPE 的远程衰减。

### 3.4.3 RoPE 的远程衰减

**[p240]** · 正文 / body · §3.4.3 Long-term decay of RoPE · p.8

**EN** We can group entries of vectors q = W qxm and k = W kxn in pairs, and the inner product of RoPE in Equation (16) can be written as a complex number multiplication.

**ZH** 我们可以将向量 q = W qxm 与 k = W kxn 的分量成对分组，于是式 (16) 中 RoPE 的内积可以写成复数乘法的形式。

**[p241]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN**  d/2−1 X

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p242]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** 

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p243]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Θ,mW qxm)⊺(Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p244]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** (Rd

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p245]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** [2i:2i+1]ei(m−n)θi

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p246]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Θ,nW kxn) = Re

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p247]** · 正文 / body · §3.4.3 Long-term decay of RoPE · p.8

**EN** where q[2i:2i+1] represents the 2ith to (2i + 1)th entries of q. Denote hi = q[2i:2i+1]k∗

**ZH** 其中 q[2i:2i+1] 表示 q 的第 2i 到第 (2i + 1) 个分量。记 hi = q[2i:2i+1]k∗

> ⤵ 转下段 / continues in next segment

**[p248]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** [2i:2i+1] and Sj = Pj−1

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p249]** · 正文 / body · §3.4.3 Long-term decay of RoPE · p.8

**EN** i=0 ei(m−n)θi, and let hd/2 = 0 and S0 = 0, we can rewrite the summation using Abel transformation d/2−1 X d/2−1 X d/2−1 X

**ZH** i=0 ei(m−n)θi，并令 hd/2 = 0、S0 = 0，则可利用 Abel 变换重写该求和式 d/2−1 X d/2−1 X d/2−1 X

> ⤵ 转下段 / continues in next segment

**[p250]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** [2i:2i+1]ei(m−n)θi =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p251]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Si+1(hi+1 −hi). (36)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p252]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** hi(Si+1 −Si) = −

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p253]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Thus,

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p254]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** d/2−1 X

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p255]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** d/2−1 X

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p256]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** =

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p257]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** [2i:2i+1]ei(m−n)θi

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p258]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Si+1(hi+1 −hi)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p259]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** d/2−1 X

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p260]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** ≤

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p261]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** |Si+1||(hi+1 −hi)|

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p262]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN**  d/2−1 X

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p263]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN**  

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p264]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** ≤

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p265]** · 公式，保留原文 / equation, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** |Si+1|

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p266]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** i |hi+1 −hi|

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p267]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** max

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p268]** · 图内文字，保留原文 / figure label, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Pd/2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p269]** · 表格数值，保留原文 / table body, kept verbatim · §3.4.3 Long-term decay of RoPE · p.8

**EN** Note that the value of 1 d/2

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p270]** · 正文 / body · §3.4.3 Long-term decay of RoPE · p.8

**EN** i=1 |Si| decay with the relative distance m −n increases by setting θi = 10000−2i/d, as shown in Figure (2).

**ZH** i=1 |Si| 会随着相对距离 m −n 的增大而衰减，只需设置 θi = 10000−2i/d，如图 (2) 所示。

# 4 实验与评估

**[p272]** · 正文 / body · §4 Experiments and Evaluation · p.8

**EN** We evaluate the proposed RoFormer on various NLP tasks as follows. We validate the performance of the proposed solution on machine translation task Section (4.1). Then, we compare our RoPE implementation with BERTDevlin et al. [2019] during the pre-training stage in Section (4.2). Based on the pre-trained model, in Section (4.3), we further carry out evaluations across different downstream tasks from GLUE benchmarksSingh et al. [2018]. In Addition, we conduct experiments using the proposed RoPE with the linear attention of PerFormer Choromanski et al. [2020] in

**ZH** 我们按如下方式在各种 NLP 任务上评估所提出的 RoFormer。我们在机器翻译任务第 (4.1) 节上验证所提解决方案的性能。然后，我们在预训练阶段将我们的 RoPE 实现与 BERTDevlin et al. [2019] 进行比较，见第 (4.2) 节。基于该预训练模型，在第 (4.3) 节中，我们进一步在来自 GLUE 基准Singh et al. [2018] 的不同下游任务上开展评估。此外，我们还使用 PerFormer Choromanski et al. [2020] 的线性注意力配合所提出的 RoPE 进行实验，详见

> ⤵ 转下段 / continues in next segment

**[p273]** · 图表题注 / caption · §4 Experiments and Evaluation · p.9

**EN** Table 1: The proposed RoFormer gives better BLEU scores compared to its baseline alternative Vaswani et al. [2017] on the WMT 2014 English-to-German translation taskBojar et al. [2014].

**ZH** 表 1：在 WMT 2014 英德翻译任务Bojar et al. [2014] 上，所提出的 RoFormer 相比其基线替代方案 Vaswani et al. [2017] 取得了更好的 BLEU 分数。

**[p274]** · 正文 / body · §4 Experiments and Evaluation · p.9

**EN** Model BLEU

**ZH** 模型 BLEU

> ⤵ 转下段 / continues in next segment

**[p275]** · 正文 / body · §4 Experiments and Evaluation · p.9

> ⤴ 接上段 / continues from previous segment

**EN** Transformer-baseVaswani et al. [2017] 27.3 RoFormer 27.5

**ZH** Transformer-baseVaswani et al. [2017] 27.3 RoFormer 27.5

> ⤵ 转下段 / continues in next segment

**[p276]** · 正文 / body · §4 Experiments and Evaluation · p.9

> ⤴ 接上段 / continues from previous segment

**EN** Section (4.4). By the end, additional tests on Chinese data are included in Section (4.5). All the experiments were run on two cloud severs with 4 x V100 GPUs.

**ZH** 第 (4.4) 节。最后，在中文数据上的额外测试包含在第 (4.5) 节中。所有实验均在两台配备 4 x V100 GPU 的云服务器上运行。

## 4.1 机器翻译

**[p278]** · 正文 / body · §4.1 Machine Translation · p.9

**EN** We first demonstrate the performance of RoFormer on sequence-to-sequence language translation tasks.

**ZH** 我们首先在序列到序列的语言翻译任务上展示 RoFormer 的性能。

### 4.1.1 实验设置

**[p280]** · 正文 / body · §4.1.1 Experimental Settings · p.9

**EN** We choose the standard WMT 2014 English-German datasetBojar et al. [2014], which consists of approximately 4.5 million sentence pairs. We compare to the transformer-based baseline alternative Vaswani et al. [2017].

**ZH** 我们选用标准的 WMT 2014 英德数据集 Bojar et al. [2014]，该数据集由约 4.5 百万个句对组成。我们与基于 transformer 的基线方案 Vaswani et al. [2017] 进行比较。

### 4.1.2 实现细节

**[p282]** · 正文 / body · §4.1.2 Implementation details · p.9

**EN** We carry out some modifications on self-attention layer of the baseline model Vaswani et al. [2017] to enable RoPE to its learning process. We replicate the setup for English-to-German translation with a vocabulary of 37k based on a joint source and target byte pair encoding(BPE)Sennrich et al. [2015]. During the evaluation, a single model is obtained by averaging the last 5 checkpoints. The result uses beam search with a beam size of 4 and length penalty 0.6. We implement the experiment in PyTorch in the fairseq toolkit (MIT License)Ott et al. [2019]. Our model is optimized with the Adam optimizer using β1 = 0.9, β2 = 0.98, learning rate is increased linearly from 1e −7 to 5e −4 and then decayed proportionally to the inverse square root of the step number. Label smoothing with 0.1 is also adopted. We report the BLEUPapineni et al. [2002] score on the test set as the final metric.

**ZH** 我们对基线模型 Vaswani et al. [2017] 的自注意力层进行了一些修改，使其学习过程能够使用 RoPE。我们复现了英德翻译的设置，基于联合源端与目标端的字节对编码（BPE）Sennrich et al. [2015]，词表规模为 37k。在评估过程中，对最后 5 个检查点取平均得到一个单一模型。结果使用束搜索，束大小为 4，长度惩罚为 0.6。我们在 fairseq 工具包（MIT License）Ott et al. [2019] 中用 PyTorch 实现该实验。我们的模型使用 Adam 优化器进行优化，β1 = 0.9，β2 = 0.98，学习率从 1e −7 线性增加到 5e −4，然后按步数平方根的倒数成比例衰减。同时采用了 0.1 的标签平滑。我们在测试集上报告 BLEU Papineni et al. [2002] 分数作为最终指标。

### 4.1.3 结果

**[p284]** · 正文 / body · §4.1.3 Results · p.9

**EN** We train the baseline model and our RoFormer under the same settings and report the results in Table (1). As can be seen, our model gives better BLEU scores compared to the baseline Transformer.

**ZH** 我们在相同的设置下训练基线模型和我们的 RoFormer，并在表 1 中报告结果。可以看出，与基线 Transformer 相比，我们的模型给出了更好的 BLEU 分数。

## 4.2 预训练语言建模

**[p286]** · 正文 / body · §4.2 Pre-training Language Modeling · p.9

**EN** The second experiment is to validate the performance of our proposal in terms of learning contextual representations. To achieve this, we replace the original sinusoidal position encoding of BERT with our RoPE during the pre-training step.

**ZH** 第二个实验旨在验证我们的方案在学习上下文表示方面的性能。为此，我们在预训练步骤中用我们的 RoPE 替换 BERT 原有的正弦位置编码。

### 4.2.1 实验设置

**[p288]** · 正文 / body · §4.2.1 Experimental Settings · p.9

**EN** We use the BookCorpus Zhu et al. [2015] and the Wikipedia Corpus Foundation [2021] from Huggingface Datasets library (Apache License 2.0) for pre-training. The corpus is further split into train and validation sets at 8:2 ratio. We use the masked language-modeling (MLM) loss values of the training process as an evaluation metric. The well-known BERT Devlin et al. [2019] is adopted as our baseline model. Note that we use bert-base-uncased in our experiments.

**ZH** 我们使用 Huggingface Datasets 库（Apache License 2.0）中的 BookCorpus Zhu et al. [2015] 和 Wikipedia Corpus Foundation [2021] 进行预训练。语料进一步按 8:2 的比例划分为训练集和验证集。我们使用训练过程中的掩码语言建模（MLM）损失值作为评估指标。我们采用广为人知的 BERT Devlin et al. [2019] 作为基线模型。注意，我们在实验中使用的是 bert-base-uncased。

### 4.2.2 实现细节

**[p290]** · 正文 / body · §4.2.2 Implementation details · p.9

**EN** For RoFormer, we replace the sinusoidal position encoding in the self-attention block of the baseline model with our proposed RoPE and realizes self-attention according to Equation (16). We train both BERT and RoFormer with batch size 64 and maximum sequence length of 512 for 100k steps. AdamW Loshchilov and Hutter [2017] is used as the optimizer with learning rate 1e-5.

**ZH** 对于 RoFormer，我们将基线模型自注意力模块中的正弦位置编码替换为我们提出的 RoPE，并按照式 (16) 实现自注意力。我们以批大小 64、最大序列长度 512 训练 BERT 和 RoFormer 各 100k 步。使用 AdamW Loshchilov and Hutter [2017] 作为优化器，学习率为 1e-5。

### 4.2.3 结果

**[p292]** · 正文 / body · §4.2.3 Results · p.9

**EN** The MLM loss during pre-training is shown on the left plot of Figure (3). Compare to the vanilla BERT, RoFormer experiences faster convergence.

**ZH** 预训练过程中的 MLM 损失展示在图 3 的左图中。与原始 BERT 相比，RoFormer 的收敛更快。

**[p293]** · 正文 / body · §4.2.3 Results · p.10

**EN** RoFormer BERT

**ZH** RoFormer BERT

> ⤵ 转下段 / continues in next segment

**[p294]** · 正文 / body · §4.2.3 Results · p.10

> ⤴ 接上段 / continues from previous segment

**EN** PerFormer w/. RoPE PerFormer w/o. RoPE

**ZH** PerFormer w/. RoPE PerFormer w/o. RoPE

> ⤵ 转下段 / continues in next segment

**[p295]** · 正文 / body · §4.2.3 Results · p.10

> ⤴ 接上段 / continues from previous segment

**EN** MLM Loss

**ZH** MLM 损失

> ⤵ 转下段 / continues in next segment

**[p296]** · 正文 / body · §4.2.3 Results · p.10

> ⤴ 接上段 / continues from previous segment

**EN** LM Loss

**ZH** LM 损失

> ⤵ 转下段 / continues in next segment

**[p297]** · 表格数值，保留原文 / table body, kept verbatim · §4.2.3 Results · p.10

**EN** 0 50 100 150 200 250 Train Steps (K)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p298]** · 表格数值，保留原文 / table body, kept verbatim · §4.2.3 Results · p.10

**EN** 0 20 40 60 80 100 Train Steps (K)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p299]** · 图表题注 / caption · §4.2.3 Results · p.10

**EN** Figure 3: Evaluation of RoPE in language modeling pre-training. Left: training loss for BERT and RoFormer. Right: training loss for PerFormer with and without RoPE.

**ZH** 图 3：RoPE 在语言建模预训练中的评估。左：BERT 与 RoFormer 的训练损失。右：PerFormer 在使用与不使用 RoPE 时的训练损失。

## 4.3 在 GLUE 任务上的微调

**[p301]** · 正文 / body · §4.3 Fine-tuning on GLUE tasks · p.10

**EN** Consistent with the previous experiments, we fine-tune the weights of our pre-trained RoFormer across various GLUE tasks in order to evaluate its generalization ability on the downstream NLP tasks.

**ZH** 与前文实验一致，我们在各种 GLUE 任务上微调预训练好的 RoFormer 的权重，以评估其在下游 NLP 任务上的泛化能力。

### 4.3.1 实验设置

**[p303]** · 正文 / body · §4.3.1 Experimental Settings · p.10

**EN** We look at several datasets from GLUE, i.e. MRPC Dolan and Brockett [2005], SST-2 Socher et al. [2013], QNLI Rajpurkar et al. [2016], STS-B Al-Natsheh [2017], QQP Chen et al. [2018b] and MNLI Williams et al. [2018]. We use F1-score for MRPC and QQP dataset, spearman correlation for STS-B, and accuracy for the remaining as the evaluation metrics.

**ZH** 我们考察了 GLUE 中的若干数据集，即 MRPC Dolan and Brockett [2005]、SST-2 Socher et al. [2013]、QNLI Rajpurkar et al. [2016]、STS-B Al-Natsheh [2017]、QQP Chen et al. [2018b] 和 MNLI Williams et al. [2018]。我们对 MRPC 和 QQP 数据集使用 F1 分数，对 STS-B 使用斯皮尔曼相关系数，对剩余数据集使用准确率作为评估指标。

### 4.3.2 实现细节

**[p305]** · 正文 / body · §4.3.2 Implementation details · p.10

**EN** We use Huggingface Transformers library (Apache License 2.0)Wolf et al. [2020] to fine-tune each of the aforementioned downstream tasks for 3 epochs, with a maximum sequence length of 512, batch size of 32 and learning rates 2,3,4,5e-5. Following Devlin et al. [2019], we report the best-averaged results on the validation set.

**ZH** 我们使用 Huggingface Transformers 库（Apache License 2.0）Wolf et al. [2020] 对上述每个下游任务微调 3 个轮次，最大序列长度为 512，批大小为 32，学习率为 2,3,4,5e-5。遵循 Devlin et al. [2019]，我们报告验证集上的最佳平均结果。

**[p306]** · 图表题注 / caption · §4.3.2 Implementation details · p.10

**EN** Table 2: Comparing RoFormer and BERT by fine tuning on downstream GLEU tasks.

**ZH** 表 2：在下游 GLEU 任务上通过微调比较 RoFormer 与 BERT。

**[p307]** · 表格数值，保留原文 / table body, kept verbatim · §4.3.2 Implementation details · p.10

**EN** Model MRPC SST-2 QNLI STS-B QQP MNLI(m/mm)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p308]** · 表格数值，保留原文 / table body, kept verbatim · §4.3.2 Implementation details · p.10

**EN** BERTDevlin et al. [2019] 88.9 93.5 90.5 85.8 71.2 84.6/83.4 RoFormer 89.5 90.7 88.0 87.0 86.4 80.2/79.8

**ZH** （同上，保留原文 / same as source, kept verbatim）

### 4.3.3 结果

**[p310]** · 正文 / body · §4.3.3 Results · p.10

**EN** The evaluation results of the fine-tuning tasks are reported in Table (2). As can be seen, RoFormer can significantly outperform BERT in three out of six datasets, and the improvements are considerable.

**ZH** 微调任务的评估结果报告在表 2 中。可以看出，RoFormer 在六个数据集中的三个上能够显著优于 BERT，且提升幅度可观。

## 4.4 带有 RoPE 的 PerFormer

**[p312]** · 正文 / body · §4.4 Performer with RoPE · p.10

**EN** Performer Choromanski et al. [2020] introduces an alternative attention mechanism, linear attention, which is designed to avoid quadratic computation cost that scales with input sequence length. As discussed in Section (3.3), the proposed RoPE can be easily implemented in the PerFormer model to realize the relative position encoding while keeping its linearly scaled complexity in self-attention. We demonstrate its performance with the pre-training task of language modeling.

**ZH** PerFormer Choromanski et al. [2020] 引入了一种替代的注意力机制，即线性注意力，其设计目的是避免随输入序列长度增长的二次计算开销。如第 3.3 节所述，所提出的 RoPE 可以很容易地在 PerFormer 模型中实现，从而在自注意力中实现相对位置编码，同时保持其线性伸缩的复杂度。我们通过语言建模的预训练任务展示了其性能。

### 4.4.1 实现细节

**[p314]** · 正文 / body · §4.4.1 Implementation details · p.11

**EN** We carry out tests on the Enwik8 dataset Mahoney [2006], which is from English Wikipedia that includes markup, special characters and text in other languages in addition to English text. We incorporate RoPE into the 12 layer char-based PerFormer with 768 dimensions and 12 heads2. To better illustrate the efficacy of RoPE, we report the loss curves of the pre-training process with and without RoPE under the same settings, i.e., learning rate 1e-4, batch size 128 and a fixed maximum sequence length of 1024, etc.

**ZH** 我们在 Enwik8 数据集 Mahoney [2006] 上进行测试，该数据集来自英文维基百科，除英文文本外，还包含标记、特殊字符以及其他语言的文本。我们将 RoPE 引入 768 维、12 个头的 12 层基于字符的 PerFormer。为更好地说明 RoPE 的有效性，我们报告了在相同设置（即学习率 1e-4、批大小 128 以及固定的最大序列长度 1024 等）下，使用和不使用 RoPE 的预训练过程的损失曲线。

### 4.4.2 结果

**[p316]** · 正文 / body · §4.4.2 Results · p.11

**EN** As shown on the right plot of Figure (3), substituting RoPE into Performer leads to rapid convergence and lower loss under the same amount of training steps. These improvements, in addition to the linear complexity, make Performer more attractive.

**ZH** 如图 3 右侧的图所示，在相同训练步数下，将 RoPE 替换进 Performer 会带来更快的收敛和更低的损失。这些改进连同线性复杂度一起，使 Performer 更具吸引力。

## 4.5 中文数据上的评估

**[p318]** · 正文 / body · §4.5 Evaluation on Chinese Data · p.11

**EN** In addition to experiments on English data, we show additional results on Chinese data. To validate the performance of RoFormer on long texts, we conduct experiments on long documents whose length exceeds 512 characters.

**ZH** 除英文数据上的实验之外，我们还给出了中文数据上的额外结果。为验证 RoFormer 在长文本上的性能，我们在长度超过 512 个字符的长文档上开展实验。

### 4.5.1 实现

**[p320]** · 正文 / body · §4.5.1 Implementation · p.11

**EN** In these experiments, we carried out some modifications on WoBERT Su [2020] by replacing the absolute position embedding with our proposed RoPE. As a cross-comparison with other pre-trained Transformer-based models in Chinese, i.e. BERT Devlin et al. [2019], WoBERT Su [2020], and NEZHA Wei et al. [2019], we tabulate their tokenization level and position embedding information in Table (3).

**ZH** 在这些实验中，我们对 WoBERT Su [2020] 作了一些修改，将绝对位置编码替换为我们提出的 RoPE。为与中文领域其他基于 Transformer 的预训练模型进行交叉比较，即 BERT Devlin et al. [2019]、WoBERT Su [2020] 和 NEZHA Wei et al. [2019]，我们在表 3 中列出了它们的词元化粒度与位置编码信息。

**[p321]** · 图表题注 / caption · §4.5.1 Implementation · p.11

**EN** Table 3: Cross-comparison between our RoFormer and other pre-trained models on Chinese data. 'abs' and 'rel' annotates absolute position embedding and relative position embedding, respectively.

**ZH** 表 3：我们的 RoFormer 与其他预训练模型在中文数据上的交叉比较。'abs' 与 'rel' 分别表示绝对位置编码和相对位置编码。

**[p322]** · 表格数值，保留原文 / table body, kept verbatim · §4.5.1 Implementation · p.11

**EN** Model BERTDevlin et al. [2019] WoBERTSu [2020] NEZHAWei et al. [2019] RoFormer

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p323]** · 表格数值，保留原文 / table body, kept verbatim · §4.5.1 Implementation · p.11

**EN** Tokenization level char word char word Position embedding abs. abs. rel. RoPE

**ZH** （同上，保留原文 / same as source, kept verbatim）

### 4.5.2 预训练

**[p325]** · 正文 / body · §4.5.2 Pre-training · p.11

**EN** We pre-train RoFormer on approximately 34GB of data collected from Chinese Wikipedia, news and forums. The pre-training is carried out in multiple stages with changing batch size and maximum input sequence length in order to adapt the model to various scenarios. As shown in Table (4), the accuracy of RoFormer elevates with an increasing upper bound of sequence length, which demonstrates the ability of RoFormer in dealing with long texts. We claim that this is the attribute to the excellent generalizability of the proposed RoPE.

**ZH** 我们在从中文维基百科、新闻和论坛收集的约 34GB 数据上预训练 RoFormer。预训练分多个阶段进行，各阶段的批大小和最大输入序列长度会发生变化，以使模型适应各种场景。如表 4 所示，RoFormer 的准确率随序列长度上限的增加而提升，这证明了 RoFormer 处理长文本的能力。我们认为这归因于所提出的 RoPE 优异的泛化能力。

**[p326]** · 图表题注 / caption · §4.5.2 Pre-training · p.11

**EN** Table 4: Pre-training strategy of RoFormer on Chinese dataset. The training procedure is divided into various consecutive stages. In each stage, we train the model with a specific combination of maximum sequence length and batch size.

**ZH** 表 4：RoFormer 在中文数据集上的预训练策略。训练过程被划分为多个连续阶段。在每个阶段，我们以特定的最大序列长度与批大小的组合训练模型。

**[p327]** · 表格数值，保留原文 / table body, kept verbatim · §4.5.2 Pre-training · p.11

**EN** Stage Max seq length Batch size Training steps Loss Accuracy

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p328]** · 表格数值，保留原文 / table body, kept verbatim · §4.5.2 Pre-training · p.11

**EN** 1 512 256 200k 1.73 65.0% 2 1536 256 12.5k 1.61 66.8% 3 256 256 120k 1.75 64.6% 4 128 512 80k 1.83 63.4% 5 1536 256 10k 1.58 67.4% 6 512 512 30k 1.66 66.2%

**ZH** （同上，保留原文 / same as source, kept verbatim）

### 4.5.3 下游任务与数据集

**[p330]** · 正文 / body · §4.5.3 Downstream Tasks & Dataset · pp.11-12

**EN** We choose Chinese AI and Law 2019 Similar Case Matching (CAIL2019-SCM)Xiao et al. [2019] dataset to illustrate the ability of RoFormer in dealing with long texts, i.e., semantic text matching. CAIL2019-SCM contains 8964 triplets of cases published by the Supreme People's Court of China. The input triplet, denoted as (A, B and C), are fact descriptions of three cases. The task is to predict whether the pair (A, B) is closer than (A, C) under a predefined similarity measure. Note that existing methods mostly cannot perform significantly on CAIL2019-SCM dataset due to the length of documents (i.e., mostly more than 512 characters). We split train, validation and test sets based on the well-known ratio 6:2:2.

**ZH** 我们选择中国人工智能与法律 2019 相似案例匹配（CAIL2019-SCM）Xiao et al. [2019] 数据集来展示 RoFormer 处理长文本的能力，即语义文本匹配。CAIL2019-SCM 包含中国最高人民法院公布的 8964 组案件三元组。输入三元组记为 (A, B 和 C)，是三个案件的事实描述。任务是预测在预定义的相似度度量下，(A, B) 是否比 (A, C) 更接近。需要注意的是，由于文档长度（即大多超过 512 个字符），现有方法大多无法在 CAIL2019-SCM 数据集上取得显著的表现。我们按照广为人知的 6:2:2 比例划分训练集、验证集和测试集。

### 4.5.4 结果

**[p332]** · 正文 / body · §4.5.4 Results · p.12

**EN** We apply the pre-trained RoFormer model to CAIL2019-SCM with different input lengths. The model is compared with the pre-trained BERT and WoBERT model on the same pre-training data, as shown in Table (5). With short text cut-offs, i.e., 512, the result from RoFormer is comparable to WoBERT and is slightly better than the BERT implementation. However, when increasing the maximum input text length to 1024, RoFormer outperforms WoBERT by an absolute improvement of 1.5%.

**ZH** 我们将预训练的 RoFormer 模型应用于不同输入长度的 CAIL2019-SCM。该模型与在相同预训练数据上预训练的 BERT 和 WoBERT 模型进行比较，如表 5 所示。在短文本截断的情况下，即 512，RoFormer 的结果与 WoBERT 相当，并略优于 BERT 实现。然而，当把最大输入文本长度增加到 1024 时，RoFormer 以 1.5% 的绝对提升优于 WoBERT。

**[p333]** · 图表题注 / caption · §4.5.4 Results · p.12

**EN** Table 5: Experiment results on CAIL2019-SCM task. Numbers in the first column denote the maximum cut-off sequence length. The results are presented in terms of percent accuracy.

**ZH** 表 5：CAIL2019-SCM 任务上的实验结果。第一列的数字表示最大截断序列长度。结果以准确率百分比表示。

**[p334]** · 正文 / body · §4.5.4 Results · p.12

**EN** Model Validation Test

**ZH** 模型 验证集 测试集

> ⤵ 转下段 / continues in next segment

**[p335]** · 表格数值，保留原文 / table body, kept verbatim · §4.5.4 Results · p.12

**EN** BERT-512 64.13% 67.77% WoBERT-512 64.07% 68.10% RoFormer-512 64.13% 68.29% RoFormer-1024 66.07% 69.79%

**ZH** （同上，保留原文 / same as source, kept verbatim）

### 4.5.5 本工作的局限性

**[p337]** · 正文 / body · §4.5.5 Limitations of the work · p.12

**EN** Although we provide theoretical groundings as well as promising experimental justifications, our method is limited by following facts:

**ZH** 尽管我们提供了理论依据以及有前景的实验验证，但我们的方法受到以下事实的限制：

**[p338]** · 正文 / body · §4.5.5 Limitations of the work · p.12

**EN** • Despite the fact that we mathematically format the relative position relations as rotations under 2D sub-spaces, there lacks of thorough explanations on why it converges faster than baseline models that incorporates other position encoding strategies. • Although we have proved that our model has favourable property of long-term decay for intern-token products, Section (3.3), which is similar to the existing position encoding mechanisms, our model shows superior performance on long texts than peer models, we have not come up with a faithful explanation.

**ZH** • 尽管我们在数学上将相对位置关系表述为二维子空间下的旋转，但对于它为何比采用其他位置编码策略的基线模型收敛得更快，仍缺乏充分的解释。 • 尽管我们已证明我们的模型在词元间乘积上具有良好的远程衰减性质，第 3.3 节，这与现有的位置编码机制相似，且我们的模型在长文本上表现出优于同类模型的性能，但我们尚未提出一个忠实的解释。

**[p339]** · 正文 / body · §4.5.5 Limitations of the work · p.12

**EN** Our proposed RoFormer is built upon the Transformer-based infrastructure, which requires hardware resources for pre-training purpose.

**ZH** 我们提出的 RoFormer 构建于基于 Transformer 的基础架构之上，这需要用于预训练目的的硬件资源。

# 5 结论

**[p341]** · 正文 / body · §5 Conclusions · p.12

**EN** In this work, we proposed a new position embedding method that incorporates explicit relative position dependency in self-attention to enhance the performance of transformer architectures. Our theoretical analysis indicates that relative position can be naturally formulated using vector production in self-attention, with absolution position information being encoded through a rotation matrix. In addition, we mathematically illustrated the advantageous properties of the proposed method when applied to the Transformer. Finally, experiments on both English and Chinese benchmark datasets demonstrate that our method encourages faster convergence in pre-training. The experimental results also show that our proposed RoFormer can achieve better performance on long texts task.

**ZH** 在本工作中，我们提出了一种新的位置编码方法，该方法将显式的相对位置依赖融入自注意力，以提升 Transformer 架构的性能。我们的理论分析表明，相对位置可以自然地借助自注意力中的向量乘积来表述，而绝对位置信息则通过旋转矩阵进行编码。此外，我们从数学上说明了所提方法在应用于 Transformer 时所具有的优势特性。最后，在英文与中文基准数据集上的实验表明，我们的方法能够促进预训练中更快的收敛。实验结果还表明，我们提出的 RoFormer 在长文本任务上能够取得更好的性能。

# References

**[p343]** · 参考文献，保留原文 / reference, kept verbatim · §References · pp.12-13

**EN** Jonas Gehring, Michael Auli, David Grangier, Denis Yarats, and Yann N Dauphin. Convolutional sequence to sequence learning. In International Conference on Machine Learning, pages 1243–1252. PMLR, 2017. Md. Amirul Islam, Sen Jia, and Neil D. B. Bruce. How much position information do convolutional neural networks encode? ArXiv, abs/2001.08248, 2020. Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, L ukasz Kaiser, and Illia Polosukhin. Attention is all you need. In I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett, editors, Advances in Neural Information Processing Systems, volume 30. Curran Associates, Inc., 2017. URL https://proceedings.neurips.cc/paper/2017/file/ 3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf. J. Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. Bert: Pre-training of deep bidirectional transformers for language understanding. In NAACL-HLT, 2019. A. Radford, Jeffrey Wu, R. Child, David Luan, Dario Amodei, and Ilya Sutskever. Language models are unsupervised multitask learners. 2019. Chulhee Yun, Srinadh Bhojanapalli, Ankit Singh Rawat, Sashank Reddi, and Sanjiv Kumar. Are transformers universal approximators of sequence-to-sequence functions? In International Conference on Learning Representations, 2020. URL https://openreview.net/forum?id=ByxRM0Ntvr. Zhenzhong Lan, Mingda Chen, Sebastian Goodman, Kevin Gimpel, Piyush Sharma, and Radu Soricut. Albert:

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p344]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.13

**EN** A lite bert for self-supervised learning of language representations. In International Conference on Learning Representations, 2020. URL https://openreview.net/forum?id=H1eA7AEtvS. Kevin Clark, Minh-Thang Luong, Quoc V. Le, and Christopher D. Manning. ELECTRA: Pre-training text encoders as discriminators rather than generators. In ICLR, 2020. URL https://openreview.net/pdf?id=r1xMH1BtvB. A. Radford and Karthik Narasimhan. Improving language understanding by generative pre-training. 2018. Ankur P. Parikh, Oscar Täckström, Dipanjan Das, and Jakob Uszkoreit. A decomposable attention model for natural language inference. In EMNLP, 2016. Peter Shaw, Jakob Uszkoreit, and Ashish Vaswani. Self-attention with relative position representations. In NAACL-HLT,

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p345]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.13

**EN** 2018. Cheng-Zhi Anna Huang, Ashish Vaswani, Jakob Uszkoreit, Noam Shazeer, I. Simon, C. Hawthorne, Andrew M. Dai, M. Hoffman, M. Dinculescu, and D. Eck. Music transformer. arXiv: Learning, 2018. Zihang Dai, Z. Yang, Yiming Yang, J. Carbonell, Quoc V. Le, and R. Salakhutdinov. Transformer-xl: Attentive language models beyond a fixed-length context. In ACL, 2019. Z. Yang, Zihang Dai, Yiming Yang, J. Carbonell, R. Salakhutdinov, and Quoc V. Le. Xlnet: Generalized autoregressive pretraining for language understanding. In NeurIPS, 2019. Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, W. Li, and Peter J. Liu. Exploring the limits of transfer learning with a unified text-to-text transformer. J. Mach. Learn. Res., 21: 140:1–140:67, 2020. Guolin Ke, Di He, and T. Liu. Rethinking positional encoding in language pre-training. ArXiv, abs/2006.15595, 2020. Pengcheng He, Xiaodong Liu, Jianfeng Gao, and Weizhu Chen. Deberta: Decoding-enhanced bert with disentangled attention. ArXiv, abs/2006.03654, 2020. Zhiheng Huang, Davis Liang, Peng Xu, and Bing Xiang. Improve transformer models with better relative position embeddings. In Findings of the Association for Computational Linguistics: EMNLP 2020, pages 3327–3335, Online, November 2020. Association for Computational Linguistics. doi:10.18653/v1/2020.findings-emnlp.298. URL https://www.aclweb.org/anthology/2020.findings-emnlp.298. Xuanqing Liu, Hsiang-Fu Yu, Inderjit S. Dhillon, and Cho-Jui Hsieh. Learning to encode position for transformer with continuous dynamical model. In Proceedings of the 37th International Conference on Machine Learning, ICML 2020, 13-18 July 2020, Virtual Event, volume 119 of Proceedings of Machine Learning Research, pages 6327–6335. PMLR, 2020. URL http://proceedings.mlr.press/v119/liu20n.html. Tian Qi Chen, Yulia Rubanova, Jesse Bettencourt, and David Duvenaud. Neural ordinary differential equations. In Samy Bengio, Hanna M. Wallach, Hugo Larochelle, Kristen Grauman, Nicolò Cesa-Bianchi, and Roman Garnett, editors, Advances in Neural Information Processing Systems 31: Annual Conference on Neural Information Processing Systems 2018, NeurIPS 2018, December 3-8, 2018, Montréal, Canada, pages 6572–6583, 2018a. URL https: //proceedings.neurips.cc/paper/2018/hash/69386f6bb1dfed68692a24c8686939b9-Abstract.html. Benyou Wang, Donghao Zhao, Christina Lioma, Qiuchi Li, Peng Zhang, and Jakob Grue Simonsen. Encoding word order in complex embeddings. In International Conference on Learning Representations, 2020.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p346]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.13

**EN** URL https://openreview.net/forum?id=Hke-WTVtwr. Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas, and François Fleuret. Transformers are rnns: Fast autoregressive transformers with linear attention. In International Conference on Machine Learning, pages 5156–5165. PMLR, 2020. Zhuoran Shen, Mingyuan Zhang, Haiyu Zhao, Shuai Yi, and Hongsheng Li. Efficient attention: Attention with linear complexities. In Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision, pages 3531–3539, 2021.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p347]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** Amapreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel Bowman. Glue: A multi-task benchmark and analysis platform for natural language understanding. 04 2018. Krzysztof Choromanski, Valerii Likhosherstov, David Dohan, Xingyou Song, A. Gane, Tamás Sarlós, Peter Hawkins, J. Davis, Afroz Mohiuddin, Lukasz Kaiser, David Belanger, Lucy J. Colwell, and Adrian Weller. Rethinking attention with performers. ArXiv, abs/2009.14794, 2020.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p348]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** Ondrej Bojar, Christian Buck, Christian Federmann, Barry Haddow, Philipp Koehn, Johannes Leveling, Christof Monz, Pavel Pecina, Matt Post, Herve Saint-Amand, Radu Soricut, Lucia Specia, and Alevs Tamchyna. Findings of the 2014 workshop on statistical machine translation. pages 12–58, 06 2014. doi:10.3115/v1/W14-3302.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p349]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** Rico Sennrich, Barry Haddow, and Alexandra Birch. Neural machine translation of rare words with subword units. 08

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p350]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** 2015. Myle Ott, Sergey Edunov, Alexei Baevski, Angela Fan, Sam Gross, Nathan Ng, David Grangier, and Michael Auli.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p351]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** fairseq: A fast, extensible toolkit for sequence modeling. pages 48–53, 01 2019. doi:10.18653/v1/N19-4009. Kishore Papineni, Salim Roukos, Todd Ward, and Wei Jing Zhu. Bleu: a method for automatic evaluation of machine translation. 10 2002. doi:10.3115/1073083.1073135. Yukun Zhu, Ryan Kiros, Richard Zemel, Ruslan Salakhutdinov, Raquel Urtasun, Antonio Torralba, and Sanja Fidler.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p352]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** Aligning books and movies: Towards story-like visual explanations by watching movies and reading books. In arXiv preprint arXiv:1506.06724, 2015. Wikimedia Foundation. Wikimedia downloads, https://dumps.wikimedia.org, 2021. Ilya Loshchilov and Frank Hutter. Decoupled Weight Decay Regularization. arXiv e-prints, art. arXiv:1711.05101, November 2017. William B. Dolan and Chris Brockett. Automatically constructing a corpus of sentential paraphrases. In Proceedings of the Third International Workshop on Paraphrasing (IWP2005), 2005. URL https://www.aclweb.org/ anthology/I05-5002. Richard Socher, A. Perelygin, J.Y. Wu, J. Chuang, C.D. Manning, A.Y. Ng, and C. Potts. Recursive deep models for semantic compositionality over a sentiment treebank. EMNLP, 1631:1631–1642, 01 2013. Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and Percy Liang. Squad: 100,000+ questions for machine Hussein Al-Natsheh. Udl at semeval-2017 task 1: Semantic textual similarity estimation of english sentence pairs using regression model over pairwise features. 08 2017. Z. Chen, H. Zhang, and L. Zhang, X.and Zhao. Quora question pairs., 2018b. URL https://www.kaggle.com/c/ quora-question-pairs.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p353]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** Adina Williams, Nikita Nangia, and Samuel Bowman. A broad-coverage challenge corpus for sentence understanding through inference. pages 1112–1122, 01 2018. doi:10.18653/v1/N18-1101. Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, Joe Davison, Sam Shleifer, Patrick von Platen, Clara Ma, Yacine Jernite, Julien Plu, Canwen Xu, Teven Le Scao, Sylvain Gugger, Mariama Drame, Quentin Lhoest, and Alexander M. Rush. Transformers: State-of-the-art natural language processing. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pages 38–45, Online, October 2020. Association for Computational Linguistics. URL https://www.aclweb.org/anthology/2020.emnlp-demos.6. Matt Mahoney. Large text compression benchmark, http://www.mattmahoney.net/dc/text.html, 2006. Jianlin Su. Wobert: Word-based chinese bert model - zhuiyiai. Technical report, 2020. URL https://github.com/ ZhuiyiTechnology/WoBERT.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p354]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.14

**EN** Victor Junqiu Wei, Xiaozhe Ren, Xiaoguang Li, Wenyong Huang, Yi Liao, Yasheng Wang, Jiashu Lin, Xin Jiang, Xiao Chen, and Qun Liu. Nezha: Neural contextualized representation for chinese language understanding. 08 2019. Chaojun Xiao, Haoxi Zhong, Zhipeng Guo, Cunchao Tu, Zhiyuan Liu, Maosong Sun, Tianyang Zhang, Xianpei Han, Zhen hu, Heng Wang, and Jianfeng Xu. Cail2019-scm: A dataset of similar case matching in legal domain. 11 2019.

**ZH** （同上，保留原文 / same as source, kept verbatim）

---

## 术语表 / Terminology

| English | 中文 | 原文变体 | 禁止译法 | 首现 |
|---|---|---|---|---|
| RoPE | RoPE | — | — | p000 |
| RoFormer | RoFormer | — | — | p000 |
| Rotary Position Embedding | 旋转位置编码 | rotary position embedding, rotary position embeddings, rotary embedding, Rotary Position Embeddings | 旋转式位置编码, 轮转位置编码 | p000 |
| position embedding | 位置编码 | position embeddings, positional embedding, positional embeddings | 位置嵌入 | p010 |
| self-attention | 自注意力 | self attention, self-attentions | 自关注 | p006 |
| attention | 注意力 | — | 关注度 | p006 |
| pre-training | 预训练 | pretraining, pre-trained, pretrained | 预学习 | p002 |
| fine-tuning | 微调 | fine-tune, fine-tuned, finetune, finetuning | 精调 | p020 |
| rotation matrix | 旋转矩阵 | rotation matrices | — | p030 |
| rotation | 旋转 | — | — | p030 |
| relative position | 相对位置 | relative positions, relative positional | — | p030 |
| absolute position | 绝对位置 | absolute positional, absolute positions | — | p030 |
| long-term decay | 远程衰减 | — | — | p033 |
| position-agnostic | 位置无关 | — | — | p008 |
| token | 词元 | tokens | 令牌 | p030 |
| sequence | 序列 | sequences | — | p006 |
| representation | 表示 | representations | 表征 | p004 |
| hidden state | 隐状态 | hidden states | 隐藏状态 | p030 |
| perplexity | 困惑度 | — | — | p060 |
| downstream task | 下游任务 | downstream tasks | — | p004 |
| linear attention | 线性注意力 | — | — | p033 |
| flash attention | FlashAttention | FlashAttention, flash-attention | — | p050 |
| BERT | BERT | — | — | p004 |
| GLUE | GLUE | — | — | p070 |
| NLP | NLP | — | — | p002 |
| BLEU | BLEU | — | — | p060 |
| CNNs | CNN | CNN | — | p008 |
| PerFormer | PerFormer | — | — | p008 |
| WoBERT | WoBERT | — | — | p070 |
| CAIL2019-SCM | CAIL2019-SCM | — | — | p075 |
| complexity | 复杂度 | — | — | p033 |
| convergence | 收敛 | — | — | p055 |
| generalization | 泛化 | generalisation | — | p004 |
