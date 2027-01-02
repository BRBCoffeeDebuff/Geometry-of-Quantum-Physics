# Asymptotic cost with a moving saturation threshold

[Reader](brightlimit.md) · [Checks](brightlimit-check.md) · [Literature and protocol](brightlimit-protocol.md)

## Assumptions and result

Take the [56Y experiment](allthresholds-proof.md) with fixed $b>0$, late variance $0<\epsilon<1$, steering fraction $\tau=1-\epsilon$, and exactly Poisson blank and pulse means $b,\lambda$ before displaying $\min(N,K)$. Allow a separate optimal pair design for each $\lambda>b$. Write $C_K$ for its minimum. As $\lambda\to\infty$ along **any** sequence of positive integer caps,

$$
 C_K\ \sim\ \frac{1}{\tau}
 \min\left\{\left(\sqrt{\epsilon\lambda}+\sqrt{K\log K}\right)^2,\
                  \lambda\log\lambda\right\}.
$$

With no cap the second entry applies. For a fixed cap, write $z_K=\Phi^{-1}(\Pr_b(N<K))$. A more accurate expansion is
$$
 C_K=\frac{(\sqrt{2\epsilon\lambda}+z_K)^2}{2\tau}+O(\log\lambda).
$$
The sign of the correction depends on the blank. A growing cap $K\sim c\lambda/\log\lambda$, $c>0$, yields $C_K/\lambda\to(\sqrt\epsilon+\sqrt c)^2/\tau$. A bounded budget per mean count is possible asymptotically precisely for $K=O(\lambda/\log\lambda)$ in this pairwise design problem. The constants concern normalized integrated squared drift, not measured receiver energy.

## Finite bounds

Use $z_j=\Phi^{-1}(\Pr_b(N<j))$, $\delta_j=\Pr_\lambda(N<j)$ and $Q=1-\Phi$. By [56Y](allthresholds-proof.md), a scalar stopping law $P$ can achieve at least the required power at each upper threshold for entropy cost no greater than any feasible design. Write $r$ for its standardized position and let
$$
 r_j(\alpha)=\frac{z_j-\sqrt\epsilon\,\Phi^{-1}(\alpha)}{\sqrt\tau}.
$$
At $r\le r_j(\alpha)$ the conditional miss probability is at least $\alpha$. Its average is at most $\delta_j$. Therefore $P(r>r_j(\alpha))\ge1-\delta_j/\alpha$. For $\delta_j<\alpha<1$, let $p=1-\delta_j/\alpha$ and $h=Q(r_j(\alpha))$. If $p>h$ then by the binary entropy inequality
$$
 C_K\ge D_{\rm bin}(p\|h)\ge p\log(1/h)-\log 2,\qquad j\le K.
$$
The same result holds for an uncapped display using just this event. This bound is useful when the two rates are close to opposite extremes.

Conversely, condition the blank stopping coordinate on $r>r_K(e^{-\lambda})$. Realize this density by the adapted drift theorem. Every raw terminal upper tail through $K$ now has probability at least $1-e^{-\lambda}$, which meets even the first target. The common stochastic reader of 56Y recovers the required histogram exactly. Thus
$$
 C_K\le-\log Q(r_K(e^{-\lambda})).
$$
A second bound, valid also with no cap, is [56W's indicator cost envelope](manymarks-proof.md) divided by $\tau$, as justified in [56Y](allthresholds-proof.md). This is asymptotic to $\lambda\log\lambda/\tau$.

## Matching the rates

Use the elementary Mills expansion $-\log Q(r)=r^2/2+O(\log r)$ at positive infinity. Its inverse gives $-\Phi^{-1}(e^{-a})=\sqrt{2a}+O(\log(a)/\sqrt a)$ for large $a$. By [Poisson quantile bounds](brightlimit-protocol.md) or Stirling's formula, $z_K\sim\sqrt{2K\log K}$ if $K\to\infty$.

* For fixed $K$, $\log\delta_K=-\lambda+(K-1)\log\lambda+O(1)$. Choose $\alpha=\lambda^2\delta_K$ in the lower bound at $j=K$. Then $p=1-\lambda^{-2}$ and the cutoff differs from $(z_K+\sqrt{2\epsilon\lambda})/\sqrt\tau$ by $O(\log\lambda/\sqrt\lambda)$. The upper bound gives the same expansion, proving the stated error.
* For $K\to\infty$ with $K=o(\lambda)$, the last mass in the lower tail and the geometric sum above it give $\log\delta_K=-\lambda+O(K[1+\log(\lambda/K)]+\log\lambda)=-\lambda+o(\lambda)$. Use the same $\alpha$. The two bounds now match to relative error $o(1)$ with the first entry of the minimum. In this regime $K\log K=o(\lambda\log\lambda)$.
* Along a sequence with $K/\lambda\to c\in(0,\infty]$, take $j=\min(K,\lfloor\lambda-\lambda^{3/4}\rfloor)$ and $\alpha=1/2$. Chebyshev gives $\delta_j\le\lambda^{-1/2}$. The lower bound is asymptotically at least $\min(c,1)\lambda\log\lambda/\tau$. Take the smaller of the two upper bounds. For $c=\infty$ the unlimited bound alone suffices.

Every subsequence has a further subsequence in one of these regimes, including bounded caps by selecting a constant subsequence. This proves the equivalent without assuming the cap has a limiting ratio. A suitable single tail therefore suffices to leading order. That statement need not be accurate at moderate brightness, as [56Y](allthresholds.md) demonstrates.

## Two ways the conclusion fails

If $\epsilon=0$, for fixed $K$ the cost is the capped relative entropy and tends to $-\log\Pr_b(N\ge K)$, finite. The fixed positive late fraction is essential.

If absolute **total variation** error $\zeta>0$ is allowed on the pulse while the blank stays exact, choose a fixed $0<\eta<\min(1,\zeta)$. Use as pulse target the mixture of mass $1-\eta$ at $K$ with $\eta$ times the capped blank law. Its distance from the true capped pulse is at most $\eta+\delta_K$, less than $\zeta$ eventually at fixed $K$. Its largest required upper-tail probability is $1-\eta e^{-b}$. Thus the same conditioned construction with cutoff $r_K(\eta e^{-b})$ has a **fixed finite cost**, with one fixed reader and one pulse law for every sufficiently bright input. Exact rare-event matching was doing essential work.
