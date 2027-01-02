# The sharp six-source contrast with two mixture tolerances

[Reader](sixways.md) · [Known endpoints](sixways-protocol.md) · [Experimental score](sixways-check.md)

## Setup

Let $a_0,a_1,a_2$ be unit vectors 120 degrees apart in the real plane. At the overlapping time the six preparations $h a_j$, $h=\pm1$, give normalized laws $\mu_{jh}$ over hidden instructions. This time is scheduled before choosing the analyzer and has common probability $1/2$. Other times can use a fair response independent of preparation. Uniform independent detection loss is applied separately. The costs below refer to the **middle-time laws**. For full laws with identical outer-time distributions before loss they would be multiplied by $1/2$.

Each instruction specifies $|v|\le1$ and a sign with mean $e\cdot v$ at dial direction $e$. Randomizing a preparation mixes its laws. Define

$$Q_j=(\mu_{j+}+\mu_{j-})/2,\qquad T_h=\tfrac13\sum_j\mu_{jh},$$

$$A=\tfrac13\sum_{i<j}\mathrm{TV}(Q_i,Q_j),\qquad B=\mathrm{TV}(T_+,T_-),\qquad
R=\tfrac16\sum_{j,h}\int h a_j\cdot v\,d\mu_{jh}.$$

Total variation is half the integrated absolute difference. Each cost lies between zero and one. $A=B=0$ implements all affine identities among these six points. Indeed the two independent opposite-pair differences and the alternating trine difference give three independent relations, exhausting the nullity of the six vectors $(1,h a_j)$ in three dimensions. For the target optical responses the six mean arrows are $h\rho a_j$, giving $R=\rho$.

## Result

With budgets $A\le a,\ B\le b$ in the unit square, the largest $R$ is the best weighted average of the last column of this table with nonnegative weights summing to one and weighted costs at most $a,b$.

| Point | $A$ | $B$ | $R$ |
|---|---:|---:|---:|
| O | 0 | 0 | $1/\sqrt3$ |
| P | 0 | $1/3$ | $2/3$ |
| Q | $1/4$ | 0 | $3/4$ |
| S | $1/2$ | 0 | $\sqrt3/2$ |
| T | 1 | 1 | 1 |

Furthermore the maximizing laws give **every** desired mean arrow $hR a_j$. Shrink their lengths uniformly to reach any smaller nonnegative contrast. Thus testing the single score is sharp for the full symmetric fringe. In particular

$$R_{\max}(0,b)=\min\{2/3,\ 1/\sqrt3+(2-\sqrt3)b\}.$$

When the opposite pairs agree, a common contrast .65 therefore requires $B\ge.27113248654$. These expressions refer only to the specified arrow rule and hidden mixture costs.

## Reduce an unrestricted law to a finite table

Use $\nu=\sum_j Q_j/3$ as a common probability measure. Write $d\mu_{jh}/d\nu=q_j+h d_j$. Then $\sum_j q_j=3$ and $|d_j|\le q_j$ almost everywhere. At each instruction the contributions to $A,B,R$ under $\nu$ are

$$x=\frac{\max q-\min q}{3},\qquad y=\frac{|\sum_j d_j|}{3},\qquad
\frac{v\cdot\sum_j d_j a_j}{3}\le z=\sqrt{\frac{3\sum_j d_j^2-(\sum_j d_j)^2}{18}}.$$

Here the three absolute pair differences sum to twice the range, and $a_i\cdot a_j=-1/2$ for different indices. Sort $q_0\ge q_1\ge q_2$ by a simultaneous permutation and choose the global sign of $d$ to give nonnegative sum. All three numbers $x,y,z$ are unchanged. On this polytope $x,y$ are linear and $z$ is convex because it is a norm of a linear image. Decomposing a point into vertices preserves both costs and can only raise the bound.

For a reproducible finite enumeration there is one equality $\sum q=3$ and nine inequalities, namely the six $q_j\pm d_j\ge0$, the two adjacent ordering inequalities and $\sum d_j\ge0$. Every vertex has five independent active inequalities in the equality plane. Take each of the $\binom95=126$ choices, solve with the equality, skip singular systems and check all nine inequalities. [Rational elimination](sixways.py) and the [full list](sixways-vertices.csv) give these distinct triples, with the last coordinate squared,

$$
(0,0,1/3),\ (0,1/3,4/9),\ (0,1,0),\ (1/4,0,9/16),\
(1/2,0,3/4),\ (1/2,1,1/4),\ (1,0,0),\ (1,1,1).
$$

Omitting entries dominated by lower costs and larger score leaves the five claimed rows. The resulting upper bound also holds after averaging, since any mixture of these local bounds is a feasible mixture of the rows.

## Why every row is attainable

For a vertex use twelve equiprobable instruction labels under $\nu$, one for each permutation of the three indices and each simultaneous sign reversal of $d$. On each label use the transformed densities $q_j+h d_j$ and point $v$ along $\sum d_j a_j$ with unit length, taking zero when the sum vanishes. Each source law is normalized because $q_j$ averages to one and $d_j$ averages to zero. The costs are unchanged and the scalar bound is tight on every label.

The triad permutations act by plane rotations and reflections. Reflecting through $a_j$ fixes the source law for index $j$, so the mean arrow for that source is parallel to $a_j$. Cyclic permutation gives a common coefficient and simultaneous sign reversal makes the negative means opposite. The attained scalar $z$ fixes the coefficient. Mixing these constructions with a shared label proves attainability. If only the vector is retained, forgetting duplicate labels can only decrease the costs, also sufficient for upper budgets.

## Evaluating the answer without a solver

Set $u=\sqrt3$. The envelope is the minimum of the following five affine expressions.

$$
\begin{aligned}
&1/u+(3-4/u)a+(2-u)b,\\
&(3-u)/2+(2u-3)a+(3u-5)b/2,\\
&2/3+(u-4/3)a,\\
&u-1+(2-u)a,\\
&u/2+(1-u/2)b .
\end{aligned}
$$

Each has nonnegative slopes and bounds the five entries by substitution. The first two are attained on triangles OPQ and PQS in the cost plane. Above segment PS for $a\le1/2$, use the point on PS with that first coordinate. For $a\ge1/2$ use segment ST, stopping at the first budget reached. These cases fill the unit square and attain one bound everywhere.

The construction gives probabilities for a given count and a given schedule. It explains neither why one count occurs nor how an apparatus prepares the instructions.
