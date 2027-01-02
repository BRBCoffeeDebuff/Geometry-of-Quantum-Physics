# 59E · Unknown inputs and two criteria for the same positive instrument

[Reader](anyinput.md) · [Checks](anyinput-check.md) · [Literature and protocol](anyinput-protocol.md)

### A fixed experiment

Let $L_{yi}$ be the probability of report $y$ on definite input $i$, with each column normalized. Use amplitudes $\sqrt{L_{yi}}$ and pair overlap $\sum_y\sqrt{L_{yi}L_{yj}}=C$ for $i\ne j$. The likelihood system is independent of the input probabilities $p$. Write $w_y=p\cdot L_y$ and $X_i=p_i L_{yi}/w_y$. The cost and full reveal price are
$$
Q_L(p)=\sum_{y:w_y>0}\frac{\sum_i p_i^2 L_{yi}^2}{w_y}-\sum_i p_i^2,\qquad D(p)=1-\sum_i p_i^2 .
$$
The same formulas hold with densities relative to the sum of the path laws and integrals. This prices movement in a known prior’s display, with the probe held fixed. It neither supplies the prior to a physical recorder nor forces that recorder into existence.

### Fractional price

The least possible $\sup_{D>0}Q_L/D$ is $1-C$. For every balanced two-path input this is a lower bound by [59A](jumpcost-proof.md) with two pointers. Equality for every pair forces the two likelihoods to be identical wherever both are positive. Since there are finitely many pairs, each report has likelihood $a_y$ on a subset $S_y$ and zero elsewhere, almost surely. Conversely for any such mask system
$$
D-Q_L=E\sum_{i\ne j}X_iX_j
=\sum_{i\ne j}p_ip_j\sum_{y:S_y\supset\{i,j\}} a_y/p(S_y)\ge CD .
$$
Terms from empty-weight sets are omitted. This proves necessity and sufficiency. The full reveal or silence and all [59D](shortlist-proof.md) lists with the required overlaps attain it. The identity covers pure-input limits wherever the ratio itself is defined.

### Absolute price of the symmetric masks

For the uniform size-$j$ mask family in 59D, the worst $p$ can be taken uniform on some $s$ occupied paths. This remains true for any mixture of sizes with the chosen size recorded. To see it fix $p_i+p_l=r$ and vary $z=p_i p_l$. Group the contributions in the first sum for $Q$ by membership of the two indices. Terms with both present are affine in $z$. Terms with neither present are constant. Pair two subsets differing only by swapping the indices. The remaining paths have total $u$ and sum of squares $v$. Up to the common positive multiplier the paired contribution is
$$
r-2u+(u^2+v)(r+2u)/(z+ru+u^2).
$$
At $u=0$ use the continuous constant $r$. The sum is convex in $z$, including the affine subtraction of prior purity. At a maximizer with fewest positive entries an unequal positive pair is impossible. Its interior value would force a maximum also at the endpoint with one entry deleted. Compactness holds by the continuous zero convention on unlit subsets.

For uniform $s$ each subset meeting the support contributes $1/[s\binom{m-1}{j-1}]$ to mean posterior purity. Hence the maximum for size weights $\alpha_j$ is
$$
\max_{2\le s\le m}\sum_j\alpha_j B_{m,s}(j),\quad
B_{m,s}(j)=\frac1s\left[\frac m j\left(1-\frac{\binom{m-s}j}{\binom m j}\right)-1\right].
$$
A pure input costs zero. With adjacent sizes giving the desired $C$, this is an upper bound on the minimax cost. A lower bound for every instrument is the maximum over $s$ of the known uniform-input minimum of 59D applied to $s$ paths. It allows the device to know the occupied subset in advance.

### Small dimensions

For three paths, the upper expressions at $s=2,3$ are exactly those lower expressions. The maximum is $\max\{2/3-C,(1-C)/2\}$, switching at $C=1/3$. For four paths and $0\le C\le1/3$, interpolate the columns for list lengths 1 and 2 in the table. The largest is either $3/4-3C/2$ or $2/3-C$, both lower bounds. For $C\ge1/3$ the two-path row dominates and equals $(1-C)/2$.

| Occupied paths | List 1 | List 2 | List 3 | List 4 |
|---|---:|---:|---:|---:|
| 2 | 1/2 | 1/3 | 1/6 | 0 |
| 3 | 2/3 | 1/3 | 1/9 | 0 |
| 4 | 3/4 | 1/4 | 1/12 | 0 |

From five onward this lower-bound method can leave a gap. A meter that is optimal on one face need not be optimal simultaneously on every overlapping face. This calculation alone leaves the larger minimax problem open.
