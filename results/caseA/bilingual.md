# 注意力就是你所需要的一切

- 原文 / source: `attention-1706.03762.pdf` · 15 页 / pages
- 段落 / segments: 228 · 可译 / translatable: 115
- 生成工具 / tool: `literature-bilingual-translation` v1.0.0 (`segment.py` → `assemble.py`)
- 核验 / verification: **pass** · 覆盖 100.0% · 阻断 0 · 警告 0

> 阅读方式：每个 `[段落号]` 块给出原文与译文。原文中 `§` 后为章节，`p.` 后为页码。标记为「保留原文」的块（参考文献、表格数值、图内文字、公式）不做翻译。

---

**[p000]** · 标题 / title · §— · p.1

**EN** Attention Is All You Need

**ZH** 注意力就是你所需要的一切

**[p001]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Ashish Vaswani∗

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p002]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Noam Shazeer∗

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p003]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Niki Parmar∗ Google Research nikip@google.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p004]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Jakob Uszkoreit∗ Google Research usz@google.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p005]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Google Brain avaswani@google.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p006]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Google Brain noam@google.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p007]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Llion Jones∗ Google Research llion@google.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p008]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Aidan N. Gomez∗† University of Toronto aidan@cs.toronto.edu

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p009]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Łukasz Kaiser∗

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p010]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Google Brain lukaszkaiser@google.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p011]** · 著者信息，保留原文 / byline, kept verbatim · §— · p.1

**EN** Illia Polosukhin∗‡ illia.polosukhin@gmail.com

**ZH** （同上，保留原文 / same as source, kept verbatim）

# 摘要

**[p013]** · 正文 / body · §Abstract · p.1

**EN** The dominant sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder and a decoder. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 Englishto-German translation task, improving over the existing best results, including ensembles, by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.8 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature. We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing both with large and limited training data.

**ZH** 主流的序列转导模型基于包含编码器和解码器的复杂循环或卷积神经网络。性能最佳的模型还通过注意力机制将编码器与解码器连接起来。我们提出了一种新的简单网络架构——Transformer，它完全基于注意力机制，彻底摒弃了循环与卷积。在两个机器翻译任务上的实验表明，这些模型在质量上更优，同时可并行性更强，训练所需时间显著更少。我们的模型在 WMT 2014 英德翻译任务上取得了 28.4 BLEU，较包括集成模型在内的现有最佳结果提升超过 2 BLEU。在 WMT 2014 英法翻译任务上，我们的模型在 8 块 GPU 上训练 3.5 天后，确立了 41.8 的单模型最新最佳 BLEU 分数，而这仅相当于文献中最佳模型训练成本的一小部分。我们将 Transformer 成功应用于英语成分句法分析，无论训练数据充足还是有限，都表明它能很好地泛化到其他任务。

**[p014]** · 正文 / body · §Abstract · p.1

**EN** ∗Equal contribution. Listing order is random. Jakob proposed replacing RNNs with self-attention and started the effort to evaluate this idea. Ashish, with Illia, designed and implemented the first Transformer models and has been crucially involved in every aspect of this work. Noam proposed scaled dot-product attention, multi-head attention and the parameter-free position representation and became the other person involved in nearly every detail. Niki designed, implemented, tuned and evaluated countless model variants in our original codebase and tensor2tensor. Llion also experimented with novel model variants, was responsible for our initial codebase, and efficient inference and visualizations. Lukasz and Aidan spent countless long days designing various parts of and implementing tensor2tensor, replacing our earlier codebase, greatly improving results and massively accelerating our research.

**ZH** ∗同等贡献。署名顺序为随机。Jakob 提出用自注意力替代 RNN，并启动了评估这一想法的工作。Ashish 与 Illia 一起设计并实现了最早的 Transformer 模型，并在本工作的每一个方面都发挥了关键作用。Noam 提出了缩放点积注意力、多头注意力以及无参数的位置表示，并成为几乎参与每一处细节的另一位成员。Niki 在我们最初的代码库和 tensor2tensor 中设计、实现、调优并评估了无数模型变体。Llion 也试验了新颖的模型变体，负责我们最初的代码库，以及高效的推理与可视化。Lukasz 和 Aidan 花费了无数漫长的日子设计 tensor2tensor 的各个部分并加以实现，用它替换了我们早先的代码库，大幅提升了结果，并极大地加速了我们的研究。

**[p015]** · 正文 / body · §Abstract · p.1

**EN** †Work performed while at Google Brain. ‡Work performed while at Google Research.

**ZH** †在 Google Brain 工作期间完成。‡在 Google Research 工作期间完成。

**[p016]** · 正文 / body · §Abstract · p.1

**EN** 31st Conference on Neural Information Processing Systems (NIPS 2017), Long Beach, CA, USA.

**ZH** 第 31 届神经信息处理系统大会 (NIPS 2017)，美国加利福尼亚州长滩。

# 1 引言

**[p018]** · 正文 / body · §1 Introduction · p.2

**EN** Recurrent neural networks, long short-term memory [13] and gated recurrent [7] neural networks in particular, have been firmly established as state of the art approaches in sequence modeling and transduction problems such as language modeling and machine translation [35, 2, 5]. Numerous efforts have since continued to push the boundaries of recurrent language models and encoder-decoder architectures [38, 24, 15].

**ZH** 循环神经网络，尤其是长短期记忆 [13] 和门控循环 [7] 神经网络，已被牢固确立为序列建模与转导问题（如语言建模和机器翻译）中的最新方法 [35, 2, 5]。此后，众多努力不断拓展循环语言模型与编码器-解码器架构的边界 [38, 24, 15]。

**[p019]** · 正文 / body · §1 Introduction · p.2

**EN** Recurrent models typically factor computation along the symbol positions of the input and output sequences. Aligning the positions to steps in computation time, they generate a sequence of hidden states ht, as a function of the previous hidden state ht−1 and the input for position t. This inherently sequential nature precludes parallelization within training examples, which becomes critical at longer sequence lengths, as memory constraints limit batching across examples. Recent work has achieved significant improvements in computational efficiency through factorization tricks [21] and conditional computation [32], while also improving model performance in case of the latter. The fundamental constraint of sequential computation, however, remains.

**ZH** 循环模型通常沿输入序列和输出序列的符号位置对计算进行分解。将位置与计算时间中的步骤对齐，它们生成一个隐藏状态序列 ht，作为前一个隐藏状态 ht−1 与位置 t 处输入的函数。这种固有的顺序性使得训练样本内部的并行化无法实现，而在序列更长时这一点变得至关重要，因为内存约束限制了对样本进行批处理。近期的工作通过分解技巧 [21] 与条件计算 [32] 在计算效率上取得了显著改进，其中后者同时还提升了模型性能。然而，顺序计算这一根本性的约束依然存在。

**[p020]** · 正文 / body · §1 Introduction · p.2

**EN** Attention mechanisms have become an integral part of compelling sequence modeling and transduction models in various tasks, allowing modeling of dependencies without regard to their distance in the input or output sequences [2, 19]. In all but a few cases [27], however, such attention mechanisms are used in conjunction with a recurrent network.

**ZH** 注意力机制已成为各种任务中引人注目的序列建模与转导模型不可或缺的组成部分，它使得依赖关系的建模不必考虑其在输入序列或输出序列中的距离 [2, 19]。然而，除少数情况外 [27]，此类注意力机制都是与循环网络结合使用的。

**[p021]** · 正文 / body · §1 Introduction · p.2

**EN** In this work we propose the Transformer, a model architecture eschewing recurrence and instead relying entirely on an attention mechanism to draw global dependencies between input and output. The Transformer allows for significantly more parallelization and can reach a new state of the art in translation quality after being trained for as little as twelve hours on eight P100 GPUs.

**ZH** 在本工作中，我们提出 Transformer，这是一种摒弃循环、转而完全依赖注意力机制来刻画输入与输出之间全局依赖的模型架构。Transformer 允许显著更多的并行化，并且在八块 P100 GPU 上仅训练十二小时之后，便能在翻译质量上达到新的最先进水平。

# 2 背景

**[p023]** · 正文 / body · §2 Background · p.2

**EN** The goal of reducing sequential computation also forms the foundation of the Extended Neural GPU [16], ByteNet [18] and ConvS2S [9], all of which use convolutional neural networks as basic building block, computing hidden representations in parallel for all input and output positions. In these models, the number of operations required to relate signals from two arbitrary input or output positions grows in the distance between positions, linearly for ConvS2S and logarithmically for ByteNet. This makes it more difficult to learn dependencies between distant positions [12]. In the Transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention-weighted positions, an effect we counteract with Multi-Head Attention as described in section 3.2.

