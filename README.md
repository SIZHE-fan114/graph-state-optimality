# 成束偶环图态的门数与深度联合最优性

**研究草稿 · 2026-12-29**　本文给出可复核的数学推导。已有定理、通用构造与本文所作的图族特化分别列在[文献核对记录](PRIOR_ART.md)中。尚未确定学术优先权。

设长度至少为 6 的偶环中，一侧每个顶点都扩展为 $M=2^t$ 个同邻域顶点，另一侧各束大小独立取 $1$ 到 $M$。若总计 $N$ 个顶点，则一条线路可以同时做到

$$
\boxed{N_2^{\mathrm{Cl}}=N,\qquad D_2^{\min}=t+2.}
$$

第一个最小值在 Clifford 线路中取得，第二个最小值对一般双比特酉线路也成立。证明的关键是任意完整稳定子生成集都要出现一个权重至少为 $2M+1$ 的元素。下文先证明所需工具，再给出三个结果。

## 1. 模型与记号

设 $G=(V,E)$ 为无向简单图，$N=|V|$，定义

$$
|G\rangle=\prod_{\{u,v\}\in E}CZ_{uv}|+\rangle^{\otimes N}
=2^{-N/2}\sum_{x\in\{0,1\}^N}(-1)^{q_G(x)}|x\rangle,\qquad
q_G(x)=\sum_{\{u,v\}\in E} x_u x_v \pmod 2.
$$

从 $|0\rangle^{\otimes N}$ 出发，全连接，无辅助比特、测量或反馈。要求精确制备，允许整体相位。单比特门不计费，同层双比特门不能共享比特。

- $N_2^{\mathrm{Cl}}(G)$ 在只用单、双比特 Clifford 门的线路中最小化双比特门数，每个双比特门计一次。
- $D_2^{\min}(G)$ 在允许任意单、双比特酉门的线路中最小化双比特门层数。两项最优值是否由同一条线路实现，需要另行证明。

