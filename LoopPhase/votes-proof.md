# 29Q · When pair data suffice and when they fail

[Physical picture](votes.md) · [Literature and protocol](votes-protocol.md) · [Independent checks](votes.py)

## 1. Exact binary bound from agreement

Use the [fixed instrument and scoring of 29N](witness-proof.md) on two orthogonal named inputs $+,-$ with equal probabilities. Let $J_\pm(y)$ be the two distributions of the entire compatible report $y\in\{-1,1\}^k$, $k\ge2$. There is **no independence assumption** in this section. Require unconditional four-phase bright minus dark contrast at least $C\in[0,1]$. By the full-table lemma of 29N,

$$
C\le z=\sum_y\sqrt{J_+(y)J_-(y)}.
$$

Equality is attained by retaining the named input i and attaching the register state $\sum_y\sqrt{J_i(y)}|y\rangle$. A further unread dephasing can reduce the contrast to any required nonnegative level. Treating the report as one joint measurement allows correlated errors, unobserved modes and loss.

Let P be success for a uniform random reader. Let A be agreement for a uniform distinct pair of readers. Write $X=k^{-1}\sum_j y_j$, $Q=(J_++J_-)/2$ and $R=(J_+-J_-)/(J_++J_-)$ on its support. Then

$$
d=2P-1=E_Q XR,\qquad M=E_Q X^2=\frac{1+(k-1)(2A-1)}{k},
\qquad z=E_Q\sqrt{1-R^2}.
$$

Consequently $|d|\le\sqrt{M(1-C^2)}$ by Cauchy–Schwarz twice. This continuous relaxation can be loose. The possible absolute vote margins are $x\in\{(k\bmod 2)/k,\ldots,1\}$ in steps of $2/k$. A supplied M outside the convex hull of their squares is impossible.

Take consecutive margins $x_0,x_1$ bracketing $\sqrt M$ with weights $w_0+w_1=1$ giving $\sum w_i x_i^2=M$. At a grid point use just that margin. The exact maximum advantage is

$$
\boxed{d_{\max}=\inf_{\lambda\ge0}\left(\sum_{i=0}^1 w_i\sqrt{x_i^2+\lambda^2}-\lambda C\right).}
$$

**Proof.** For every y,
$XR+\lambda\sqrt{1-R^2}\le\sqrt{X^2+\lambda^2}$.
The straight segments joining the values of $\sqrt{u+\lambda^2}$ on the allowed squared margins form a concave function of u. Jensen bounds its expectation by the interpolated value at M. This is where integer counts enter. No exchangeability has been imposed on the upper bound.

For equality choose a margin $x_i$ with probability $w_i$, either sign with equal probability, uniform within each count. This defines Q, combining the two identical values at zero. For positive $\lambda$ set $R=X/\sqrt{X^2+\lambda^2}$ and $J_\pm=Q(1\pm R)$. Reflection ensures normalization. The resulting overlap $\sum w_i\lambda/\sqrt{x_i^2+\lambda^2}$ increases continuously from the mass at zero to one if any nonzero mass is present. Choose it equal to C. Below that initial mass use $R=\operatorname{sign}X$ with sign zero at zero. At $C=1$ take $R=0$ and send $\lambda$ to infinity. At $M=0$ all advantages vanish. This proves the claim including endpoints.