**ZH** 减少顺序计算这一目标同样构成了 Extended Neural GPU [16]、ByteNet [18] 与 ConvS2S [9] 的基础，它们都以卷积神经网络作为基本构建模块，为所有输入与输出位置并行地计算隐藏表示。在这些模型中，关联来自两个任意输入或输出位置的信号所需的运算数量随位置之间的距离增长，对 ConvS2S 而言是线性的，对 ByteNet 而言是对数的。这使得学习相距较远位置之间的依赖关系更为困难 [12]。在 Transformer 中，这一点被减少为常数数量的运算，尽管其代价是由于对注意力加权位置进行平均而降低了有效分辨率，我们通过第 3.2 节所述的多头注意力来抵消这一效应。

**[p024]** · 正文 / body · §2 Background · p.2

**EN** Self-attention, sometimes called intra-attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. Self-attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task-independent sentence representations [4, 27, 28, 22].

**ZH** 自注意力，有时被称为内部注意力，是一种将一个单一序列的不同位置相互关联、以便计算该序列的表示的注意力机制。自注意力已在多种任务中得到成功应用，包括阅读理解、生成式摘要、文本蕴含以及学习与任务无关的句子表示 [4, 27, 28, 22]。

**[p025]** · 正文 / body · §2 Background · p.2

**EN** End-to-end memory networks are based on a recurrent attention mechanism instead of sequencealigned recurrence and have been shown to perform well on simple-language question answering and language modeling tasks [34].

**ZH** 端到端记忆网络基于循环注意力机制，而非序列对齐的循环，并且已被证明在简单语言问答与语言建模任务上表现良好 [34]。

**[p026]** · 正文 / body · §2 Background · p.2

**EN** To the best of our knowledge, however, the Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using sequencealigned RNNs or convolution. In the following sections, we will describe the Transformer, motivate self-attention and discuss its advantages over models such as [17, 18] and [9].

**ZH** 然而，据我们所知，Transformer 是第一个完全依赖自注意力来计算其输入与输出的表示、而不使用序列对齐的 RNN 或卷积的转导模型。在接下来的各节中，我们将描述 Transformer，阐明自注意力的动机，并讨论其相对于 [17, 18] 与 [9] 等模型的优势。

# 3 模型架构

**[p028]** · 正文 / body · §3 Model Architecture · p.2

**EN** Most competitive neural sequence transduction models have an encoder-decoder structure [5, 2, 35]. Here, the encoder maps an input sequence of symbol representations (x1, ..., xn) to a sequence of continuous representations z = (z1, ..., zn). Given z, the decoder then generates an output sequence (y1, ..., ym) of symbols one element at a time. At each step the model is auto-regressive [10], consuming the previously generated symbols as additional input when generating the next.

**ZH** 大多数具有竞争力的神经序列转导模型都采用编码器-解码器结构 [5, 2, 35]。其中，编码器将符号表示构成的输入序列 (x1, ..., xn) 映射为连续表示构成的序列 z = (z1, ..., zn)。给定 z 后，解码器便一次一个元素地生成符号输出序列 (y1, ..., ym)。在每一步中，模型都是自回归的 [10]，即在生成下一个符号时将先前生成的符号作为额外输入加以利用。

**[p029]** · 图表题注 / caption · §3 Model Architecture · p.3

**EN** Figure 1: The Transformer - model architecture.

**ZH** 图 1：Transformer - 模型架构。

**[p030]** · 正文 / body · §3 Model Architecture · p.3

**EN** The Transformer follows this overall architecture using stacked self-attention and point-wise, fully connected layers for both the encoder and decoder, shown in the left and right halves of Figure 1, respectively.

**ZH** Transformer 遵循这一总体架构，在编码器和解码器中均使用堆叠的自注意力层与逐点全连接层，二者分别如图 1 的左半部分和右半部分所示。

## 3.1 编码器与解码器堆栈

**[p032]** · 正文 / body · §3.1 Encoder and Decoder Stacks · p.3

**EN** Encoder: The encoder is composed of a stack of N = 6 identical layers. Each layer has two sub-layers. The first is a multi-head self-attention mechanism, and the second is a simple, positionwise fully connected feed-forward network. We employ a residual connection [11] around each of the two sub-layers, followed by layer normalization [1]. That is, the output of each sub-layer is LayerNorm(x + Sublayer(x)), where Sublayer(x) is the function implemented by the sub-layer itself. To facilitate these residual connections, all sub-layers in the model, as well as the embedding layers, produce outputs of dimension dmodel = 512.

**ZH** 编码器：编码器由 N = 6 个相同层堆叠而成。每一层包含两个子层。第一个子层是多头自注意力机制，第二个子层是简单的逐位置全连接前馈网络。我们在这两个子层周围各使用一个残差连接 [11]，随后进行层归一化 [1]。也就是说，每个子层的输出为 LayerNorm(x + Sublayer(x))，其中 Sublayer(x) 是该子层本身所实现的函数。为便于实现这些残差连接，模型中所有子层以及嵌入层所产生输出的维度均为 dmodel = 512。

**[p033]** · 正文 / body · §3.1 Encoder and Decoder Stacks · p.3

**EN** Decoder: The decoder is also composed of a stack of N = 6 identical layers. In addition to the two sub-layers in each encoder layer, the decoder inserts a third sub-layer, which performs multi-head attention over the output of the encoder stack. Similar to the encoder, we employ residual connections around each of the sub-layers, followed by layer normalization. We also modify the self-attention sub-layer in the decoder stack to prevent positions from attending to subsequent positions. This masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i.

**ZH** 解码器：解码器同样由 N = 6 个相同层堆叠而成。除了每个编码器层中的两个子层之外，解码器还插入了第三个子层，该子层对编码器堆栈的输出执行多头注意力。与编码器类似，我们在每个子层周围使用残差连接，随后进行层归一化。我们还修改了解码器堆栈中的自注意力子层，以防止各位置关注后续位置。这种掩蔽，再加上输出嵌入向后偏移一个位置这一事实，确保了位置 i 的预测只能依赖于小于 i 的位置上的已知输出。

## 3.2 注意力

**[p035]** · 正文 / body · §3.2 Attention · p.3

**EN** An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors. The output is computed as a weighted sum

**ZH** 注意力函数可以描述为将一个查询和一组键-值对映射为一个输出，其中查询、键、值和输出均为向量。输出的计算方式是对各值进行加权求和。

> ⤵ 转下段 / continues in next segment

**[p036]** · 正文 / body · §3.2 Attention · p.4

> ⤴ 接上段 / continues from previous segment

**EN** Scaled Dot-Product Attention

**ZH** 缩放点积注意力

> ⤵ 转下段 / continues in next segment

**[p037]** · 正文 / body · §3.2 Attention · p.4

> ⤴ 接上段 / continues from previous segment

**EN** Multi-Head Attention

**ZH** 多头注意力

> ⤵ 转下段 / continues in next segment

**[p038]** · 图表题注 / caption · §3.2 Attention · p.4

**EN** Figure 2: (left) Scaled Dot-Product Attention. (right) Multi-Head Attention consists of several attention layers running in parallel.

**ZH** 图 2：（左）缩放点积注意力。（右）多头注意力由若干并行运行的注意力层组成。

**[p039]** · 正文 / body · §3.2 Attention · p.4

**EN** of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key.

**ZH** 其中，赋予每个值的权重由查询与相应键的相容性函数计算得到。

### 3.2.1 缩放点积注意力

**[p041]** · 正文 / body · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** We call our particular attention "Scaled Dot-Product Attention" (Figure 2). The input consists of queries and keys of dimension dk, and values of dimension dv. We compute the dot products of the query with all keys, divide each by √dk, and apply a softmax function to obtain the weights on the values.

**ZH** 我们将本文所采用的特定注意力称为“缩放点积注意力”（图 2）。其输入由维度为 dk 的查询与键，以及维度为 dv 的值组成。我们计算查询与所有键的点积，将每个点积除以 √dk，并应用 softmax 函数以获得作用于各值的权重。

**[p042]** · 正文 / body · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** In practice, we compute the attention function on a set of queries simultaneously, packed together into a matrix Q. The keys and values are also packed together into matrices K and V . We compute the matrix of outputs as:

**ZH** 在实践中，我们同时在一组查询上计算注意力函数，将这些查询打包成一个矩阵 Q。键和值同样被分别打包成矩阵 K 和 V 。我们按如下方式计算输出矩阵：

