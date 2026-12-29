# 41G · A lower bound on the pair moment at a fixed harmonic

[Reader](fewpairs.md) · [Screen](fewpairs-protocol.md) · [Numerical and experimental test](fewpairs-check.md)

## Statement

Take the smooth pointwise unitary mixer on the filled ring as in [41D](resolved-proof.md). Accept $r\ge1$ orthonormal rows of an $r\times m$ complex matrix $Q$. All rows analyze harmonic $h\ge1$ with multipliers $z^{-h}Q_{ia}/\sqrt h$ on channel $a$. Let $b_i$ be the normalized annihilators, $N=\sum b_i^\dagger b_i$ and put
$$
 \gamma_i=\langle b_i\rangle,\qquad \mu=\mathbb E N,\qquad
 s=\mu-\|\gamma\|^2,\qquad F_2=\mathbb E[N(N-1)],\qquad L=\frac{r}{(r+1)h}.
$$
All are dimensionless. For the prepared pure sea, without any restriction on grade, number of pairs, energy or nonzero mean,
$$
 F_2\ \ge\ B_L(s):=
 \begin{cases}
 0 & s\le L,\\
 2\left[s-\sqrt{L^2+(s-L)^2}\right]^2 & s>L .
 \end{cases}
$$
The bound is increasing above $L$. At $h=1$ and zero mean field it approaches the [41F](neverpair-proof.md) rate ceiling at zero pair content. It gives a conservative margin at positive pair content. For one accepted mode there is a stronger simple estimate below. These are results for one common harmonic. General wave shapes remain outside this proof.

## 1. The two ends of a transition

Use the crossing matrices $C_i=P_+U^\dagger\operatorname{diag}(Q_{ia})U z^{-h}P_-/\sqrt h$. Normal ordering pulled through the mixer gives a scalar $\gamma_i$ and a one-pair amplitude $C_i$ when applied to the reference. Thus $s=\sum_i\|C_i\|_F^2$. On the tensor product of empty and conjugate occupied spaces put
$$
 X=\sum_i |C_i\rangle\langle C_i|,\qquad
 Y=\sum_i C_i C_i^\dagger,\qquad Z=\sum_i C_i^\dagger C_i.
$$
The two reductions of $X$ are $Y$ and the transpose of $Z$. All three have trace $s$. Their finite norms follow from smoothness. Truncate each frequency space first and pass to the limit in Hilbert–Schmidt norm for the $C_i$ and trace norm for the positive operators. No truncation of the **physical** excitation count is needed.

We have $F_2=\sum_{ij}\|b_i b_j\Psi\|^2$. Retain just the two-pair parts after pulling back to the reference. Writing $S_+,S_-$ for swaps of the two empty and two occupied indices on the doubled pair space gives
$$
 F_2\ge \Delta=\operatorname{tr}\big[(X\otimes X)(I-S_+)(I-S_-)\big]
 =s^2+\operatorname{tr}X^2-\operatorname{tr}Y^2-\operatorname{tr}Z^2 .
$$
Indeed the coefficient for empty indices $a<b$ and occupied indices $c<d$ is
$C_{i,ac}C_{j,bd}+C_{j,ac}C_{i,bd}-C_{i,ad}C_{j,bc}-C_{j,ad}C_{i,bc}$ up to a common sign. Summing squares over ordered distinct indices instead repeats each four times. Each antisymmetrizer without its factor $1/2$ squares to twice itself. The factors cancel. This is why the formula counts **ordered** pairs. A classical reading in marginal eigenbases gives a lower bound by dropping off-diagonals of $X$ in $\operatorname{tr}X^2$. It counts the mass of two draws differing at both ends.

## 2. A channel variance controls each reduction

For a normalized occupied one-particle wave $y$, each $C_i y$ is unchanged if one subtracts a **constant** channel coefficient from every $Q_{ia}$, since $z^{-h}y$ remains occupied. For an integral estimate one cannot freely choose that constant at each time.

There is a further simplification for the fixed harmonic. Put
$$
 \bar p_a=\int |(Uy)_a|^2,\qquad c_i=\sum_a Q_{ia}\bar p_a .
