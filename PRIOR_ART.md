# 文献核对与结果边界

核对日期为 2026-12-29。对应[证明稿](README.md)。本记录说明公开检索覆盖到的工作，不能据此认定优先权或排除未索引、未公开及使用其他表述的先例。

## 核查的问题

1. 是否已有定理说明，在同邻域扩展下，达到秩宽门数下界的性质保持不变？
2. 完全二分图的门数、稳定子生成权重、一般酉线路深度下界及同时取等条件，哪些已经明确给出？
3. 是否已有相同或更一般的结论，涵盖一侧各束等大、另一侧各束可不同的偶环，同时给出稳定子生成权重 $2M+1$ 及在 $M=2^t$ 时同一条线路达到 $N$ 门和 $t+2$ 层？

## 最接近的公开结果

| 工作及定位 | 已有结果 | 与证明稿的关系 |
|---|---|---|
| [Shettell & Markham, Graph States as a Resource for Quantum Metrology, 2020，式 (13) 及成束环示例](https://arxiv.org/pdf/1908.05047#page=3) | 同邻域顶点束与成束环图态，分析量子 Fisher 信息 | 图族及构造已有定义。未在该文找到本文的联合最优性公式。 |
| [Kumabe, Mori & Yoshimura, Complexity of graph-state preparation by Clifford circuits，定义 1、定理 7 及环图讨论](https://arxiv.org/pdf/2402.05874#page=4) | 连通图门数下界 $N+\operatorname{rw}(G)-2$，长度至少 5 的普通环精确门数及秩宽 | 门数证明的基础。该文[定义 24](https://arxiv.org/pdf/2402.05874#page=9)已含邻域翻转。 |
| [Doherty 等, Fast stabilizer state preparation via AI-optimized graph decimation，式 (7)](https://arxiv.org/pdf/2603.17743#page=3) | CX 对目标顶点邻域的边翻转作用 | 新顶点初始化为孤立的正叠加态即可单门复制。该操作是已知恒等式的特例。 |
| [Davies & Jena, Preparing graph states forbidding a vertex-minor，定理 1.3、1.4](https://arxiv.org/pdf/2504.00291#page=3) | 以秩宽和孪宽控制 cz-distance 的一般上界 | 须区分其距离模型与任意交错 Clifford 线路的门数模型。 |
| [Van den Nest 等, Graph states as ground states of many-body spin-1/2 Hamiltonians，定义 2、定理 3](https://arxiv.org/pdf/quant-ph/0612186#page=4) | 定义 $\eta$，联系唯一基态所需的最小相互作用阶数 | 参数及其物理意义均有先例。 |
| [Yu & Wei, Learning marginals suffices!，引理 5.2](https://arxiv.org/pdf/2303.08938#page=18) 和[定理 6.2、GHZ 例子](https://arxiv.org/pdf/2303.08938#page=22) | 通过局域母哈密顿量和约化密度矩阵约束制备深度，给出 GHZ 的倍增构造 | 光锥下界与倍增机制均有先例。星图是完全二分图的已知特殊情形。 |
| [Joo & Feder, Edge local complementation for logical cluster states，式 (35) 后](https://arxiv.org/pdf/1105.3921#page=12) | 用 9 个 CZ 和局部操作制备 $K_{5,5}$ | 完全二分图的低门数构造早有实例。 |
| [Tzitrin, Local equivalence of complete bipartite and repeater graph states，图 4](https://arxiv.org/pdf/1805.05968#page=4) | 完全二分图与双星图之间的局部 Clifford 等价 | 为完全二分图的门数上界提供已有构造。 |
| [Connolly 等, Efficient Preparation of Graph States using the Quotient-Augmented Strong Split Tree，§3.2、表 2](https://arxiv.org/pdf/2603.23892#page=9) | 完全二分图 LC 轨道内的最少边数 $m+n-1$ 及最小最大度 $\max(m,n)$ | 固定代表图的逐边 CZ 调度与交错 Clifford 线路的优化空间不同。该文另讨论辅助比特融合。 |

## 对三项主张的判断

- **定理一**是由已知下界、诱导子图单调性与单门扩展直接推出的保持性质。建议用作推论或证明工具。
- **定理二**的门数和星图特例已有先例。已核对的文献中未见把任意 $m,n\ge2$ 的 $\eta$ 公式、两侧并行调度和二的幂条件下的同时取等写成同一结果。将其视为已知方法的图族特化。
- **定理三**是重点待核查的结果。在所查公开文献中未找到相同条件、相同优化模型下的完整联合最优性结论，也未发现直接覆盖该结论的更一般精确定理。具体需要比较的是环上奇偶映射给出的生成权重下界、非均匀束大小以及同一条线路同时取等。单独的成束环结构、CX 操作、秩宽下界和光锥论证均不主张首创。

## 检索入口与可复核范围

使用公开网页检索、arXiv 文献全文检索及论文之间的参考文献线索，核对上述原文。代表性检索组合如下。

- “bundled cyclic graph states” / “blow-up cycle” / “false twins” 与 “graph-state preparation”, “Clifford”, “CZ-complexity”, “rank-width”。
- “complete bipartite graph states” / “biclique” / “binary star” / “repetition encoded cluster states” 与 “CNOT”, “minimum depth”, “logarithmic depth”。
- “minimum stabilizer generator weight” / “irreducible correlations” / “local Hamiltonian” / “uniquely determined by marginals” 与 “graph state”, “circuit depth lower bound”。
- 中文检索覆盖成束环图、同邻域顶点、完全二分图态、秩宽及量子线路制备深度。

## 小规模复核

以 Python 3.11.9 运行 [verify.py](verify.py)。二的幂面板含 52 个有序参数实例，逐一检查最终图、层内冲突、构造费用以及完整稳定子群的生成权重。非单位稳定子累计枚举 1,067,784 个。未对同构图去重。

| 基础图 | 实例数 | 参数范围 |
|---|---:|---|
| 单边 | 15 | 较大一侧大小为 1、2、4、8，另一侧遍历不超过该值的正整数 |
| 六环 | 13 | $M$ 取 1、2、4，各 $a_i$ 从 1 到 $M$，总计至多 16 个顶点 |
| 八环 | 17 | 同上 |
| 十环 | 7 | 同上 |

额外检查 $K_{3,2}$ 和 $C_6[3,1,3,2,3,1]$，仅报告深度区间。这些有限检查无法取代一般性证明，也不构成未见先例的证据。