**[p043]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** Attention(Q, K, V ) = softmax(QKT

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p044]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** √dk

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p045]** · 公式，保留原文 / equation, kept verbatim · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** )V (1)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p046]** · 正文 / body · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** The two most commonly used attention functions are additive attention [2], and dot-product (multiplicative) attention. Dot-product attention is identical to our algorithm, except for the scaling factor of 1 √dk . Additive attention computes the compatibility function using a feed-forward network with a single hidden layer. While the two are similar in theoretical complexity, dot-product attention is much faster and more space-efficient in practice, since it can be implemented using highly optimized matrix multiplication code.

**ZH** 最常用的两种注意力函数是加性注意力 [2] 与点积（乘性）注意力。除缩放因子 1 √dk 之外，点积注意力与我们的算法完全相同。加性注意力使用带有一个隐藏层的前馈网络来计算兼容性函数。尽管二者在理论复杂度上相近，但在实践中点积注意力要快得多，也更节省空间，因为它可以用高度优化的矩阵乘法代码来实现。

**[p047]** · 正文 / body · §3.2.1 Scaled Dot-Product Attention · p.4

**EN** While for small values of dk the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of dk [3]. We suspect that for large values of dk, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients 4. To counteract this effect, we scale the dot products by 1 √dk .

**ZH** 虽然对于较小的 dk 值，两种机制的表现相似，但对较大的 dk 值而言，加性注意力在不做缩放的情况下优于点积注意力 [3]。我们推测，对于较大的 dk 值，点积的幅值会变得很大，从而把 softmax 函数推入其梯度极小的区域 4。为抵消这一影响，我们用 1 √dk 对点积进行缩放。

### 3.2.2 多头注意力

**[p049]** · 正文 / body · §3.2.2 Multi-Head Attention · p.4

**EN** Instead of performing a single attention function with dmodel-dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values h times with different, learned linear projections to dk, dk and dv dimensions, respectively. On each of these projected versions of queries, keys and values we then perform the attention function in parallel, yielding dv-dimensional 4To illustrate why the dot products get large, assume that the components of q and k are independent random variables with mean 0 and variance 1. Then their dot product, q · k = Pdk i=1 qiki, has mean 0 and variance dk.

**ZH** 我们没有用 dmodel 维的键、值和查询去执行单个注意力函数，而是发现：用 h 个不同的、可学习的线性投影，把查询、键和值分别线性投影到 dk、dk 和 dv 维度，是有益的。随后，我们在这些查询、键和值的每个投影版本上并行地执行注意力函数，得到 dv 维的 4为了说明点积为何会变大，假设 q 和 k 的分量是均值为 0、方差为 1 的独立随机变量。那么它们的点积 q · k = Pdk i=1 qiki 均值为 0，方差为 dk。

**[p050]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

**EN** output values. These are concatenated and once again projected, resulting in the final values, as depicted in Figure 2.

**ZH** 输出值。这些输出值被拼接起来并再次进行投影，得到最终的值，如图 2 所示。

**[p051]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

**EN** Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. With a single attention head, averaging inhibits this.

**ZH** 多头注意力使模型能够联合关注来自不同位置上不同表示子空间的信息。若只有单个注意力头，取平均会抑制这种能力。

**[p052]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

**EN** MultiHead(Q, K, V ) = Concat(head1, ..., headh)W O

**ZH** MultiHead(Q, K, V ) = Concat(head1, ..., headh)W O

> ⤵ 转下段 / continues in next segment

**[p053]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** where headi = Attention(QW Q

**ZH** 其中 headi = Attention(QW Q

> ⤵ 转下段 / continues in next segment

**[p054]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** i , KW K

**ZH** i , KW K

> ⤵ 转下段 / continues in next segment

**[p055]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** i , V W V

**ZH** i , V W V

> ⤵ 转下段 / continues in next segment

**[p056]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** i )

**ZH** i )

> ⤵ 转下段 / continues in next segment

**[p057]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** Where the projections are parameter matrices W Q

**ZH** 其中这些投影是参数矩阵 W Q

> ⤵ 转下段 / continues in next segment

**[p058]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** i ∈Rdmodel×dv and W O ∈Rhdv×dmodel.

**ZH** i ∈Rdmodel×dv 以及 W O ∈Rhdv×dmodel。

**[p059]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

**EN** i ∈Rdmodel×dk, W V

**ZH** i ∈Rdmodel×dk, W V

> ⤵ 转下段 / continues in next segment

**[p060]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** i ∈Rdmodel×dk, W K

**ZH** i ∈Rdmodel×dk, W K

> ⤵ 转下段 / continues in next segment

**[p061]** · 正文 / body · §3.2.2 Multi-Head Attention · p.5

> ⤴ 接上段 / continues from previous segment

**EN** In this work we employ h = 8 parallel attention layers, or heads. For each of these we use dk = dv = dmodel/h = 64. Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality.

**ZH** 在本工作中，我们采用 h = 8 个并行的注意力层，即头。对于其中的每一个，我们取 dk = dv = dmodel/h = 64。由于每个头的维度降低，总的计算代价与具有完整维度的单头注意力相近。

### 3.2.3 注意力在我们模型中的应用

**[p063]** · 正文 / body · §3.2.3 Applications of Attention in our Model · p.5

**EN** The Transformer uses multi-head attention in three different ways:

**ZH** Transformer 以三种不同的方式使用多头注意力：

**[p064]** · 正文 / body · §3.2.3 Applications of Attention in our Model · p.5

**EN** • In "encoder-decoder attention" layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. This allows every position in the decoder to attend over all positions in the input sequence. This mimics the typical encoder-decoder attention mechanisms in sequence-to-sequence models such as [38, 2, 9].

**ZH** • 在“编码器-解码器注意力”层中，查询来自前一个解码器层，而记忆键和记忆值来自编码器的输出。这使得解码器中的每个位置都能关注输入序列中的所有位置。这模仿了诸如 [38, 2, 9] 等序列到序列模型中典型的编码器-解码器注意力机制。

**[p065]** · 正文 / body · §3.2.3 Applications of Attention in our Model · p.5

**EN** • The encoder contains self-attention layers. In a self-attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. Each position in the encoder can attend to all positions in the previous layer of the encoder.

**ZH** • 编码器包含自注意力层。在自注意力层中，所有的键、值和查询都来自同一处，在此即编码器中前一层的输出。编码器中的每个位置都能关注编码器前一层的所有位置。

**[p066]** · 正文 / body · §3.2.3 Applications of Attention in our Model · p.5

**EN** • Similarly, self-attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position. We need to prevent leftward information flow in the decoder to preserve the auto-regressive property. We implement this inside of scaled dot-product attention by masking out (setting to −∞) all values in the input of the softmax which correspond to illegal connections. See Figure 2.

**ZH** • 类似地，解码器中的自注意力层允许解码器中的每个位置关注解码器中直至并包括该位置在内的所有位置。我们需要在解码器中阻止向左的信息流动，以保持自回归特性。我们在缩放点积注意力内部实现这一点：将 softmax 输入中对应于非法连接的所有值屏蔽掉（设为 −∞）。见图 2。

## 3.3 逐位置前馈网络

**[p068]** · 正文 / body · §3.3 Position-wise Feed-Forward Networks · p.5

**EN** In addition to attention sub-layers, each of the layers in our encoder and decoder contains a fully connected feed-forward network, which is applied to each position separately and identically. This consists of two linear transformations with a ReLU activation in between.

**ZH** 除了注意力子层之外，我们的编码器和解码器中的每一层都包含一个全连接的前馈网络，它对每个位置分别且以相同方式施加。该网络由两次线性变换组成，二者之间有一个 ReLU 激活。

**[p069]** · 公式，保留原文 / equation, kept verbatim · §3.3 Position-wise Feed-Forward Networks · p.5

**EN** FFN(x) = max(0, xW1 + b1)W2 + b2 (2)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p070]** · 正文 / body · §3.3 Position-wise Feed-Forward Networks · p.5

**EN** While the linear transformations are the same across different positions, they use different parameters from layer to layer. Another way of describing this is as two convolutions with kernel size 1. The dimensionality of input and output is dmodel = 512, and the inner-layer has dimensionality dff = 2048.

**ZH** 虽然这些线性变换在不同位置上是相同的，但它们在层与层之间使用不同的参数。另一种描述方式是把它看作两个卷积核大小为 1 的卷积。输入和输出的维度为 dmodel = 512，内层的维度为 dff = 2048。

## 3.4 嵌入与 Softmax

**[p072]** · 正文 / body · §3.4 Embeddings and Softmax · p.5

**EN** Similarly to other sequence transduction models, we use learned embeddings to convert the input tokens and output tokens to vectors of dimension dmodel. We also use the usual learned linear transformation and softmax function to convert the decoder output to predicted next-token probabilities. In our model, we share the same weight matrix between the two embedding layers and the pre-softmax linear transformation, similar to [30]. In the embedding layers, we multiply those weights by √dmodel.

