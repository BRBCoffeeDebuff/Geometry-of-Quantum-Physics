# One changed row controls every squared volume

[Reader](fairplane.md) · [Checks](fairplane-check.md) · [Literature and protocol](fairplane-protocol.md)

## State, update and claim

Let $V$ be an $m\times r$ matrix of orthonormal complex columns, $1\le r<m$. Only the plane matters. Set $P=VV^\dagger$ and $q_i=P_{ii}$. These assumed meter readings are in $[0,1]$ and sum to $r$. Each step selects a row $i$ given the available past, multiplies it by $\sqrt\lambda>0$ and orthonormalizes the columns. Gains can be history dependent. With the choice of port included in the conditioning, impose
$$
 E(q_i'\mid\text{past},i)=q_i.
$$
This is an assumption about conditional power after readjustment, stronger than just keeping the long-run mean at that port fixed.

For each size-$r$ subset $S$ define the geometric quantity $p_S=|\det V_S|^2$. Cauchy–Binet gives $\sum p_S=1$. Weight row $i$ and take the Gram determinant. The rank-one determinant lemma and Cauchy–Binet give respectively
$$
 Z=1+(\lambda-1)q_i=\sum_S \lambda^{\mathbf1_{i\in S}}p_S.
$$
Thus $\sum_{S\ni i}p_S=q_i$. The common right factor in orthonormalizing contributes squared determinant $1/Z$, proving
$$
 p'_S=p_S\lambda^{\mathbf1_{i\in S}}/Z,\qquad q_i'=\lambda q_i/Z .
$$
The ratios within each group are fixed. For $0<q_i<1$ the new group masses are $q_i'$ and $1-q_i'$. Hence the stated mean condition makes every $p_S$, and consequently **every** $q_j$, a bounded martingale. Endpoints are fixed by the update. A unitary change of plane basis leaves these arguments invariant. This is the finite-gain counterpart of the [conditioning and monitoring identities](fairplane-protocol.md).

If the limiting readings are binary, exactly $r$ are one. The limiting weights are then one on that subset and zero elsewhere by their marginals. Bounded convergence gives the terminal law $p_S(0)$. This conclusion holds for any update schedule with that terminal property. Fairness alone is insufficient for convergence to a vertex, as unit gain or ignoring all but one port shows.

## Finite error and an explicit convergent dynamics

Write $b=E(q_i'\mid\text{past},i)-q_i$. Since the two groups gain $b$ and $-b$ proportionally within each group, the total variation distance between the conditional mean weight vector and the old one is exactly $|b|$. At any bounded stopping step, report the $r$ largest readings as $R$ with a fixed tie rule. Let $L=\sum_{j\notin R}q_j$. The mass away from $R$ is at most $L$ by summing outside marginals. Telescoping and convexity give
$$
 d_{\rm TV}(\mathcal L(R),p(0))\le E L+\sum_{\text{steps}} E|b|
$$
with zero increments after stopping. Rounding here is a deliberately added statistic.

Choose amplitude gains $2,1/2$, so $\lambda=4,1/4$. At an interior value $q$ the unique unbiased plus probability is $\pi_+=(1+3q)/5$, since the two post-readings are $4q/(1+3q)$ and $q/(4-3q)$. Use its continuous extension at the endpoints. For $h(q)=\sqrt{q(1-q)}$ substitution gives $E h(q_i')=(4/5)h(q_i)$. All other $h(q_j)$ decrease in conditional mean by concavity. With one visit to each port per round in fixed order,
$$
 E L_n\le\frac12(4/5)^n\sum_i h(q_i(0)).
$$
Indeed $\sum q_i^2\le\sum_{i\in R}q_i$ by maximizing a linear functional over fractions in $[0,1]$ with sum $r$. Thus $L\le\sum q_i(1-q_i)\le\sum h(q_i)/2$. The bounded martingale limits at all steps are binary almost surely by the decay of $E h$ along rounds. Positive finite gains preserve the support of every nonzero minor. Starting with more than one nonzero minor therefore forbids finite exact selection.

For a finite tolerance $\eta>0$ the first round with $L\le\eta$ has tail at most $\min(1,C(4/5)^n/\eta)$ after $n$ rounds, $C=\sum h(q_i(0))/2$. This bounds the mean by summing the tail. For the tetrahedron and $\eta=0.05$ the bound is $14+20(4/5)^{14}/(1-4/5)<18.4$ rounds. A deadline incurs at most that tail as a miss probability and should retain those failures. Each round uses $m$ gain operations and orthonormalizations. There is no time scale or energy per operation in the model.

## Two counterexamples and the ordinary comparator

For the tetrahedron all six squared areas are $1/6$. With equal chance apply simultaneous amplitude gains $(2,2,1/2,1/2)$ or their reciprocals. The two complementary areas 12 and 34 receive relative factors 16 and $1/16$ in one order or the other. The other four retain factor one. Symmetry keeps every **mean** reading at $1/2$, but the combined area of 12 and 34 changes from $1/3$ to $257/321$. Subsequent fair single-row rounds preserve the new law. Thus single-row control is substantive.

Even on one row there is no state-independent positive random multiplier that works nontrivially for all $q$. Dividing the mean equation by $q$ and taking $q\downarrow0$ gives $E\lambda\le1$ by Fatou. Applying the complementary equation at the other endpoint gives $E(1/\lambda)\le1$. Hence $\lambda=1$ almost surely.

In ordinary monitored free-fermion theory write $n_i$ for the occupation projection. The two probe operators $(I+n_i)/\sqrt5$ and $(2I-n_i)/\sqrt5$ have squares summing to identity. The first has probability $(1+3q_i)/5$ and the two branches multiply occupied relative to unoccupied amplitudes by 2 and $1/2$. The normalized Slater state is precisely the updated plane. Conversely one could draw a subset with law $p(0)$ and reveal noisy membership reports correct with probability $4/5$ on each query. [Bayes' rule](fairplane-protocol.md) gives the same recursion for the weights. Neither representation establishes what physically samples the sign.

For ordinary waves an imposed gain changes the raw summed squared amplitudes by $(\lambda-1)q_i$ in these units. Orthonormalization then changes the physical field strengths if implemented literally. A mere change of coordinates does not perform this operation on real waves. The proposal replaces a fixed isometry with active control of a rank-$r$ projector. Multiplying the physical action unit rescales all deposits. No claim of Bell locality or of physical feedback without a controller follows.
