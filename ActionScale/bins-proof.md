# 33O · A finite-probe bound for any two bounded readings

[Reader explanation](bins.md) · [Prespecified comparison](bins-protocol.md) · [Pulse](onepeak-proof.md) · [One-record geometry](retain-proof.md)

## No detector slope model

Use the coherent family $|\theta b\rangle$ on the unit single-peak mode of 33N. Keep the source fixed except for the scalar amplitude. The experiment must use a common causal one-copy instrument for all preparations. As in 33L require operational causality on arbitrary coherent displacements at both deadlines. Any independent private system and quantum memory are allowed. Denote the two fixed, real, bounded functions of the retained records by $Y_1,Y_2$. The second may use both readings. Let $\mu_i(\theta)=\mathbb E_\theta Y_i$, $s_i^2=\mathbb E_0 Y_i^2$, $|Y_i|\le B$.

For $a_1=1/\sqrt2,a_2=1$, normalized past directions $g_i=P_i b/a_i$ and $c=|(Jg_1,g_2)|=(4\log2-1)/(\sqrt2\pi)$, define
$$
W=\sum_i\left(\frac{\mu_i'(0)}{a_i}-s_i^2\right).
$$
Then
$$
W\le 1+\sqrt{1-c^2}.
$$
The rule even permits a zero-probability outcome at the reference. It uses second moments about zero. Subtracting arbitrary fitted sample means or scaling scores after observing the data is outside this design.

**Proof.** Dilate the joint record to commuting multiplication operators as in [33L](retain-proof.md). Let $\Psi$ be the embedded vacuum. For $s_i>0$ take unit vectors $v_i=Y_i\Psi/s_i$. Their complex inner product is real. The derivative of any bounded statistic at the vacuum in direction $h$ is twice its real matrix element between vacuum and one-particle vector $h$. This follows by differentiating the coherent ket, independent of differentiability of the detector response as a function of its classical output. Smooth future displacements have zero such derivative by causality. Density removes the future part of $b$ from each matrix element. Hence $\mu_i'(0)=2a_i s_i(g_i,v_i)$ with the embedding understood.

Put $r_i=|(g_i,v_i)|$ and reverse a vector's sign if needed. The same angle proof as 33L gives $\arccos r_1+\arccos r_2\ge\arcsin c$. For angles in $[0,\pi/2]$ the maximum sum of squared cosines occurs at equality of the constraint, and there it is at most $1+\cos(\arcsin c)$ by the cosine addition formula. Completing the square gives $2s_i r_i-s_i^2\le r_i^2$. If $s_i=0$, the derivative vanishes and the other contribution is at most one. This proves the claim with no division by bin probabilities. In particular, no classical Fisher regularity or distributional form is needed.

## Eliminate the derivatives

Let $h=1/8$. For $m=1,\ldots,4$ use the $2m$ nonzero probes $x_j=jh$ at $1\le|j|\le m$ plus vacuum. Use the central interpolation weights
$$
w_j=\frac{(-1)^{|j|+1}}{jh}\,
\frac{\binom{2m}{m+|j|}}{\binom{2m}{m}}.
$$
They are the derivatives at zero of the Lagrange polynomials on the symmetric grid including zero. The center coefficient is zero. Replace each derivative in $W$ by $\sum_j w_j\mu_i(x_j)$ to obtain $W_m$.

A full-wave bound suffices for both derivatives. Write $\rho(x)=|xb\rangle\langle xb|=e^{xG}\rho(0)e^{-xG}$ with $G=a^\dagger(b)-a(b)$. Its $n$th derivative is unitarily equivalent to the $n$-fold commutator of $G$ with $\rho(0)$. Expanding this into outer products and using the vacuum moments of the unit quadrature $iG$ yields
$$
\|\rho^{(n)}(x)\|_1\le M_n=\sum_{\ell=0}^n\binom{n}{\ell}
\sqrt{\frac{(2\ell)!}{2^\ell\ell!}}\,
\sqrt{\frac{(2n-2\ell)!}{2^{n-\ell}(n-\ell)!}} .
$$
The vacuum is in the domain of every required power. The Gaussian moment here is a statement about the **prepared quantum state**, not the apparatus output. An expectation of a bounded statistic is a trace against a Hermitian operator of norm at most $B$, so $|\mu_i^{(n)}|\le B M_n$.

For $n=2m+1$, interpolate through the $2m+1$ points. To bound the derivative error at zero, subtract from the interpolation residual a multiple of $\prod_{j=-m}^m(x-jh)$ chosen so the new residual also has zero derivative there. Rolle's theorem counting the double zero gives the usual remainder with factor $(m! h^m)^2/n!$. Thus
$$
\boxed{ W_m\le U_m=1+\sqrt{1-c^2}+
B(1+\sqrt2)\,\frac{(m!h^m)^2 M_{2m+1}}{(2m+1)!}. }
$$
For the primary design $m=4$, $B=3$, the correction is .000156870. The measured statistic uses nine preparations and two finite histograms per preparation. The proof does not assume smooth empirical frequencies or reconstruct the entire instrument. An amplitude-dependent change of apparatus outside the modeled coherent interaction would break it.

### Check without a derivative series

The exact worst one-observable interpolation error for unit bound on the complete mode is the trace norm of
$$
R=\sum_jw_j|x_j b\rangle\langle x_j b|-
|1_b\rangle\langle0|-|0\rangle\langle1_b| .
$$
One check diagonalizes the small matrix $\sqrt K C\sqrt K$ up to unitary equivalence, where $K$ is the Gram matrix of the probe kets, vacuum and $|1_b\rangle$, and $C$ is the signed coefficient matrix in this expansion. A second check truncates the Fock expansion at $K_0$ levels. The trace norm omitted is at most
$$
2\sum_j |w_j|\sqrt{\frac{e^{-x_j^2} x_j^{2K_0}}{K_0!\,[1-x_j^2/(K_0+1)]}} .
$$
This follows by splitting each projector difference into two rank-one terms and summing a geometric bound on the Poisson tail. See [grid](bins-grid.csv). At order eight the small Gram problem is nearly singular, with a minimum numerical eigenvalue around $4\times10^{-18}$. Its result .000018309 differs by about $2\times10^{-8}$ from the stable 24-level result .000018328. Both are below the analytic .000021659. The quoted decision uses the analytic bound. The finite matrix comparison controls truncation in exact arithmetic, without directed floating-point rounding.

## Predicted frequencies

Under the specified classical undisturbed Gaussian model of [33N](onepeak-proof.md) take the finite meter responses $R_1=.995808740164$ and $R_2=.997030543748$. Each marginal has unit variance and mean $2a_iR_i x$. Assign the nearest grid score from $-3$ to 3 in steps of .25, keeping all tails. For adjacent cut points $l,u$ the probability is
$\Phi(u-2a_iR_i x)-\Phi(l-2a_iR_i x)$.
The extremes extend to infinity. Ties are assigned to the upper score. The formulas also cover the coarser half-step test and a sign scored $\pm\sqrt{2/\pi}$. These are predictions only for the specified classical model. The quantum ceiling applies to any fixed assignment with the given bound, including all missed and saturated outputs assigned a fixed score in advance.

The sign comparison fails. Its limiting Gaussian score factor at the origin comes from $2\Phi'(0)=\sqrt{2/\pi}$, consistent with the [one-bit precedent](bins-protocol.md). For the primary grid the [classical histograms](bins-distributions.csv) imply $W_4=1.9745133$ versus $U_4=1.9171197$. With the two parts in different channels $c=0$, the underlying ceiling is 2 and the individual full-response model fits. Erasing the late score by assigning zero leaves one term. An on/off whole-mode number test has sign-even probabilities, so the central contrasts vanish despite its occupied outcome having zero vacuum probability. This last check is arithmetic only, since a global counter is generally unavailable at the early deadline.

## Independent-launch guarantee

On each nonzero probe one launch contributes $w_j(Y_1/a_1+Y_2/a_2)$ to its preparation mean, with range width at most $L_j=2B(1+\sqrt2)|w_j|$. A vacuum launch contributes $-Y_1^2-Y_2^2$ with width at most $L_0=2B^2$. Add the per-preparation means to obtain $\widehat W_m$. Within-record dependence is unrestricted. For independent launches the one-sided Hoeffding bound for an error at least $t$ in either prespecified direction is
$$
\exp\left[-2t^2/\sum_j (L_j^2/N_j)\right].
$$
The width-proportional allocation minimizes this denominator in the continuous relaxation by Cauchy–Schwarz. Use the midpoint $H=(U_m+W_{\rm class})/2$ and allow a total .005 systematic shift in the final statistic under each model. Put $t=(W_{\rm class}-U_m)/2-.005$. For positive $t$ use
$$
N=\left\lceil\frac{\log 100}{2}
\left(\frac{\sum_j L_j}{.99\,t}\right)^2\right\rceil,\quad
N_j=\left\lceil\frac{N L_j}{\sum_j L_j}\right\rceil .
$$
The one percent reserve avoids equality at the decision boundary. The [primary allocation](bins-test.csv) totals 281,564,133 launches, with .02346 statistical allowance. Reject the specified causal quantum preparation and record model if $\widehat W_4>H$, and reject the specified classical joint record if $\widehat W_4<H$. Each direction has risk at most 1% under its own hypothesis. Equality is inconclusive. Both hypotheses may fail. This rule does not identify which unmodeled mechanism is operating.

The other eleven combinations of step and order are design calculations. A future selection or simultaneous test needs its own error accounting. A zero in the required column means this bound gives no separation. The original 630,356 launches allow about .496 statistical error on the primary comparison under this proof, far larger than the gap. These are sufficient counts using only ranges. No lower bound or optimality of this count is claimed. The systematic allowance must cover preparation error multiplied by the **absolute** probe weights, as well as drift and outcome mapping. Achieving that allowance has not been demonstrated.