**ZH** 与其他序列转导模型类似，我们使用学习得到的嵌入将输入词元和输出词元转换为维度为 dmodel 的向量。我们还使用通常的学习得到的线性变换和 softmax 函数，将解码器的输出转换为预测的下一词元概率。在我们的模型中，两个嵌入层与 softmax 之前的线性变换共享同一个权重矩阵，这类似于 [30]。在嵌入层中，我们将这些权重乘以 √dmodel。

**[p073]** · 图表题注 / caption · §3.4 Embeddings and Softmax · p.6

**EN** Table 1: Maximum path lengths, per-layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self-attention.

**ZH** 表 1：不同层类型的最大路径长度、每层复杂度以及最少顺序操作数。n 是序列长度，d 是表示维度，k 是卷积的核大小，r 是受限自注意力中邻域的大小。

**[p074]** · 表格数值，保留原文 / table body, kept verbatim · §3.4 Embeddings and Softmax · p.6

**EN** Layer Type Complexity per Layer Sequential Maximum Path Length Operations Self-Attention O(n2 · d) O(1) O(1) Recurrent O(n · d2) O(n) O(n) Convolutional O(k · n · d2) O(1) O(logk(n)) Self-Attention (restricted) O(r · n · d) O(1) O(n/r)

**ZH** （同上，保留原文 / same as source, kept verbatim）

## 3.5 位置编码

**[p076]** · 正文 / body · §3.5 Positional Encoding · p.6

**EN** Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. To this end, we add "positional encodings" to the input embeddings at the bottoms of the encoder and decoder stacks. The positional encodings have the same dimension dmodel as the embeddings, so that the two can be summed. There are many choices of positional encodings, learned and fixed [9].

**ZH** 由于我们的模型既不包含循环也不包含卷积，为了使模型能够利用序列的顺序，我们必须注入一些关于词元在序列中相对位置或绝对位置的信息。为此，我们在编码器和解码器堆栈底部的输入嵌入中加入“位置编码”。位置编码与嵌入具有相同的维度 dmodel，因此二者可以相加。位置编码有多种选择，既可以是学习得到的，也可以是固定的 [9]。

**[p077]** · 正文 / body · §3.5 Positional Encoding · p.6

**EN** In this work, we use sine and cosine functions of different frequencies:

**ZH** 在本工作中，我们使用不同频率的正弦函数和余弦函数：

**[p078]** · 公式，保留原文 / equation, kept verbatim · §3.5 Positional Encoding · p.6

**EN** PE(pos,2i) = sin(pos/100002i/dmodel)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p079]** · 公式，保留原文 / equation, kept verbatim · §3.5 Positional Encoding · p.6

**EN** PE(pos,2i+1) = cos(pos/100002i/dmodel)

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p080]** · 正文 / body · §3.5 Positional Encoding · p.6

**EN** where pos is the position and i is the dimension. That is, each dimension of the positional encoding corresponds to a sinusoid. The wavelengths form a geometric progression from 2π to 10000 · 2π. We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k, PEpos+k can be represented as a linear function of PEpos.

**ZH** 其中 pos 是位置，i 是维度。也就是说，位置编码的每个维度都对应一条正弦曲线。波长构成从 2π 到 10000 · 2π 的等比数列。我们选择这个函数，是因为我们假设它能让模型容易地学会按相对位置进行关注，因为对于任意固定的偏移量 k，PEpos+k 都可以表示为 PEpos 的线性函数。

**[p081]** · 正文 / body · §3.5 Positional Encoding · p.6

**EN** We also experimented with using learned positional embeddings [9] instead, and found that the two versions produced nearly identical results (see Table 3 row (E)). We chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training.

**ZH** 我们还尝试改用学习得到的位置嵌入 [9]，并发现这两个版本产生的结果几乎完全相同（见表 3 第 (E) 行）。我们选择正弦版本，是因为它可能使模型能够外推到长度超过训练中所遇到序列长度的序列。

# 4 为什么使用自注意力

**[p083]** · 正文 / body · §4 Why Self-Attention · p.6

**EN** In this section we compare various aspects of self-attention layers to the recurrent and convolutional layers commonly used for mapping one variable-length sequence of symbol representations (x1, ..., xn) to another sequence of equal length (z1, ..., zn), with xi, zi ∈Rd, such as a hidden layer in a typical sequence transduction encoder or decoder. Motivating our use of self-attention we consider three desiderata.

**ZH** 在本节中，我们将自注意力层的各个方面与常用于将一个变长符号表示序列 (x1, ..., xn) 映射为另一个等长序列 (z1, ..., zn) 的循环层和卷积层进行比较，其中 xi, zi ∈Rd，例如典型序列转导编码器或解码器中的隐藏层。为说明我们使用自注意力的动机，我们考虑三个期望特性。

**[p084]** · 正文 / body · §4 Why Self-Attention · p.6

**EN** One is the total computational complexity per layer. Another is the amount of computation that can be parallelized, as measured by the minimum number of sequential operations required.

**ZH** 其一是每层的总计算复杂度。其二是可并行化的计算量，以所需的最少顺序操作数来衡量。

**[p085]** · 正文 / body · §4 Why Self-Attention · p.6

**EN** The third is the path length between long-range dependencies in the network. Learning long-range dependencies is a key challenge in many sequence transduction tasks. One key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. The shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long-range dependencies [12]. Hence we also compare the maximum path length between any two input and output positions in networks composed of the different layer types.

**ZH** 其三是网络中长距离依赖之间的路径长度。学习长距离依赖是许多序列转导任务中的关键挑战。影响学习此类依赖能力的一个关键因素是前向信号与后向信号在网络中必须经过的路径长度。输入序列与输出序列中任意位置组合之间的这些路径越短，学习长距离依赖 [12] 就越容易。因此，我们还比较了由不同层类型构成的网络中任意两个输入位置与输出位置之间的最大路径长度。

**[p086]** · 正文 / body · §4 Why Self-Attention · pp.6-7

**EN** As noted in Table 1, a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations. In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d, which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [38] and byte-pair [31] representations. To improve computational performance for tasks involving very long sequences, self-attention could be restricted to considering only a neighborhood of size r in the input sequence centered around the respective output position. This would increase the maximum path length to O(n/r). We plan to investigate this approach further in future work.

**ZH** 如表 1 所示，自注意力层以常数次顺序执行的操作连接所有位置，而循环层需要 O(n) 次顺序操作。就计算复杂度而言，当序列长度 n 小于表示维度 d 时，自注意力层比循环层更快，而机器翻译中最先进模型所使用的句子表示通常正是这种情况，例如 word-piece [38] 和 byte-pair [31] 表示。为提升涉及极长序列的任务的计算性能，可以将自注意力限制为只考虑输入序列中以相应输出位置为中心、大小为 r 的邻域。这将使最大路径长度增加到 O(n/r)。我们计划在未来的工作中进一步研究这一方法。

**[p087]** · 正文 / body · §4 Why Self-Attention · p.7

**EN** A single convolutional layer with kernel width k < n does not connect all pairs of input and output positions. Doing so requires a stack of O(n/k) convolutional layers in the case of contiguous kernels, or O(logk(n)) in the case of dilated convolutions [18], increasing the length of the longest paths between any two positions in the network. Convolutional layers are generally more expensive than recurrent layers, by a factor of k. Separable convolutions [6], however, decrease the complexity considerably, to O(k · n · d + n · d2). Even with k = n, however, the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model.

**ZH** 核宽度为 k < n 的单个卷积层并不能连接输入位置与输出位置的所有配对。要做到这一点，在连续核的情况下需要堆叠 O(n/k) 个卷积层，而在空洞卷积 [18] 的情况下需要 O(logk(n)) 个，这就增加了网络中任意两个位置之间最长路径的长度。卷积层通常比循环层代价更高，高出 k 倍。然而，可分离卷积 [6] 将复杂度显著降低至 O(k · n · d + n · d2)。然而，即使 k = n，可分离卷积的复杂度也等于自注意力层与逐点前馈层的组合，这正是我们模型所采用的方法。

**[p088]** · 正文 / body · §4 Why Self-Attention · p.7

**EN** As side benefit, self-attention could yield more interpretable models. We inspect attention distributions from our models and present and discuss examples in the appendix. Not only do individual attention heads clearly learn to perform different tasks, many appear to exhibit behavior related to the syntactic and semantic structure of the sentences.

