# A finite independent clock in a common-phase discrimination test

[Reader](morepulses.md) · [Checks](morepulses-check.md) · [Literature and protocol](morepulses-protocol.md)

### Assumptions and exact ceiling

Let $x$ be one known pure pulse with finite integer frequency distribution $p$. Include at least two occupied frequencies. One hypothesis gives $m$ copies of $x$ aligned with a single known independent reference. The other applies one uniform time translation to the whole train. The receiver has one reference with support in $d$ consecutive energies of the same spacing. Use any joint effect commuting with total energy. Let $D_{m,d}$ be the maximum difference of two acceptance probabilities over the measurement and reference. The equal-prior success rate is $(1+D_{m,d})/2$.

Write $g$ for the gcd of the differences of occupied frequencies and $k=\lceil d/g\rceil$. Then
$$D_{m,d}\le 1-1/k,\qquad \lim_{m\to\infty}D_{m,d}=1-1/k.$$
With a single occupied tone both hypotheses agree. The resource restriction is on the **whole receiver**, excluding a further timing signal. A fresh clock per pulse is a different experiment.

### Finite formula

By [symmetry averaging](morepulses-protocol.md) we can average both joint states over a common time origin and use ordinary trace distance. Indeed both resulting states commute with total energy so the optimal positive spectral projector is allowed. Convexity permits a pure clock. Write $b_j$ for its energy probabilities, $0\le j<d$, and $P=p^{*m}$ for the law of the total signal energy. In each signal energy there is just one occupied direction in the pure train, regardless of degeneracy. In total-energy sector $s$ put $q_j=b_j P_{s-j}$. The difference matrix on the occupied directions is
$$\sqrt q\,\sqrt q^{\,T}-\operatorname{diag} q$$
up to a choice of phases. Common randomization removes coherence between signal energies while retaining all coherence within a signal energy. This matrix has trace zero and at most one positive eigenvalue. Its trace-distance contribution is zero for support of size at most one, otherwise the unique positive root $\lambda(q)$ of
$$\sum_j\frac{q_j}{q_j+\lambda}=1.$$
This follows by solving the rank-one eigenvector equation. In particular
$$D_{m,d}=\max_{b\ {\rm probability}}\ \sum_s\lambda\big((b_jP_{s-j})_j\big).$$

This is a concave maximization over probabilities. The function $\lambda$ is homogeneous and its superlevel set $\lambda\ge1$ is convex since $\sum q_j/(q_j+1)$ is concave. Normalize two arguments by their positive values and mix with weights proportional to those values to get superadditivity. Extend by continuity, giving concavity. At a strictly positive candidate $b$, omit sectors that contribute zero identically. Differentiate the secular equation in the rest. By homogeneity the largest component of the summed gradient is an upper bound on the optimum by the supporting plane inequality.

For $d=2$ use equal weights to maximize the single clock factor, giving
$$D_{m,2}=\tfrac12\sum_s\sqrt{P_s P_{s-1}}.$$
This is the shifted overlap of the [prior two-component comparison](morepulses-protocol.md). With no clock the sector differences are all zero. This holds for **every** collective reader subject to the symmetry, including adaptive processing whose overall effect respects it.

### Why the ceiling holds and can be reached in the limit

In a sector, nonzero entries of $q$ have indices congruent modulo $g$. There can be at most $k$. By permutation symmetry and concavity the root is largest at equal entries for fixed mass and support bound. The root there is $(1-1/k)\sum_j q_j$. Summing proves the ceiling.

For the reverse limit choose equal clock weights on $0,g,\ldots,(k-1)g$, all within the allowed interval. Use in each sector the effect proportional to the all-ones matrix with entries $1/k$, compressed to the existing directions and with phases aligned. Its acceptance difference is
$$k^{-2}\sum_{0\le r\ne t<k}\ \sum_s\sqrt{P_{s-rg}P_{s-tg}}.$$
Each overlap tends to one. Here is an elementary justification even with holes in the single-pulse spectrum. For any two occupied frequencies $a,b$, split off a positive weight of the fair distribution on that pair from $p$. In $m$ draws the number of pair draws tends to infinity in probability. Conditioned on that count and the other outcomes, the sum is a translated fair binomial in steps $|a-b|$. Its total variation distance to a shift by one such step equals its largest atom by unimodality, tending to zero. Averaging preserves the bound. Bézout and the triangle inequality give convergence for every fixed multiple of $g$. The square-root overlap is at least one minus total variation. This proves the limit without a Gaussian approximation.

### Which phase can be tested?

For any measurement lacking a clock the pure train and its common phase average give identical probabilities. With a clock the proposed test compares alignment with that independent standard. A random classical common origin and the repeated ideal shift drive from a definite initial energy in [53S](twopulse-proof.md) give the **same density matrix** for any fixed train length if the ladder is sufficiently elevated for that length. No measurement of the train can distinguish those two preparations, even with an independent reference. This statement does not bound the resources required for unlimited operation at fixed elevation.