对 $h$ 个顶点的图 $H$，用非空独立集 $V_i$ 替换顶点 $i$，每条原边替换为两束间的完全二分连接，无其他边。记所得图为 $H[a_1,\ldots,a_h]$，其中 $a_i=|V_i|$，$N=\sum_i a_i$。该构造沿用 [Shettell 与 Markham 的 bundled graph states](https://arxiv.org/pdf/1908.05047#page=2)。

## 2. 预备引理

### 引理 A　单门复制与并行调度

把目标寄存器中尚未使用的顶点 $u$ 初始化为 $|+\rangle$。若要让它与已有顶点 $v$ 具有相同开邻域且两者不相邻，只需执行 $CX_{u\to v}$。控制端是新顶点。此操作是[邻域翻转恒等式，式 (7)](https://arxiv.org/pdf/2603.17743#page=3)的特例。

**证明。** CNOT 是自身的逆。计算基展开中，这相当于将相位多项式里的 $x_v$ 替换为 $x_v\oplus x_u$，因而仅增加

$$
x_u\sum_{w\in N_G(v)}x_w\pmod2.
$$

新增项恰好给出所需的所有边。若相邻两束同时复制，原项 $x_vx_w$ 变为 $(x_v\oplus x_u)(x_w\oplus x_z)$，其中包含两新顶点之间的 $x_ux_z$。更一般地，同层门作用于不相交的比特对，可以按任意顺序使用上述恒等式。

令 $b_i(s)$ 为完成第 $s$ 轮时第 $i$ 束已有的顶点数，$b_i(0)=1$。每轮将 $\min(b_i(s),a_i-b_i(s))$ 个新顶点分别配给不同的已有顶点。不同束使用互不相交的寄存器。因此

$$
b_i(s+1)=\min(2b_i(s),a_i),\qquad b_i(s)=\min(2^s,a_i).
$$

从每束一个代表扩展至全图共用 $N-h$ 个 CX，至多 $\lceil\log_2\max_i a_i\rceil$ 层。$\square$

### 引理 B　稳定子权重给出的深度下界

令 $K_v=X_v\prod_{u\in N_G(v)}Z_u$。这些对易、独立的算符生成图态稳定子群 $\mathcal S$。任一元素唯一写成 $K(S)=\prod_{v\in S}K_v$，因为它的二进制 $X$ 分量就是 $S$ 的指示向量。定义

$$
\eta(G)=\min_{\langle\mathcal B\rangle=\mathcal S}\max_{g\in\mathcal B}\operatorname{wt}(g).
$$

这里权重为非单位 Pauli 因子数。则

$$
D_2^{\min}(G)\geq\lceil\log_2\eta(G)\rceil.
$$

**证明。** 给定深度 $D$ 的制备线路 $U$，令

$$
H_0=\sum_i (I-Z_i)/2,\qquad H=UH_0U^\dagger.
$$

$H$ 为半正定算符，且 $|G\rangle$ 是唯一零能量基态。每层双比特门至多使一个算符的支撑翻倍，因此 $H$ 的每一项至多作用于 $k=2^D$ 个比特。该论证不要求 $U$ 为 Clifford 线路。

若 $k<\eta(G)$，所有权重不大于 $k$ 的稳定子生成真子群 $\mathcal S_k\subsetneq\mathcal S$。考虑

$$
\rho_k=2^{-N}\sum_{g\in\mathcal S_k}g,\qquad
|G\rangle\langle G|=2^{-N}\sum_{g\in\mathcal S}g.
$$

群平均 $|\mathcal S_k|^{-1}\sum_{g\in\mathcal S_k}g$ 是公共 $+1$ 本征空间的正交投影，秩为 $2^N/|\mathcal S_k|>1$，故 $\rho_k$ 为不同于目标纯态的归一化密度矩阵。两个展开式之差仅含权重大于 $k$ 的 Pauli 项。由 Pauli 正交性，它们对每个至多 $k$ 体算符的期望相同。因此 $\operatorname{Tr}(\rho_k H)=0$，与零能量空间只有一维矛盾。故 $2^D\geq\eta(G)$。$\square$

这一论证联系了 [Van den Nest 等人的定理 3](https://arxiv.org/pdf/quant-ph/0612186#page=4)及 [Yu 与 Wei 的引理 5.2](https://arxiv.org/pdf/2303.08938#page=18)。上面的直接证明也覆盖两比特情形。

**通用支撑公式。** 在 $K(S)$ 中，顶点 $u$ 上的二进制 Pauli 标记为

$$
x_u=\mathbf 1_{u\in S},\qquad z_u=|N_G(u)\cap S|\bmod 2.
$$

除了 $(0,0)$ 外，其余三种组合均有非平凡作用。尤其 $(1,1)$ 对应 $Y$，不会抵消成 $I$。映射 $S\mapsto K(S)$ 把集合对称差变成群乘法。

## 3. 定理一　达到秩宽下界的图在成束扩展后仍达到下界

设 $H$ 连通，$h\geq2$，$r=\operatorname{rw}(H)$，且在第 1 节模型中存在使用 $h+r-2$ 个双比特 Clifford 门的制备线路。对任意正整数束大小，$G=H[a_1,\ldots,a_h]$ 满足

$$
\operatorname{rw}(G)=r,\qquad N_2^{\mathrm{Cl}}(G)=N+r-2.
$$

**证明。** 从每束各取一个顶点得到诱导子图 $H$，故 $\operatorname{rw}(G)\geq r$。这里使用秩宽的诱导子图单调性。将原秩分解树限制到保留叶的最小子树并压缩度二节点，每个保留割的跨割矩阵都是原来某一跨割矩阵的子矩阵，二元秩不能增加。

由于 $H$ 连通、至少有两个顶点且各束非空，$G$ 连通。由 [Kumabe、Mori 与 Yoshimura 的定理 7](https://arxiv.org/pdf/2402.05874#page=4)，

$$
N+r-2\leq N+\operatorname{rw}(G)-2\leq N_2^{\mathrm{Cl}}(G).
$$

该文门数模型允许额外工作比特和测量，故其下界也适用于本文较受限的线路。上界则由假设的无辅助制备线路和引理 A 给出

$$
N_2^{\mathrm{Cl}}(G)\leq(h+r-2)+(N-h)=N+r-2.
$$

整条不等式链均取等，两个结论同时成立。$\square$

**环图推论。** 对 $k\geq5$，[同一文献定理 7 后的环图结论](https://arxiv.org/pdf/2402.05874#page=4)给出 $\operatorname{rw}(C_k)=2$。沿环的每条边执行一次 CZ 正好用 $k$ 门。因此 $N_2^{\mathrm{Cl}}(C_k[a_1,\ldots,a_k])=\sum_i a_i$。这包括奇环，后面的两层构造只用于偶环。

## 4. 定理二　完全二分图的联合最优性

设 $m,n\geq1$，$M=\max(m,n)$。则

$$
\begin{aligned}
N_2^{\mathrm{Cl}}(K_{m,n})&=m+n-1,\\
\eta(K_{m,n})&=M+1,\\
\lceil\log_2(M+1)\rceil&\leq D_2^{\min}(K_{m,n})\leq 1+\lceil\log_2 M\rceil.
\end{aligned}
$$

当 $M=2^t$ 且 $t$ 为非负整数时，同一条 Clifford 线路达到门数 $m+n-1$ 和最小深度 $t+1$。

**证明。** $K_{m,n}=K_2[m,n]$。基础图 $K_2$ 的唯一非平凡割秩为 1，一门 CZ 即可制备。定理一给出门数。将这一门放在第一层，再按引理 A 对两侧同时复制，即得上述深度上界和门数。

取两侧为 $A,B$，令 $|B|=M$。标准生成元的最大权重为 $M+1$。对任意 $S$，映射 $K(S)\mapsto |S\cap A|\bmod2$ 是非零群同态，因为任一 $a\in A$ 的 $K_a$ 映为 1。完整生成集不能全部落在其核内。对映为 1 的元素，$B$ 内所有顶点均有 $z=1$，且 $A$ 内至少一个顶点有 $x=1$。故权重至少为 $M+1$，证明 $\eta=M+1$。引理 B 给出深度下界。若 $M=2^t$，上下界均为 $t+1$。$\square$

## 5. 定理三　非均匀成束偶环的联合最优性

设 $\ell\geq3$，$M\geq1$，均为整数。沿基础偶环依次排列

$$
B_1,A_1,B_2,A_2,\ldots,B_\ell,A_\ell,B_1.
$$

每个 $B_i$ 有 $M$ 个顶点，每个 $A_i$ 有 $a_i$ 个顶点，其中 $1\leq a_i\leq M$。相邻两束间完全连接，各束内部及非相邻束之间均无边。下标按模 $\ell$ 计算。令

$$
G=C_{2\ell}[M,a_1,M,a_2,\ldots,M,a_\ell],\qquad
N=\ell M+\sum_{i=1}^{\ell} a_i.
$$

则

$$
\begin{aligned}
N_2^{\mathrm{Cl}}(G)&=N,\\
\eta(G)&=2M+1,\\
\lceil\log_2(2M+1)\rceil&\leq D_2^{\min}(G)\leq 2+\lceil\log_2 M\rceil.
\end{aligned}
$$

若 $M=2^t$ 且 $t$ 为非负整数，存在一条同时达到 $N$ 门和 $t+2$ 层的 Clifford 线路。

### 证明

**门数与并行构造。** 因 $2\ell\geq6$，定理一的环图推论给出最少门数 $N$。选取代表 $b_i\in B_i$ 和 $u_i\in A_i$。第一层并行执行所有 $CZ_{b_i,u_i}$，第二层并行执行所有 $CZ_{u_i,b_{i+1}}$。每层都是完美匹配。再用引理 A 并行扩展各束，合计 $2\ell+(N-2\ell)=N$ 门，深度至多 $2+\lceil\log_2 M\rceil$。

**生成权重上界。** 每个 $A_i$ 内的顶点恰有 $2M$ 个邻居。每个 $B_i$ 内的顶点有 $a_{i-1}+a_i\leq2M$ 个邻居。故标准生成元给出 $\eta(G)\leq2M+1$。

**生成权重下界。** 对任意 $K(S)$，定义

$$
p_i=|S\cap A_i|\bmod2,\qquad q_i=p_{i-1}\oplus p_i,\qquad
\Phi(K(S))=(q_1,\ldots,q_\ell).
$$

一个 $B_i$ 内所有顶点的 $Z$ 分量都等于 $q_i$。由于

$$
\bigoplus_{i=1}^{\ell}q_i=
\left(\bigoplus_i p_{i-1}\right)\oplus\left(\bigoplus_i p_i\right)=0,
$$

非零 $q$ 必有至少两个非零分量。每个这样的分量对应整束 $M$ 个非单位 Pauli 因子。即使从该束同时选取顶点，相应的因子也只是由 $Z$ 变成 $Y$，支撑不会缩小。

若 $q\neq0$，则 $p\neq0$，故 $S$ 至少包含一个 $A_i$ 中的顶点。这个顶点有 $x=1$，其作用为 $X$ 或 $Y$。它不属于前面计算的任何 $B_i$。从而

$$
\Phi(K(S))\neq0\quad\Longrightarrow\quad \operatorname{wt}(K(S))\geq2M+1.
$$

最后说明完整生成集不能避开这种元素。对称差使 $p,q$ 按位相加，故 $\Phi$ 是群同态。对 $u_i\in A_i$，有 $\Phi(K_{u_i})=e_i\oplus e_{i+1}\neq0$，其中 $e_i$ 为单位向量。于是 $\ker\Phi$ 是真子群。若存在全由权重至多 $2M$ 的元素构成的完整生成集，则其所有元素及乘积都属于 $\ker\Phi$，与完整性矛盾。这证明了 $\eta(G)\geq 2M+1$。

**深度与同时取等。** 由引理 B 得到所列深度下界。当 $M=2^t$ 时，

$$
\lceil\log_2(2M+1)\rceil=\lceil\log_2(2^{t+1}+1)\rceil=t+2.
$$

前述 $N$ 门构造的深度上界也为 $t+2$，故同一条线路同时最优。$\square$

### 例子与适用边界

以 $C_6[4,1,4,2,4,1]$ 为例，先以两层各 3 个 CZ 建立代表环，再以两层分别 4 和 6 个 CX 完成复制。该图有 16 个顶点、32 条边，$\eta=9$，因此 16 门、4 层同时最优。

- $M=1$ 时退化为普通偶环，结论仍成立。$\ell=2$ 对应四环，门数下界不适用。
- $M$ 非二的幂时权重公式仍成立。比如 $M=3$ 时定理三仅给出 $3\leq D_2^{\min}\leq4$。
- 若两侧束大小均任意变化，则不能保证每个非零 $q_i$ 均贡献 $M$ 个位置。对这种情形仅沿用定理一的门数结论。
- 本文没有证明任意非 Clifford 线路在成束偶环上也需要 $N$ 个双比特门。

## 6. 复核方法

使用 Python 3.10 或更新版本，无第三方依赖。从仓库根目录运行

~~~bash
python -B docs/graph-state-optimality/verify.py
~~~

[核验程序](verify.py)独立构造目标邻接矩阵，按层检查比特冲突，依次应用 CZ 与 CX 的二次相位变换，再枚举全部非单位稳定子并按权重做二元消元。它检查参数实例的生成权重与构造，并不遍历所有可能的量子线路。一般最优性由上述证明给出。