**ZH** 作为一个附带的好处，自注意力能够产生更具可解释性的模型。我们检查了模型中的注意力分布，并在附录中给出并讨论了相关示例。各个注意力头不仅清晰地学会了执行不同的任务，许多注意力头还表现出与句子的句法和语义结构相关的行为。

# 5 训练

**[p090]** · 正文 / body · §5 Training · p.7

**EN** This section describes the training regime for our models.

**ZH** 本节描述我们模型的训练方案。

## 5.1 训练数据与分批

**[p092]** · 正文 / body · §5.1 Training Data and Batching · p.7

**EN** We trained on the standard WMT 2014 English-German dataset consisting of about 4.5 million sentence pairs. Sentences were encoded using byte-pair encoding [3], which has a shared sourcetarget vocabulary of about 37000 tokens. For English-French, we used the significantly larger WMT 2014 English-French dataset consisting of 36M sentences and split tokens into a 32000 word-piece vocabulary [38]. Sentence pairs were batched together by approximate sequence length. Each training batch contained a set of sentence pairs containing approximately 25000 source tokens and 25000 target tokens.

**ZH** 我们在标准的 WMT 2014 英语-德语数据集上进行训练，该数据集由约 4.5 百万个句子对组成。句子使用字节对编码 [3] 进行编码，其共享的源-目标词汇表包含约 37000 个 token。对于英语-法语，我们使用了规模显著更大的 WMT 2014 英语-法语数据集，该数据集由 36M 个句子组成，并将 token 切分为包含 32000 个 word-piece 的词汇表 [38]。句子对按近似的序列长度分批在一起。每个训练批包含一组句子对，其中大约有 25000 个源语言 token 和 25000 个目标语言 token。

## 5.2 硬件与训练计划

**[p094]** · 正文 / body · §5.2 Hardware and Schedule · p.7

**EN** We trained our models on one machine with 8 NVIDIA P100 GPUs. For our base models using the hyperparameters described throughout the paper, each training step took about 0.4 seconds. We trained the base models for a total of 100,000 steps or 12 hours. For our big models,(described on the bottom line of table 3), step time was 1.0 seconds. The big models were trained for 300,000 steps (3.5 days).

**ZH** 我们在一台配有 8 块 NVIDIA P100 GPU 的机器上训练我们的模型。对于使用本文通篇所述超参数的基准模型，每个训练步耗时约 0.4 秒。我们总共训练基准模型 100,000 步，即 12 小时。对于我们的 big 模型（描述于表 3 的最后一行），步时间为 1.0 秒。big 模型训练了 300,000 步（3.5 天）。

## 5.3 优化器

**[p096]** · 正文 / body · §5.3 Optimizer · p.7

**EN** We used the Adam optimizer [20] with β1 = 0.9, β2 = 0.98 and ϵ = 10−9. We varied the learning rate over the course of training, according to the formula:

**ZH** 我们使用了 Adam 优化器 [20]，其中 β1 = 0.9、β2 = 0.98、ϵ = 10−9。我们在训练过程中按照以下公式改变学习率：

**[p097]** · 公式，保留原文 / equation, kept verbatim · §5.3 Optimizer · p.7

**EN** lrate = d−0.5

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p098]** · 正文 / body · §5.3 Optimizer · p.7

**EN** model · min(step_num−0.5, step_num · warmup_steps−1.5) (3)

**ZH** model · min(step_num−0.5, step_num · warmup_steps−1.5) (3)

> ⤵ 转下段 / continues in next segment

**[p099]** · 正文 / body · §5.3 Optimizer · p.7

> ⤴ 接上段 / continues from previous segment

**EN** This corresponds to increasing the learning rate linearly for the first warmup_steps training steps, and decreasing it thereafter proportionally to the inverse square root of the step number. We used warmup_steps = 4000.

**ZH** 这对应于在前 warmup_steps 个训练步内线性增大学习率，此后则按步数平方根的倒数成比例地减小学习率。我们使用了 warmup_steps = 4000。

## 5.4 正则化

**[p101]** · 正文 / body · §5.4 Regularization · p.7

**EN** We employ three types of regularization during training:

**ZH** 我们在训练过程中采用了三种类型的正则化：

**[p102]** · 图表题注 / caption · §5.4 Regularization · p.8

**EN** Table 2: The Transformer achieves better BLEU scores than previous state-of-the-art models on the English-to-German and English-to-French newstest2014 tests at a fraction of the training cost.

**ZH** 表 2：在英语到德语和英语到法语的 newstest2014 测试集上，Transformer 以一小部分训练成本取得了比先前最先进模型更好的 BLEU 分数。

**[p103]** · 正文 / body · §5.4 Regularization · p.8

**EN** BLEU Training Cost (FLOPs)

**ZH** BLEU 训练成本 (FLOPs)

> ⤵ 转下段 / continues in next segment

**[p104]** · 正文 / body · §5.4 Regularization · p.8

> ⤴ 接上段 / continues from previous segment

**EN** Model

**ZH** 模型

> ⤵ 转下段 / continues in next segment

**[p105]** · 表格数值，保留原文 / table body, kept verbatim · §5.4 Regularization · p.8

**EN** EN-DE EN-FR EN-DE EN-FR ByteNet [18] 23.75 Deep-Att + PosUnk [39] 39.2 1.0 · 1020

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p106]** · 公式，保留原文 / equation, kept verbatim · §5.4 Regularization · p.8

**EN** GNMT + RL [38] 24.6 39.92 2.3 · 1019 1.4 · 1020

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p107]** · 公式，保留原文 / equation, kept verbatim · §5.4 Regularization · p.8

**EN** ConvS2S [9] 25.16 40.46 9.6 · 1018 1.5 · 1020

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p108]** · 公式，保留原文 / equation, kept verbatim · §5.4 Regularization · p.8

**EN** MoE [32] 26.03 40.56 2.0 · 1019 1.2 · 1020

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p109]** · 表格数值，保留原文 / table body, kept verbatim · §5.4 Regularization · p.8

**EN** Deep-Att + PosUnk Ensemble [39] 40.4 8.0 · 1020

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p110]** · 公式，保留原文 / equation, kept verbatim · §5.4 Regularization · p.8

**EN** GNMT + RL Ensemble [38] 26.30 41.16 1.8 · 1020 1.1 · 1021

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p111]** · 公式，保留原文 / equation, kept verbatim · §5.4 Regularization · p.8

**EN** ConvS2S Ensemble [9] 26.36 41.29 7.7 · 1019 1.2 · 1021

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p112]** · 表格数值，保留原文 / table body, kept verbatim · §5.4 Regularization · p.8

**EN** Transformer (base model) 27.3 38.1 3.3 · 1018

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p113]** · 表格数值，保留原文 / table body, kept verbatim · §5.4 Regularization · p.8

**EN** Transformer (big) 28.4 41.8 2.3 · 1019

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p114]** · 正文 / body · §5.4 Regularization · p.8

**EN** Residual Dropout We apply dropout [33] to the output of each sub-layer, before it is added to the sub-layer input and normalized. In addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. For the base model, we use a rate of Pdrop = 0.1.

**ZH** 残差 Dropout 我们将 dropout [33] 应用于每个子层的输出，在其被加到子层输入并归一化之前。此外，我们还将 dropout 应用于编码器和解码器堆栈中嵌入与位置编码的和。对于基准模型，我们使用的比率为 Pdrop = 0.1。

**[p115]** · 正文 / body · §5.4 Regularization · p.8

**EN** Label Smoothing During training, we employed label smoothing of value ϵls = 0.1 [36]. This hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score.

**ZH** 标签平滑 在训练过程中，我们采用了值为 ϵls = 0.1 的标签平滑 [36]。这会损害困惑度，因为模型学会了更加不确定，但提高了准确率和 BLEU 分数。

# 6 结果

## 6.1 机器翻译

**[p118]** · 正文 / body · §6.1 Machine Translation · p.8

**EN** On the WMT 2014 English-to-German translation task, the big transformer model (Transformer (big) in Table 2) outperforms the best previously reported models (including ensembles) by more than 2.0 BLEU, establishing a new state-of-the-art BLEU score of 28.4. The configuration of this model is listed in the bottom line of Table 3. Training took 3.5 days on 8 P100 GPUs. Even our base model surpasses all previously published models and ensembles, at a fraction of the training cost of any of the competitive models.

**ZH** 在 WMT 2014 英语到德语翻译任务上，big transformer 模型（表 2 中的 Transformer (big)）比先前报告的最佳模型（包括集成模型）高出 2.0 BLEU 以上，确立了 28.4 的新的最先进 BLEU 分数。该模型的配置列于表 3 的最后一行。训练在 8 块 P100 GPU 上耗时 3.5 天。即使我们的基准模型也以任何竞争模型训练成本的一小部分超越了所有先前发表的模型和集成模型。

