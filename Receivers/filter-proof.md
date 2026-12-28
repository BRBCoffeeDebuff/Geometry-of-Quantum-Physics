# 32V · Selecting exactly one registered wave

[Physical interpretation](filter.md) · [Comparison and screen](filter-protocol.md) · [Sharp threshold benchmark](longring-proof.md)

## Modes and marks

Keep a fixed orbital grade $n\ge1$. Let $\eta_j$ be the probability of collecting a quantum in harmonic $j$. Each harmonic mixes with its own empty mode in a passive linear splitter. A number state of $k$ quanta incident on such a splitter gives binomial counts by expanding the transformed creation operator to power $k$. Photon number counting after these independent splitters is diagonal in input occupation. Thus the [permutation law](orbital-proof.md) is independently marked by **cycle**, with probability $\eta_j$ at length $j$. No common saturating switch, coherent mixing among frequencies, conditional feed-forward or added light is included.

For the zero and one probabilities $A_n,B_n$, conditioning on the cycle of object 1 gives $A_0=1,B_0=0$ and

$$
n A_n=\sum_{j=1}^n(1-\eta_j)A_{n-j},\qquad
n B_n=\sum_{j=1}^n[(1-\eta_j)B_{n-j}+\eta_j A_{n-j}].
$$

The marked generating function is $\exp(\sum_{j\ge1}[1+(y-1)\eta_j]x^j/j)$. Differentiate in $\eta_j$ and take the coefficient of $x^ny$ to obtain $\partial B_n/\partial\eta_j=(A_{n-j}-B_{n-j})/j$. Collecting more power can therefore reduce the chance of one.

## The smallest counterexample

At $n=1$ the best collection is transparent. At $n=2$ there is a single harmonic-2 quantum with probability $1/2$ and two fundamental quanta otherwise. Consequently

$$
B_2=\eta_2/2+\eta_1(1-\eta_1).
$$

Every sharp threshold gives at most $1/2$. The exact optimum is $3/4$ with $\eta_2=1,\eta_1=1/2$. The change is entirely in registered counts. The preparation is the same.

## Global optimum when a third or less is blocked

Assume $\eta_j=0$ whenever $3j\le n$. Write $x_j=\eta_j/j$ with $0\le x_j\le1/j$, and $S=\sum x_j$. At most two collected cycles can fit. The marked generating function or direct choice of ordered pairs gives

$$
B_n=S-\sum_{j+k\le n}x_j x_k .
$$

The sum includes the diagonal with the factorial multiplicity for two separate cycles of the same length. At fixed $S$, fill the largest indices first up to their capacities. This minimizes the subtracted sum. Indeed for $S>0$ divide by $S^2$ to obtain the probability that two independent samples from masses $x_j/S$ sum to at most $n$. Filling from the top maximizes every upper tail under the caps. Coupling by common uniform quantiles moves both samples weakly upward. This proves a **global** optimum in this class with a sharp threshold except for at most one partial edge. It does not assert every optimizer is unique.

With all higher harmonics open, fixing the edge index $j$ leaves a linear or concave quadratic function of $\eta_j$. Its linear coefficient about zero is the derivative above. Its quadratic coefficient is $-1/j^2$ for $2j\le n$ and zero otherwise. Compare the clipped vertex with endpoints for each allowed edge. At grade 5 the choice $j=2,\eta_2=1/3$ gives $73/90$ against $47/60$ for the best sharp threshold. No numerical search is needed for these comparisons.

An interior vertex beats the better endpoint by at most $1/(4j^2)<9/(4n^2)$. The best sharp threshold in this class approaches the [32U](longring-proof.md) value .8284995069. The lower bound uses the index nearest $n/(1+\sqrt e)$, eventually above $n/3$. The upper bound follows by applying 32U to each allowable threshold $K>n/3$, so $K$ tends to infinity uniformly. Thus for this class the partial improvement disappears in the continuum.

## A conservative obstruction for unrestricted diagonal filters

Let $s=\sum_{j\le n/2}x_j$, $h_n=\sum_{n/2<j\le n}1/j$. The expected total count is at most $s+h_n$, so $B_n\le s+h_n$. For $Y$ the number collected in harmonics at or below half the grade, $\mathbb E (Y)_2=s^2$ since all pairs fit. Here $(Y)_k=Y(Y-1)\cdots(Y-k+1)$. Also $\mathbb E (Y)_3\le s^3$ since some triples may not fit. Both statements follow by differentiating the generating function with only these modes marked. The pointwise inequality

$$
1_{\{Y\ge2\}}\ge (Y)_2/2-(Y)_3/3
$$

holds by checking $Y=0,1,2,3$ and noting the right side is negative at larger values. If $s>1$ thin this group further to mean 1. Having at least two after thinning requires at least two before. With $z=\min(s,1)$ this yields

$$
B_n\le\min\{s+h_n,\ 1-z^2/2+z^3/3\}.
$$

In particular, if $s\ge1/4$ the upper bound is at most $187/192$ by monotonicity of $z^2/2-z^3/3$. If $s<1/4$ the first bound is below $1/4+h_n$ and $h_n\to\log2$. Thus the unrestricted optimum has limsup at most $187/192\simeq.9740$. This loose bound already excludes deterministic one-count conversion at large grade with **any** independent passive collection. It is not a proof that .82850 remains optimal for all filters. It applies to a no-hole source with grade tending to infinity, not an input with weight at the special grade one.

## Verification and open step

[Simulation](filter.py) compares the marked recurrence against partition-by-partition polynomial convolution at grades 2–16 and finite differences of every transmission derivative ([checks](filter-check.csv)). [Optimization](filter-opt.csv) includes the exact restricted candidate, all-open, all-closed and twelve seeded random starts for bounded optimization at each grade. The largest score found agrees with the restricted result in all sampled cases through 128, including 37 and 64. One initialization is the restricted solution itself. Some searches get stuck at worse local values. These are **lower bounds only** for the full problem. To close the gap one must control the contribution from low indices where three or more marked cycles can occur, or exhibit a better response.
