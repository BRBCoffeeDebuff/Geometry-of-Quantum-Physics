# How the minimum rule relates to earlier work

Literature check, 26 December 2026. Page references refer to [What can a shortest path explain?](PhaseGeometry.pdf). The comparisons below distinguish an equivalent choice of winner, a theorem about the numerical minimum and an interpretation of that minimum as physical time.

## The closest matches

| Part of the note | Where to look | What the paper establishes |
|---|---|---|
| Minimum-ratio winner, pp. 3–5 | [T. A. Oliynyk, Foundations of Physics (2005)](https://arxiv.org/pdf/quant-ph/0504019), Eq. 4.10 and Propositions 4.2–4.3 | Dividing the inequalities in Eq. 4.10 by the positive state weights gives exactly the minimum-ratio comparison. The geometric volumes reproduce the transition probabilities. |
| Simplex geometry, p. 5 | [D. Aerts and M. Sassoli de Bianchi, uniform fluctuations model](https://arxiv.org/pdf/1401.2647), Eqs. 31–32 | The simplex is partitioned into the same winning regions. Their measurement model uses a breaking membrane. |
| Minimum distribution, pp. 5 and 11 | [U. Kadri, *Fixing quantum measurement outcomes with a future boundary*](https://arxiv.org/abs/2612.10051), December 2026 preprint, §II and supplement S1 | The same normalized minimum has a Beta(1, n−1) law and is independent of the winning label. The paper also addresses time-dependent hazards and the extra scale required for independent exponential thresholds. |
| Time independence, p. 11 | [M. Sassoli de Bianchi, *Quantum probabilities as a race of burning fuses*](https://arxiv.org/abs/2612.07917), December 2026 preprint, §7.3 and §10 | With independent identically distributed lengths, invariance of the full duration distribution forces exponentials. The paper also relates normalized lengths to a uniform point on the simplex and discusses uniqueness from outcome frequencies. |
| Pure pair geometry, p. 8 | [O. Gamel, *Entangled Bloch Spheres*](https://arxiv.org/pdf/1602.01548), §VIII.B, Eq. 77 | The same pure-state correlation singular values follow in Bloch coordinates. With local bias magnitude $r$, the transverse values are $\sqrt{1-r^2}$. |
| Swapping, p. 10 | [P. Rosario, A. F. Ducuara and C. E. Susa](https://arxiv.org/pdf/2307.16524), Result 1, Eq. 11 | A normalized product of real matrices gives the swapped state. The note uses a transpose convention and tests a special family of central measurements. |
| Dimension test, p. 12 | [S. Massar, S. Pironio and D. Pitalúa-García](https://arxiv.org/pdf/1504.05147), Appendix B | Their general positivity argument uses rotations of the same kind. The dimension being tested belongs to the internal state description. |

### How exact is the match?

Write $s_i=g_i^2$, $S=\sum_i s_i$ and $q_i=s_i/S$. For a uniform vector $X$ of positive shares summing to one, the rule selects the smallest $X_i/q_i$. This preserves the winner of the note’s $T=\min_i X_i/s_i$, and its value is $ST$. Thus the beta law applies to $ST$ for $n\ge 2$. The winner is independent of that value.

For any positive $q$, if channel $i$ wins, set $t=X_i/q_i$. The identity

$$
X=tq+\sum_{j\ne i}(X_j-tq_j)e_j
$$

expresses the draw as a convex combination of $q$ and the vertices other than $e_i$. Conversely every point in that smaller simplex satisfies the same minimum comparisons. The two descriptions agree on individual draws, apart from ties of measure zero.

## The constant-moment converse on page 4

I did not locate this exact physical formulation in the papers above. Its mathematical content follows from established probability theory. A useful reference is [Falk and Stupfler, *The Min-characteristic Function* (2021)](https://doi.org/10.1007/s13171-019-00184-1). The application to this model is given below.

Assume $X_i>0$ almost surely, $\sum_i X_i=1$, and a single gain-independent law for $X$. Fix any one $p>0$. Suppose $E[T^p]$ is the same for all positive splits at fixed total squared gain. Homogeneity gives

$$
E[T^p]=C S^{-p}.
$$

1. Fix $s_i=1$ and send all other $s_j$ to zero. The minimum increases to $X_i$, so $C=E[X_i^p]$.
2. Weight the probability measure by $X_i^p/C$ and define $R_j=(X_j/X_i)^p$ for $j\ne i$. Under the weighted measure, denoted by $E_i$, let $s_j=t_j^{-1/p}$ for each competitor. The known moment gives

$$
E_i\left[\min\left(1,\min_{j\ne i}t_j R_j\right)\right]
=\left(1+\sum_{j\ne i}t_j^{-1/p}\right)^{-p}.
$$

3. This transform determines the joint law of the ratios. To see why, replace the cap 1 by $u>0$, which amounts to multiplying the displayed expression with arguments $t_j/u$ by $u$. Its right derivative in $u$ is the probability that every $t_jR_j>u$. Varying the coefficients recovers all joint upper tails.
4. The unit sum recovers $X_i=1/(1+\sum_{j\ne i}R_j^{1/p})$ and the other shares. Weight by $X_i^{-p}$ and renormalize to recover the original law. This gives uniqueness. The uniform simplex law satisfies the premise by direct volume calculation on page 5.

A second route uses [Molchanov, Schmutz and Stucki (2014), Propositions 6–7](https://arxiv.org/pdf/1203.6085). Set $Y_i=X_i^p/C$. The specified moment gives every positively weighted expected minimum of $Y$. Sending unused weights to infinity gives all subset minima because the shares are strictly positive. Inclusion–exclusion gives all weighted expected maxima. The propositions then determine expectations of all nonnegative one-homogeneous functions. In particular, use $h(y)=(\sum_i y_i^{1/p})^p$ and multiply it by arbitrary bounded nonnegative functions of the normalized vector of $p$-th roots. Since $h(Y)=1/C$ is constant, this recovers the law of $X$.

These reductions explain why the converse is best treated as an application. The assumption concerns one moment order across a continuum of possible settings. One observed average at one setting cannot establish it.

## Reading notes

- **Page 9.** The previous decision tree is a historical comparison. The current scripts reproduce the four-channel column. In this construction the conditional directions and gain composition are additional assumptions. An algorithm that receives the desired probabilities as its squared gains can sample them by construction.
- **Page 10.** Normalize a branch by its probability only if the probability is positive. The table in the code labels the bias of zero-probability branches as undefined.
- **Page 11.** The count $n$ is the number of residual modes sharing a fixed energy budget. A dark port can still hold energy. Changing a gain to zero without changing that budget or those modes does not by itself change $n$. The predicted mean is $1/(nS)$ in the fixed-total model.
- **Page 12.** The station weight $w$ must be positive. The dimensional restriction also assumes access to every proper rotation, affine mixing and complete joint information from local measurements.

## What remains open

The note’s geometry supplies candidate couplings for specific experiments. A physical explanation would need a dynamical reason for those couplings, a mechanism for the joint comparison and a calibrated connection between the minimum and an observable. Two rules can select precisely the same outcome while assigning different values to the minimum. Agreement on outcome counts alone cannot establish that a measured time tracks either value.