For $k=2$ the possible absolute margins are zero and one, $M=A$, hence $d_{\max}=\sqrt{A^2-\max(0,C-1+A)^2}$. This agrees with [29N's independent eigenvalue calculation](witness-proof.md). With $M=.37,C=.6$, the maximum success is .685 against about .743 from the continuous relaxation. Full agreement gives the usual two-alternative overlap bound. All expressions concern expected rates with dimensionless scores.

**Separate numerical check.** Sum the full rows into conditional count probabilities $p_l,q_l$ for $l=0,\ldots,k$. Grouping can only increase overlap by Cauchy–Schwarz. Uniformly distributing a count over its strings recovers that overlap exactly. Use variables $t_l$ with $\sum t_l\ge C$ and

$$
\|(p_l-q_l,2t_l)\|_2\le p_l+q_l,\qquad t_l\ge0.
$$

This represents $t_l\le\sqrt{p_lq_l}$. The [solver](votes.py) starts with all counts in both rows, optimizes a linear relaxation and adds separating planes at violated rows. No choice of two margins is imposed. The [comparison](votes-checks.csv) is a numerical check, with feasibility tolerances. The proof above supplies exactness.

## 2. Pairwise conditional independence

Consider two distributions of a joint report at the endpoints u and v of any tested link, with square-root overlap z. Reports may have more than two values. Let $D_j$ be total variation between reader j's two conditional distributions. Choose a sign test $Y_j$ for each reader that is positive on labels at least as likely under u as under v. Its two conditional means differ by $2D_j$. Write $S=\sum_jY_j$, $\bar D=k^{-1}\sum_j D_j$ and $\sigma_i^2=\mathrm{Var}(S\mid i)$.

[Fleming's inequality, explicit version Eq. (26)](votes-protocol.md) gives

$$
2k\bar D\,z \le (\sigma_u+\sigma_v)\sqrt{1-z^2}.
$$

Indeed take the inner product of the two normalized square-root rows with the diagonal operator S inserted. Subtract its mean under each row in turn. The centered vector is orthogonal to its own row, with norm the respective deviation. Only the perpendicular part of the other row contributes, of norm $\sqrt{1-z^2}$. Subtract the two expressions and apply the triangle inequality.

If every pair of reports is independent **given the named input**, the conditional variances add. For reader j the means are $b_j\pm D_j$ for a midpoint $b_j$. Thus

$$
\frac{\sigma_u^2+\sigma_v^2}{2}
=\sum_j(1-b_j^2-D_j^2)\le k(1-\bar D^2).
$$

Combining yields the finite estimate

$$
\boxed{\bar D\le h_k(z)=\sqrt{\frac{1-z^2}{1+(k-1)z^2}}.}
$$

At fixed positive z, $\sqrt k\,h_k(z)\to h(z)=\sqrt{z^{-2}-1}$. For binary guesses $|d|\le\bar D$. The bound uses the conditioning variable specified in the experiment. Unconditional independence is a different condition.

Even without independence, for $z>0$ one has $\bar D\le h(z)\sqrt{(\sigma_u^2+\sigma_v^2)/2}/k$. If the mean absolute off-diagonal conditional covariance of the chosen signs is at most $\epsilon_k$ at each endpoint, the square-root prefactor divided by k is at most $\sqrt{1/k+(1-1/k)\epsilon_k}$. Vanishing $\epsilon_k$ suffices. To use estimated optimal sign tests, control the covariance bound uniformly over choices or use independently calibrated tests with a bound on lost discrimination. A single unvalidated sign choice need not achieve total variation.

## 3. Equality with a prescribed vote margin

Fix an integer m of the parity of k, $\sqrt k\le m\le k$. Use only vote sums $S=\pm m$. Under the positive input choose $S=m$ with probability q, uniform among strings at that sum, and reflect under the negative input. Set

$$
d=\sqrt{\frac{m^2-k}{k(k-1)}},\qquad q=\frac{1+kd/m}{2}.
$$

This lies in $[0,1]$ since $m\le k$. Each sign has conditional mean $\pm d$. Every distinct pair has product expectation $(m^2-k)/(k(k-1))=d^2$ by expanding $S^2$. For two binary variables their means and product expectation determine all four probabilities. Thus all pairs are conditionally independent. Yet the full count is confined to two values. The register overlap is $z=2\sqrt{q(1-q)}$ and $d=h_k(z)$ exactly.

For any required fixed $0<c<1$, round $k/\sqrt{1+(k-1)c^2}$ **down** to the nearest integer of parity k. Eventually it exceeds $\sqrt k$. The resulting overlap is at least c and $\sqrt{k}d\to h(c)$ since the rounding is less than two votes. At $c=1$ use a fair independent report, and at zero report the truth. For small k where rounding fails, zero advantage is always attainable.

A better finite lower bound sometimes follows from §1. At trial advantage d, take $M=(1+(k-1)d^2)/k$. If $d_{\max}(M,C)\ge d$, shrink R by a constant to attain d. This increases overlap and preserves both conditional second moments by reflection. Uniformity within each count then yields the same pairwise independence check as above. [The table](votes-asymptotic.csv) includes a feasible root or endpoint. No assumption of global optimality at each k is needed.

**Eight readers.** For $k=8,m=6$, $d=1/\sqrt2$, $q=1/2+\sqrt2/3$, $A=3/4$ and $z=1/3$. A product of the same eight marginals has overlap $(1-d^2)^4=1/16$. The mixed-input covariance of two signs is $1/2$ for both devices, despite conditional covariance zero. [Direct enumeration](votes-pairs.csv) checks each individual pair and propagates the two coherent signal modes through the full register. Copying one noisy bit reaches overlap $1/\sqrt2$ with agreement one. Unread dephasing of the **signal** in the time basis suppresses all three fringes. Dephasing already separate report registers alone cannot change the unconditional returned signal.

## 4. A graph of arrival times

Use [29P's graph](many-proof.md) of n equiprobable named times with a weighted set of pair probes. **Replace** each product $z_e$ there with the overlap of the entire joint report distributions at that edge, which still bounds $c_e$ from above. The threshold argument for r groups and $\tau$ is unchanged. The forest inequality concerns marginal total variations only. Insert §2 to get, for $r<n$,

$$
\frac rn\le P^*_k\le\frac rn+(1-r/n)h_k(\tau).
$$

The same deterministic groups attain the lower bound. For $r=n$ take perfect reports. Mean and worst-reader optima both tend to $r/n$ under just pairwise conditional independence. The covariance estimate gives the same limit under a vanishing allowance on the specified averages. In the absence of such a restriction, repeated copies of a noisy common answer can violate the limit.

**Leading correction on disjoint pairs.** On a uniformly probed cycle take $n\ge4$, $1\le s=\lceil nC\rceil\le\lfloor n/2\rfloor$ and $\delta=s-nC\in[0,1)$. Define
$H_{\rm pair}(x)=\sqrt{x^{-2}-1}$ and $H_{\rm full}(x)=\sqrt{-2\log x}$. For the two corresponding independence hypotheses the exact limiting coefficient is

$$
\lim_{k\to\infty}\sqrt{k}\left(P^*_k-1+\frac sn\right)
=\frac1n\max_{\substack{0<x_i\le1\\ \sum_{i=1}^s x_i\ge nC}}\ \sum_{i=1}^s H(x_i).
$$

For a lower bound take any feasible vector and use s disjoint neighboring pairs. Within each use §3 for the pairwise case, or the symmetric binary product of [29P](many-proof.md) for the full case. Name all remaining times exactly. The report alphabets of different groups are disjoint, so all other edges have overlap zero. Every observer achieves the same success. For $x_i=1$ use indistinguishable pair members.

For the upper bound write $b_k=h_k$ or $g_k$ from 29P as appropriate. Pick $t_k$ with $b_k(t_k)=1/(s+1)$. It tends to zero. If $s+1$ or more edges have overlap at least $t_k$, their forest bound gives $P\le1-s/n$. Otherwise the largest s overlaps sum to at least $nC-(n-s)t_k$. Each is at least $1-\delta-(n-s)t_k$, eventually bounded away from zero. Apply the forest bound to those s edges. Every subsequential limit of their vectors satisfies the constraints of the maximization. On any compact interval $[\eta,1]$ with $\eta>0$, $\sqrt k\, b_k$ converges uniformly to H by its explicit formula (expand the squared expression for the product and use continuity of the square root). Compactness therefore gives the upper limit stated above. The sum constraint forces each limiting coordinate to be at least $1-\delta>0$, so a maximizer exists. At exact integer thresholds the coefficient is zero. Rates beyond this order need separate analysis.

For the [clock example](votes-clock.csv), $n=8,s=2,C=15/64$. Both coordinates are at least $7/8$, where both H functions are concave. Equal $x_i=15/16$ optimize the sum. The coefficients are .0927961 for pairwise and .0898182 for full independence. For the finite upper column take $t_k=\sqrt{8/(k+8)}$. Once $7/8-6t_k\ge.83$, both top arguments in the second case above lie in the concavity interval of $h_k$. Its second derivative has the sign of $-[1+(k-1)x^2(3x^2-2)]$. Jensen gives $P\le.75+.25h_k(15/16-3t_k)$. Empty cells indicate that this sufficient condition failed. The compact maximization is not a finite-k formula.

## 5. What the test rejects

For a full product of binary reports with arbitrary individual biases and success rates, total variation $D_j$ implies single-reader affinity at most $\sqrt{1-D_j^2}$. Thus

$$
C\le\prod_j\sqrt{1-D_j^2}\le(1-\bar D^2)^{k/2}\le(1-d^2)^{k/2}
$$

by arithmetic-geometric mean and $\bar D\ge|d|$. Here use the actual signed fringe contrast on the left. The bright bit after fair completion has mean $(1+C)/2$ if C denotes that observed contrast. At $k=8$ either $P\le(1+.64)/2=.82$ or the bright rate is at most $[1+(1-.64^2)^4]/2=.5607512754$ rounded up. Both arms must reject their respective null for a product rejection. At least one individual null holds under the product, so size is bounded by the larger size, with no independence between the two test decisions needed. Under the split alternative, power is at least the sum of the two powers minus one. Each arm uses independent trials and its own worst-case bias. See [thresholds](votes-cost.csv) and [negative controls](votes-trials.csv).

This tests a physical product constraint, including asymmetric readers. Interference outside that constraint is compatible with ordinary coherent quantum dynamics. A common hidden state beyond the named input can correlate the readers even if they act separately. Conditioning on that extra state changes the hypothesis.
