# A finite optimization for arbitrary internal memory

[Reader](levelmemory.md) · [Checks](levelmemory-check.md) · [Literature and protocol](levelmemory-protocol.md)

### Statement

Keep the independent sites, known left incidence, pure reserve at fixed total $K\ge1$, energy conservation and exhaustive two receipts of [54U](portprice-proof.md). Allow arbitrary finite multiplicity at each energy. Write $p_j$ for the initial probability of left level $0\le j\le K$, $y_j$ for the weight at that level diverting to the right, $0\le y_j\le p_j$, $y_K=0$. The orthogonal-total decomposition makes these weights well defined without an intermediate measurement. Set $\sum p_j=1$, $\sum y_j=M$. Then the supremum of the unconditional return probability is

$$
\max_{p,y}\ B(p,y),\qquad
B=\left(\sum_{j=0}^K\sqrt{p_j(p_j-y_j)}\right)^2+
\left(\sum_{j=0}^{K-1}\sqrt{p_{j+1}y_j}\right)^2.
$$

The finite optimization attains its maximum by compactness. The physical statement is a supremum over finite devices. No claim of a global numerical optimizer for arbitrary $K$ is needed.

**Upper bound.** The output with a left receipt and starting level $j$ has norm $\sqrt{p_j-y_j}$ and finishes at the same level. Projection on the target reserve contracts it to at most $\sqrt{p_j(p_j-y_j)}$. Right receipts have norm $\sqrt{y_j}$ and finish at $j+1$. Add the projected vectors within a receipt by the triangle inequality and add the two squared norms because the receipts are orthogonal. This proves the bound even with general residual output records.

**Construction.** Let $b_j=y_j/p_j$ on populated levels, zero otherwise. From $j$, letter $u=1$ occurs with weight $b_j$, letter $u=0$ with weight $1-b_j$, followed by level $j+u$. Denote the resulting conditional word probabilities by $P_j(w)$. Use each label $(j,w)$ on both sides, at complementary energies $j$ and $K-j$. Include the empty word. Prepare a pure superposition of matching pairs, with amplitude

$$
\sqrt{p_j P_j(w)}\, a_\ell,\qquad
|w|=\ell=1,\ldots,D,\qquad
a_\ell=\sqrt{2/(D+1)}\sin(\ell\pi/(D+1)).
$$

Each side transforms its local label $(j,uv)$ into $(j+u,v)$ and outputs energy $1-u$ on the left and $u$ on the right. Each local map is injective on its input columns because its own receipt recovers $u$. It preserves local energy, so these isometries extend within total-energy sectors. Both use the stored labels without reading the remote laboratory. This state costs at most $\sum_{j=0}^K\sum_{\ell=0}^D\sum_{h=0}^{\min(\ell,K-j)}{\ell\choose h}$ paired labels, since a word can increase the level at most $K-j$ times. Multiplicity is counted as a resource even when it costs no additional energy in this model.

The two receipt probabilities are exactly $1-M,M$ at every depth. Given $u$, the tail has distribution $P_{j+u}$, so its square-root overlap with the target conditional tail sums to one. The remaining length overlap is the known [sine shift factor](levelmemory-protocol.md) $\sum_{\ell=2}^D a_\ell a_{\ell-1}=\cos(\pi/(D+1))$. Consequently the achieved return is exactly $B\cos^2(\pi/(D+1))$. The finite sequence approaches the upper bound at fixed flow. The words are labels for an engineered state. They impose no future boundary condition on nature.

### What extra memory cannot hide

Regardless of label count, the final mean left reserve energy rises by $M$. For the observable $j/K$ the change of expectation is bounded by trace distance, which is at most $\sqrt{1-F}$ from a pure target. Hence

$$
1-F\ge (M/K)^2 .
$$

This coarse bound needs no diagnosis of degeneracies. At $M=1$ the formula for $B$ reduces to the sine path of [54U](portprice-proof.md) because $p_K=0$. At $M=0$ unchanged delivery passes perfectly.

For $K=1$ and $0<M<1$, let $x=p_0\in[M,1]$. The bound is $(1-x+\sqrt{x(x-M)})^2+M(1-x)$. With $t=\sqrt{1-M/x}$ it becomes

$$
\left(1-\frac M{1+t}\right)^2+M-\frac{M^2}{1-t^2}.
$$

Its derivative has the sign of $1-M/(1+t)-Mt/(1-t)^2$. The subtracted sum increases strictly for $t>0$, from $M$ to a value above one at $\sqrt{1-M}$. The unique interior root gives $0.6162526832\ldots$ at $M=1/2$. No finite memory attains this interior maximum. Saturation of the correct-receipt projection at starting level zero would require its output in that term to factor into the original normalized level-zero reserve vector and a receipt state. This already needs at least the original level-zero Schmidt rank. The nonzero diverted term adds at least one more because its records are orthogonal on **both** sides. Local isometries preserve the original rank of that component before the two receipt projections. A finite rank cannot satisfy both requirements.

At $K=2$, uniform $p$ and $b=(3/4,3/4,0)$ give $M=1/2$, $B=7/9$. At depth 20 even the finite device beats the 75% ceiling. This is a lower example for the unrestricted two-tick optimum.