$$
These numbers are independent of time. Subtract $c_i$ and drop the output projection, a contraction. With $M=\operatorname{diag}\bar p-\bar p\bar p^\mathsf T$ we get
$$
 \langle y,Z y\rangle=\sum_i\|C_i y\|^2
 \le\frac1h\sum_{ia}\bar p_a|Q_{ia}-c_i|^2=\frac1h\operatorname{tr}(Q M Q^\dagger).
$$
For $Y$ take a normalized empty wave and use the adjoints. Now $z^h$ preserves the empty space. The same variance bound applies.

The trace is at most the sum of the largest $r$ eigenvalues of the real symmetric covariance $M$, since projections have diagonal weights in $[0,1]$ of sum $r$ in its eigenbasis. These eigenvalues admit real orthonormal eigenvectors. Thus even for complex $Q$ we can bound by a real $r$-dimensional projection of the coordinate vertices, of diameter at most $\sqrt2$. [Lim and McCann, Theorem 1.10](https://arxiv.org/pdf/2001.11851#page=6) bounds the variance by $r/(r+1)$. Equivalently, the smallest enclosing ball has its center in the convex hull of at most $r+1$ contact points. Otherwise a separating direction decreases the radius, or one removes an affine dependence. Its squared radius is half the mean squared distance of two independent contact points weighted to have that center as mean. Equal points contribute zero with probability at least $1/(r+1)$. The original variance cannot exceed this squared radius. We have $\|Y\|,\|Z\|\le L$.

## 3. From the marginal caps to pairs

Suppose $s>L$. Write $a=\|Y\|_F$, $b=\|Z\|_F$, $c=\|X\|_F$. Both $a,b$ are at most $D=\sqrt{L^2+(s-L)^2}$. When $s\le2L$, packing eigenvalues up to $L$ maximizes the squared sum by convexity. When $s>2L$, the bound $a^2,b^2\le Ls\le D^2$ suffices.

[Audenaert, Theorem 1](https://arxiv.org/pdf/0705.1276#page=1) at exponent two gives $a+b\le s+c$. This holds by continuity for the trace-class limit. Consequently
$$
 \Delta\ge s^2+(a+b-s)_+^2-a^2-b^2\ge s^2+(2D-s)^2-2D^2=2(s-D)^2 .
$$
The middle expression is nonincreasing in each argument on $[0,s]$, with derivative $-2a$ or $2(b-s)$ in $a$. Also $D\ge s/\sqrt2$. Taking the positive part **before** squaring is essential. For $r=1$, $X$ has rank at most one, so $\Delta\ge2s(s-L)$ directly from $c=s$, $a^2,b^2\le Ls$.

## 4. Accessible versions

With an independent bound $\|\gamma\|^2\le u$, the measured probability $p=\Pr(N=1)$ gives $s\ge p-u$. Without a phase reference, writing $a_0=\Pr(N=0)$ and $v=\sum_{n\ge2}n\Pr(N=n)$ gives
$$
 \|\gamma\|\le\sqrt{a_0 p}+\sqrt{(1-a_0)v},\qquad
 s\ge p^2-\sqrt{F_2}.
$$
For the first inequality separate the vacuum-to-single amplitude and use Cauchy–Schwarz on the remaining annihilated vector against the nonvacuum sector. Squaring, use $s=p+v-\|\gamma\|^2$, $1-a_0\ge p$, $2\sqrt{a_0(1-a_0)p}\le1$ and $v\le F_2$. Hence one can test $F_2\ge B_L(p^2-\sqrt{F_2})$ using count data only. Phase randomization across different preparations must be modeled separately. The pure-preparation mean cannot generally be replaced by a vanishing mean after classical randomization.

If $N\le K$ independently, then $\Pr(N\ge2)\ge F_2/[K(K-1)]$ for $K\ge2$. Without such information, an abstract distribution can put a fixed pair moment into probability proportional to $K^{-2}$ at $K$ counts. Whether the given free-stream model itself allows such a tail is a separate question.