**[p119]** · 正文 / body · §6.1 Machine Translation · p.8

**EN** On the WMT 2014 English-to-French translation task, our big model achieves a BLEU score of 41.0, outperforming all of the previously published single models, at less than 1/4 the training cost of the previous state-of-the-art model. The Transformer (big) model trained for English-to-French used dropout rate Pdrop = 0.1, instead of 0.3.

**ZH** 在 WMT 2014 英法翻译任务上，我们的 big 模型取得了 41.0 的 BLEU，超越了此前发表的所有单模型，而训练成本不到先前最优模型的 1/4。用于英法翻译的 Transformer (big) 模型训练时使用的 dropout 率为 Pdrop = 0.1，而非 0.3。

**[p120]** · 正文 / body · §6.1 Machine Translation · p.8

**EN** For the base models, we used a single model obtained by averaging the last 5 checkpoints, which were written at 10-minute intervals. For the big models, we averaged the last 20 checkpoints. We used beam search with a beam size of 4 and length penalty α = 0.6 [38]. These hyperparameters were chosen after experimentation on the development set. We set the maximum output length during inference to input length + 50, but terminate early when possible [38].

**ZH** 对于 base 模型，我们使用对最后 5 个检查点取平均所得到的单个模型，这些检查点每隔 10 分钟写入一次。对于 big 模型，我们对最后 20 个检查点取平均。我们使用束搜索，束大小为 4，长度惩罚 α = 0.6 [38]。这些超参数是在开发集上实验之后选定的。我们将推理期间的最大输出长度设为输入长度 + 50，但在可能时提前终止 [38]。

**[p121]** · 正文 / body · §6.1 Machine Translation · p.8

**EN** Table 2 summarizes our results and compares our translation quality and training costs to other model architectures from the literature. We estimate the number of floating point operations used to train a model by multiplying the training time, the number of GPUs used, and an estimate of the sustained single-precision floating-point capacity of each GPU 5.

**ZH** 表 2 总结了我们的结果，并将我们的翻译质量与训练成本同文献中的其他模型架构进行了比较。我们通过将训练时间、所用 GPU 数量以及每个 GPU 持续单精度浮点运算能力的估计值相乘，来估算训练一个模型所用的浮点运算次数 5。

## 6.2 模型变体

**[p123]** · 正文 / body · §6.2 Model Variations · p.8

**EN** To evaluate the importance of different components of the Transformer, we varied our base model in different ways, measuring the change in performance on English-to-German translation on the 5We used values of 2.8, 3.7, 6.0 and 9.5 TFLOPS for K80, K40, M40 and P100, respectively.

**ZH** 为了评估 Transformer 各组成部分的重要性，我们以不同方式改变 base 模型，测量英德翻译性能的变化，5我们对 K80、K40、M40 和 P100 分别使用了 2.8、3.7、6.0 和 9.5 TFLOPS 的数值。

**[p124]** · 图表题注 / caption · §6.2 Model Variations · p.9

**EN** Table 3: Variations on the Transformer architecture. Unlisted values are identical to those of the base model. All metrics are on the English-to-German translation development set, newstest2013. Listed perplexities are per-wordpiece, according to our byte-pair encoding, and should not be compared to per-word perplexities.

**ZH** 表 3：Transformer 架构的变体。未列出的数值与 base 模型的数值相同。所有指标均在英德翻译开发集 newstest2013 上计算。所列困惑度为按 wordpiece 计算的困惑度，依据我们的字节对编码，不应与按词计算的困惑度相比较。

**[p125]** · 表格数值，保留原文 / table body, kept verbatim · §6.2 Model Variations · p.9

**EN** N dmodel dff h dk dv Pdrop ϵls train PPL BLEU params steps (dev) (dev) ×106

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p126]** · 表格数值，保留原文 / table body, kept verbatim · §6.2 Model Variations · p.9

**EN** base 6 512 2048 8 64 64 0.1 0.1 100K 4.92 25.8 65

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p127]** · 表格数值，保留原文 / table body, kept verbatim · §6.2 Model Variations · p.9

**EN** 1 512 512 5.29 24.9 4 128 128 5.00 25.5 16 32 32 4.91 25.8 32 16 16 5.01 25.4

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p128]** · 正文 / body · §6.2 Model Variations · p.9

**EN** (A)

**ZH** (A)

> ⤵ 转下段 / continues in next segment

**[p129]** · 表格数值，保留原文 / table body, kept verbatim · §6.2 Model Variations · p.9

**EN** (B) 16 5.16 25.1 58 32 5.01 25.4 60

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p130]** · 表格数值，保留原文 / table body, kept verbatim · §6.2 Model Variations · p.9

**EN** 2 6.11 23.7 36 4 5.19 25.3 50 8 4.88 25.5 80 256 32 32 5.75 24.5 28 1024 128 128 4.66 26.0 168 1024 5.12 25.4 53 4096 4.75 26.2 90 (C) 0.0 5.77 24.6 0.2 4.95 25.5 0.0 4.67 25.3 0.2 5.47 25.7 (E) positional embedding instead of sinusoids 4.92 25.7 big 6 1024 4096 16 0.3 300K 4.33 26.4 213 (D) development set, newstest2013. We used beam search as described in the previous section, but no checkpoint averaging. We present these results in Table 3.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p131]** · 正文 / body · §6.2 Model Variations · p.9

**EN** In Table 3 rows (A), we vary the number of attention heads and the attention key and value dimensions, keeping the amount of computation constant, as described in Section 3.2.2. While single-head attention is 0.9 BLEU worse than the best setting, quality also drops off with too many heads.

**ZH** 在表 3 的 (A) 行中，我们改变注意力头的数量以及注意力的键维度和值维度，同时按照第 3.2.2 节所述保持计算量不变。单头注意力比最佳设置差 0.9 BLEU，但头数过多时质量也会下降。

**[p132]** · 正文 / body · §6.2 Model Variations · p.9

**EN** In Table 3 rows (B), we observe that reducing the attention key size dk hurts model quality. This suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial. We further observe in rows (C) and (D) that, as expected, bigger models are better, and dropout is very helpful in avoiding over-fitting. In row (E) we replace our sinusoidal positional encoding with learned positional embeddings [9], and observe nearly identical results to the base model.

**ZH** 在表 3 的 (B) 行中，我们观察到减小注意力键的大小 dk 会损害模型质量。这表明确定兼容性并非易事，并且比点积更复杂的兼容性函数可能是有益的。我们进一步在 (C) 和 (D) 行中观察到，正如预期，更大的模型更好，而 dropout 在避免过拟合方面非常有帮助。在 (E) 行中，我们用学习得到的位置嵌入 [9] 替换了我们的正弦位置编码，并观察到与 base 模型几乎相同的结果。

## 6.3 英语成分句法分析

**[p134]** · 正文 / body · §6.3 English Constituency Parsing · p.9

**EN** To evaluate if the Transformer can generalize to other tasks we performed experiments on English constituency parsing. This task presents specific challenges: the output is subject to strong structural constraints and is significantly longer than the input. Furthermore, RNN sequence-to-sequence models have not been able to attain state-of-the-art results in small-data regimes [37].

**ZH** 为了评估 Transformer 能否泛化到其他任务，我们在英语成分句法分析上进行了实验。该任务提出了特定的挑战：输出受到强结构约束，并且显著长于输入。此外，RNN 序列到序列模型在小数据情形下未能取得最优结果 [37]。

**[p135]** · 正文 / body · §6.3 English Constituency Parsing · p.9

**EN** We trained a 4-layer transformer with dmodel = 1024 on the Wall Street Journal (WSJ) portion of the Penn Treebank [25], about 40K training sentences. We also trained it in a semi-supervised setting, using the larger high-confidence and BerkleyParser corpora from with approximately 17M sentences [37]. We used a vocabulary of 16K tokens for the WSJ only setting and a vocabulary of 32K tokens for the semi-supervised setting.

**ZH** 我们在 Penn Treebank [25] 的 Wall Street Journal (WSJ) 部分上训练了一个 4 层 transformer，其中 dmodel = 1024，训练语句约 40K 条。我们还以半监督设置对其进行了训练，使用了规模更大的 high-confidence 和 BerkleyParser 语料库，约 17M 句 [37]。在仅使用 WSJ 的设置中我们使用 16K 个 token 的词表，在半监督设置中使用 32K 个 token 的词表。

**[p136]** · 表格数值，保留原文 / table body, kept verbatim · §6.3 English Constituency Parsing · p.9

**EN** We performed only a small number of experiments to select the dropout, both attention and residual (section 5.4), learning rates and beam size on the Section 22 development set, all other parameters remained unchanged from the English-to-German base translation model. During inference, we

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p137]** · 图表题注 / caption · §6.3 English Constituency Parsing · p.10

**EN** Table 4: The Transformer generalizes well to English constituency parsing (Results are on Section 23 of WSJ)

**ZH** 表 4：Transformer 能很好地泛化到英语成分句法分析（结果基于 WSJ 的第 23 节）

**[p138]** · 表格数值，保留原文 / table body, kept verbatim · §6.3 English Constituency Parsing · p.10

**EN** Parser Training WSJ 23 F1 Vinyals & Kaiser el al. (2014) [37] WSJ only, discriminative 88.3 Petrov et al. (2006) [29] WSJ only, discriminative 90.4 Zhu et al. (2013) [40] WSJ only, discriminative 90.4 Dyer et al. (2016) [8] WSJ only, discriminative 91.7 Transformer (4 layers) WSJ only, discriminative 91.3 Zhu et al. (2013) [40] semi-supervised 91.3 Huang & Harper (2009) [14] semi-supervised 91.3 McClosky et al. (2006) [26] semi-supervised 92.1 Vinyals & Kaiser el al. (2014) [37] semi-supervised 92.1 Transformer (4 layers) semi-supervised 92.7 Luong et al. (2015) [23] multi-task 93.0 Dyer et al. (2016) [8] generative 93.3 increased the maximum output length to input length + 300. We used a beam size of 21 and α = 0.3 for both WSJ only and the semi-supervised setting.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p139]** · 正文 / body · §6.3 English Constituency Parsing · p.10

**EN** Our results in Table 4 show that despite the lack of task-specific tuning our model performs surprisingly well, yielding better results than all previously reported models with the exception of the Recurrent Neural Network Grammar [8].

**ZH** 我们在表 4 中的结果表明，尽管缺乏针对具体任务的调优，我们的模型表现却出奇地好，除循环神经网络语法 [8] 之外，其结果优于所有此前报告的模型。

**[p140]** · 正文 / body · §6.3 English Constituency Parsing · p.10

**EN** In contrast to RNN sequence-to-sequence models [37], the Transformer outperforms the Berkeley- Parser [29] even when training only on the WSJ training set of 40K sentences.

**ZH** 与 RNN 序列到序列模型 [37] 相比，即使仅在 40K 句的 WSJ 训练集上训练，Transformer 也优于 Berkeley-Parser [29]。

# 7 结论

**[p142]** · 正文 / body · §7 Conclusion · p.10

**EN** In this work, we presented the Transformer, the first sequence transduction model based entirely on attention, replacing the recurrent layers most commonly used in encoder-decoder architectures with multi-headed self-attention.

**ZH** 在本工作中，我们提出了 Transformer，这是第一个完全基于注意力的序列转导模型，它用多头自注意力取代了编码器-解码器架构中最常用的循环层。

**[p143]** · 正文 / body · §7 Conclusion · p.10

**EN** For translation tasks, the Transformer can be trained significantly faster than architectures based on recurrent or convolutional layers. On both WMT 2014 English-to-German and WMT 2014 English-to-French translation tasks, we achieve a new state of the art. In the former task our best model outperforms even all previously reported ensembles.

**ZH** 对于翻译任务，Transformer 的训练速度可以显著快于基于循环层或卷积层的架构。在 WMT 2014 英德和 WMT 2014 英法翻译任务上，我们都取得了新的最优结果。在前一个任务上，我们最好的模型甚至优于此前报告的所有集成模型。

**[p144]** · 正文 / body · §7 Conclusion · p.10

**EN** We are excited about the future of attention-based models and plan to apply them to other tasks. We plan to extend the Transformer to problems involving input and output modalities other than text and to investigate local, restricted attention mechanisms to efficiently handle large inputs and outputs such as images, audio and video. Making generation less sequential is another research goals of ours.

**ZH** 我们对基于注意力的模型的未来感到兴奋，并计划将其应用于其他任务。我们计划将 Transformer 扩展到涉及文本之外的输入和输出模态的问题，并研究局部、受限的注意力机制，以高效处理图像、音频和视频等大规模输入和输出。让生成过程不那么序列化是我们的另一个研究目标。

**[p145]** · 正文 / body · §7 Conclusion · p.10

**EN** Acknowledgements We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration.

**ZH** 致谢 我们感谢 Nal Kalchbrenner 和 Stephan Gouws 富有成果的评论、指正和启发。

# References

**[p147]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.10

**EN** [2] Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural machine translation by jointly learning to align and translate. CoRR, abs/1409.0473, 2014.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p148]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.10

**EN** [3] Denny Britz, Anna Goldie, Minh-Thang Luong, and Quoc V. Le. Massive exploration of neural machine translation architectures. CoRR, abs/1703.03906, 2017.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p149]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.10

**EN** [4] Jianpeng Cheng, Li Dong, and Mirella Lapata. Long short-term memory-networks for machine

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p150]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [5] Kyunghyun Cho, Bart van Merrienboer, Caglar Gulcehre, Fethi Bougares, Holger Schwenk, and Yoshua Bengio. Learning phrase representations using rnn encoder-decoder for statistical machine translation. CoRR, abs/1406.1078, 2014.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p151]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [7] Junyoung Chung, Çaglar Gülçehre, Kyunghyun Cho, and Yoshua Bengio. Empirical evaluation of gated recurrent neural networks on sequence modeling. CoRR, abs/1412.3555, 2014.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p152]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [8] Chris Dyer, Adhiguna Kuncoro, Miguel Ballesteros, and Noah A. Smith. Recurrent neural network grammars. In Proc. of NAACL, 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p153]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [9] Jonas Gehring, Michael Auli, David Grangier, Denis Yarats, and Yann N. Dauphin. Convolu-

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p154]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [11] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, pages 770–778, 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p155]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [12] Sepp Hochreiter, Yoshua Bengio, Paolo Frasconi, and Jürgen Schmidhuber. Gradient flow in recurrent nets: the difficulty of learning long-term dependencies, 2001.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p156]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [13] Sepp Hochreiter and Jürgen Schmidhuber. Long short-term memory. Neural computation, 9(8):1735–1780, 1997.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p157]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [14] Zhongqiang Huang and Mary Harper. Self-training PCFG grammars with latent annotations across languages. In Proceedings of the 2009 Conference on Empirical Methods in Natural Language Processing, pages 832–841. ACL, August 2009.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p158]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [15] Rafal Jozefowicz, Oriol Vinyals, Mike Schuster, Noam Shazeer, and Yonghui Wu. Exploring

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p159]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [16] Łukasz Kaiser and Samy Bengio. Can active memory replace attention? In Advances in Neural Information Processing Systems, (NIPS), 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p160]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [17] Łukasz Kaiser and Ilya Sutskever. Neural GPUs learn algorithms. In International Conference on Learning Representations (ICLR), 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p161]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [18] Nal Kalchbrenner, Lasse Espeholt, Karen Simonyan, Aaron van den Oord, Alex Graves, and Ko-

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p162]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [19] Yoon Kim, Carl Denton, Luong Hoang, and Alexander M. Rush. Structured attention networks.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p163]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** In International Conference on Learning Representations, 2017.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p164]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [20] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In ICLR, 2015.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p165]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [22] Zhouhan Lin, Minwei Feng, Cicero Nogueira dos Santos, Mo Yu, Bing Xiang, Bowen

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p166]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [23] Minh-Thang Luong, Quoc V. Le, Ilya Sutskever, Oriol Vinyals, and Lukasz Kaiser. Multi-task

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p167]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.11

**EN** [24] Minh-Thang Luong, Hieu Pham, and Christopher D Manning. Effective approaches to attention-

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p168]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [25] Mitchell P Marcus, Mary Ann Marcinkiewicz, and Beatrice Santorini. Building a large annotated corpus of english: The penn treebank. Computational linguistics, 19(2):313–330, 1993.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p169]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [26] David McClosky, Eugene Charniak, and Mark Johnson. Effective self-training for parsing. In Proceedings of the Human Language Technology Conference of the NAACL, Main Conference, pages 152–159. ACL, June 2006.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p170]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [27] Ankur Parikh, Oscar Täckström, Dipanjan Das, and Jakob Uszkoreit. A decomposable attention model. In Empirical Methods in Natural Language Processing, 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p171]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [28] Romain Paulus, Caiming Xiong, and Richard Socher. A deep reinforced model for abstractive

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p172]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [29] Slav Petrov, Leon Barrett, Romain Thibaux, and Dan Klein. Learning accurate, compact, and interpretable tree annotation. In Proceedings of the 21st International Conference on Computational Linguistics and 44th Annual Meeting of the ACL, pages 433–440. ACL, July 2006.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p173]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [31] Rico Sennrich, Barry Haddow, and Alexandra Birch. Neural machine translation of rare words

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p174]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [32] Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton,

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p175]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [33] Nitish Srivastava, Geoffrey E Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan Salakhutdinov. Dropout: a simple way to prevent neural networks from overfitting. Journal of Machine Learning Research, 15(1):1929–1958, 2014.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p176]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [34] Sainbayar Sukhbaatar, Arthur Szlam, Jason Weston, and Rob Fergus. End-to-end memory networks. In C. Cortes, N. D. Lawrence, D. D. Lee, M. Sugiyama, and R. Garnett, editors, Advances in Neural Information Processing Systems 28, pages 2440–2448. Curran Associates, Inc., 2015.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p177]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [35] Ilya Sutskever, Oriol Vinyals, and Quoc VV Le. Sequence to sequence learning with neural networks. In Advances in Neural Information Processing Systems, pages 3104–3112, 2014.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p178]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [36] Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe, Jonathon Shlens, and Zbigniew Wojna.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p179]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** Rethinking the inception architecture for computer vision. CoRR, abs/1512.00567, 2015.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p180]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [37] Vinyals & Kaiser, Koo, Petrov, Sutskever, and Hinton. Grammar as a foreign language. In Advances in Neural Information Processing Systems, 2015.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p181]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [38] Yonghui Wu, Mike Schuster, Zhifeng Chen, Quoc V Le, Mohammad Norouzi, Wolfgang Macherey, Maxim Krikun, Yuan Cao, Qin Gao, Klaus Macherey, et al. Google's neural machine translation system: Bridging the gap between human and machine translation. arXiv preprint arXiv:1609.08144, 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p182]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [39] Jie Zhou, Ying Cao, Xuguang Wang, Peng Li, and Wei Xu. Deep recurrent models with fast-forward connections for neural machine translation. CoRR, abs/1606.04199, 2016.

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p183]** · 参考文献，保留原文 / reference, kept verbatim · §References · p.12

**EN** [40] Muhua Zhu, Yue Zhang, Wenliang Chen, Min Zhang, and Jingbo Zhu. Fast and accurate shift-reduce constituent parsing. In Proceedings of the 51st Annual Meeting of the ACL (Volume 1: Long Papers), pages 434–443. ACL, August 2013.

**ZH** （同上，保留原文 / same as source, kept verbatim）

# 注意力可视化

**[p185]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** governments

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p186]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** registration

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p187]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** American

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p188]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** process

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p189]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** majority

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p190]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** passed

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p191]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** making

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p192]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** difficult

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p193]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** voting

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p194]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** since

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p195]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** more

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p196]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** have

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p197]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** spirit

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p198]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** laws

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p199]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** new

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p200]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** that

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p201]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** or

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p202]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** of

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p203]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** a

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p204]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** It

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p205]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** It

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p206]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** that

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p207]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** of

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p208]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** or

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p209]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** a

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p210]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** difficult

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p211]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** more

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p212]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** spirit

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p213]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** process

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p214]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** since

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p215]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** laws

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p216]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** new

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p217]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** voting

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p218]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** have

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p219]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** American

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p220]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** majority

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p221]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** passed

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p222]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** making

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p223]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** registration

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p224]** · 图内文字，保留原文 / figure label, kept verbatim · §Attention Visualizations · p.13

**EN** governments

**ZH** （同上，保留原文 / same as source, kept verbatim）

**[p225]** · 图表题注 / caption · §Attention Visualizations · p.13

**EN** Figure 3: An example of the attention mechanism following long-distance dependencies in the encoder self-attention in layer 5 of 6. Many of the attention heads attend to a distant dependency of the verb 'making', completing the phrase 'making...more difficult'. Attentions here shown only for the word 'making'. Different colors represent different heads. Best viewed in color.

**ZH** 图 3：注意力机制在编码器自注意力中跟踪长距离依赖的一个示例，该自注意力位于 6 层中的第 5 层。许多注意力头都关注动词 'making' 的一个远距离依赖，从而补全短语 'making...more difficult'。此处仅展示单词 'making' 的注意力。不同颜色代表不同的头。最好以彩色方式查看。

**[p226]** · 图表题注 / caption · §Attention Visualizations · p.14

**EN** Figure 4: Two attention heads, also in layer 5 of 6, apparently involved in anaphora resolution. Top: Full attentions for head 5. Bottom: Isolated attentions from just the word 'its' for attention heads 5 and 6. Note that the attentions are very sharp for this word.

**ZH** 图 4：两个注意力头，同样位于 6 层中的第 5 层，显然参与了指代消解。上：头 5 的完整注意力。下：仅由单词 'its' 引起的、注意力头 5 和 6 的孤立注意力。注意，对该单词而言这些注意力非常集中。

**[p227]** · 图表题注 / caption · §Attention Visualizations · p.15

**EN** Figure 5: Many of the attention heads exhibit behaviour that seems related to the structure of the sentence. We give two such examples above, from two different heads from the encoder self-attention at layer 5 of 6. The heads clearly learned to perform different tasks.

**ZH** 图 5：许多注意力头表现出似乎与句子结构有关的行为。上面我们给出了两个这样的示例，分别来自 6 层中的第 5 层编码器自注意力的两个不同头。这些头显然学会了执行不同的任务。

---

## 术语表 / Terminology

| English | 中文 | 原文变体 | 禁止译法 | 首现 |
|---|---|---|---|---|
| attention | 注意力 | — | 关注度 | p000 |
| self-attention | 自注意力 | self attention | 自关注 | p014 |
| attention mechanism | 注意力机制 | — | — | p013 |
| multi-head | 多头 | multi-headed, multi-heads, multi head | 多头部 | p040 |
| scaled dot-product attention | 缩放点积注意力 | scaled dot product attention | — | p041 |
| dot-product attention | 点积注意力 | — | — | p042 |
| intra-attention | 内部注意力 | — | — | p046 |
| attention head | 注意力头 | attention heads | — | p043 |
| encoder | 编码器 | encoders | — | p016 |
| decoder | 解码器 | decoders | — | p016 |
| encoder-decoder | 编码器-解码器 | — | — | p018 |
| sub-layer | 子层 | sub-layers, sublayer, sublayers | 子图层 | p032 |
| layer normalization | 层归一化 | layer normalisation | — | p032 |
| normalization | 归一化 | — | 正态化 | p038 |
| positional encoding | 位置编码 | positional encodings, position encoding | — | p038 |
| position-wise feed-forward network | 逐位置前馈网络 | position-wise feed-forward networks | — | p035 |
| feed-forward network | 前馈网络 | feed-forward networks, feed forward network | — | p035 |
| feed-forward | 前馈 | — | — | p035 |
| residual connection | 残差连接 | residual connections | — | p032 |
| embedding | 嵌入 | embeddings | — | p037 |
| sequence | 序列 | sequences | — | p013 |
| sequence-to-sequence | 序列到序列 | — | — | p020 |
| transduction | 转导 | — | — | p013 |
| recurrence | 循环 | — | — | p018 |
| convolution | 卷积 | convolutions | — | p019 |
| representation | 表示 | representations | 表征 | p014 |
| auto-regressive | 自回归 | autoregressive | — | p020 |
| long-range dependencies | 长距离依赖 | long-range dependency | — | p046 |
| single-precision | 单精度 | — | — | p058 |
| over-fitting | 过拟合 | overfitting | — | p088 |
| label smoothing | 标签平滑 | — | — | p090 |
| beam search | 束搜索 | — | — | p100 |
| warmup | 预热 | warm-up | — | p076 |
| learning rate | 学习率 | — | — | p076 |
| batch | 批 | batches | — | p058 |
| batch size | 批量大小 | — | — | p065 |
| checkpoint | 检查点 | checkpoints | — | p100 |
| parallelization | 并行化 | parallelisation | — | p064 |
| complexity | 复杂度 | — | — | p046 |
| dimension | 维度 | dimensions, dimensionality | — | p032 |
| inference | 推理 | — | — | p100 |
| generalization | 泛化 | generalisation, generalize | — | p046 |
| BLEU | BLEU | — | BLEU值 | p013 |
| WMT | WMT | — | — | p013 |
| GPU | GPU | GPUs | — | p013 |
| RNN | RNN | RNNs | — | p014 |
| WSJ | WSJ | — | — | p135 |
| ConvS2S | ConvS2S | — | — | p118 |
| ByteNet | ByteNet | — | — | p118 |
| FLOPs | FLOPs | — | — | p062 |
