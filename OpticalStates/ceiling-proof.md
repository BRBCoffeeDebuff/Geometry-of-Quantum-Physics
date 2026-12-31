# 38M · Best conditional occupation with an unrestricted signal law

[Explanation](ceiling.md) · [Screen](ceiling-protocol.md) · [Cost](ceiling-cost.md) · [Checks](ceiling-check.md)

## 1. A necessary change in a single histogram

Specify one outgoing complex mode. In oscillator units let $X=a+a^\dagger$ have vacuum law $d\gamma=\varphi(x)dx$ with $\varphi(x)=e^{-x^2/2}/\sqrt{2\pi}$. A one-excitation state has law $x^2d\gamma$. Suppose a binary record on this vacuum input gives a signal at rate $0<p<1$. The pair of subnormalized mode states can be arbitrary, including mixtures and partial traces over inaccessible degrees of freedom. Total variation below is the supremum over measurable sets, or half the integral of the absolute density difference.

If every signal accompanies exactly one excitation, the unconditional law $\mu$ satisfies $\mu\ge p x^2\gamma$ as measures. Therefore
$$
\mathrm{TV}(\mu,\gamma)\ \ge\ \delta_*=\int(px^2-1)_+d\gamma>0. \tag{1}
$$
The witnessing set is $|x|>1/\sqrt p$. The bound is sharp. Take the signal state $|1\rangle$ and choose any blank density of mass $1-p$ dominated by $(1-px^2)_+d\gamma$. This is possible because the available mass is $1-p+\delta_*$. Its positive square root gives a pure blank wave. For finite occupation one can choose a smooth cutoff strictly inside the allowed region and rescale downward to recover the mass, since the slack is positive. This construction prepares states conditioned on a classical flag. It requires a preparation mechanism.

At quadrature efficiency $0<\eta\le1$ modeled by independent vacuum mixing, the one-excitation law becomes $(1-\eta+\eta x^2)d\gamma$ and vacuum stays vacuum. Thus the witness threshold and tail probabilities per launch are
$$
t_\eta=\sqrt{1+(1/p-1)/\eta},\qquad
Q(t_\eta)\quad\text{versus at least}\quad
p[Q(t_\eta)+2\eta t_\eta\varphi(t_\eta)],\quad Q(t)=\Pr_\gamma(|X|>t).
$$
This uses the two-sided second-moment tail $Q(t)+2t\varphi(t)$ by integration by parts. The bound after loss is necessary. We do not assume that all post-loss blank densities are realizable. As $\eta$ tends to zero the test loses power.

## 2. Sharp fraction allowing a histogram error

Let $F$ be the conditional probability of seeing exactly one in a number measurement on signals. With allowed variation $\delta$, maximize $F$ over joint output states. A spectral probability density in the signal branch can be written $r(x)d\gamma$, $\int r\,d\gamma=p$. By [38L's overlap argument](payment-proof.md) applied to a purification of this state,
$$
\sqrt{pF}\le\int |x|\sqrt r\,d\gamma .
$$
Equality is attained by the real wave $\operatorname{sgn}(x)\sqrt{r(x)\varphi(x)}$. Any other modes are irrelevant to this maximum. This uses no commutation premise. A number measurement and the quadrature histogram can be taken on separate ensembles.

A blank density completing this signal density within total variation $\delta$ exists exactly when
$$
\int(r-1)_+d\gamma\le\delta.
$$
Necessity follows from positivity, as in (1). For sufficiency add a density proportional to $(1-r)_+$ of mass $1-p$. The proportionality factor is at most one and the excess remains unchanged. Arbitrary states for this one preparation can be supplied by a replacement channel. When $\delta=0$ the following optimum can also be implemented abstractly by quadrature multipliers as in 38L.

For $\delta\ge\delta_*$ the maximum is one. For $0\le\delta\le\delta_*$ choose $a\le b$ by
$$
\int\min(x^2/a^2,1)d\gamma=p-\delta,\qquad
\int(x^2/b^2-1)_+d\gamma=\delta. \tag{2}
$$
The second choice is $b=\infty$ for zero slack. Both functions decrease strictly on the finite positive axis. At $\delta_*$ both thresholds are $1/\sqrt p$, as follows by splitting $p x^2$ at one. Thus $a\le b$ throughout. The formulas on the left are respectively
$$
\frac{1-Q(a)-2a\varphi(a)}{a^2}+Q(a),\qquad
\frac{Q(b)+2b\varphi(b)}{b^2}-Q(b).
$$

Write $t=|x|$. The optimal amplitude and probability are
$$
y_*(t)=\sqrt{r_*}=
\begin{cases}
t/a & t<a,\\
1 & a\le t\le b,\\
t/b & t>b ,
\end{cases}
\qquad
\boxed{F_*(p,\delta)=\frac1p\left(\frac{1-Q(a)}a+\frac{Q(b)}b\right)^2.} \tag{3}
$$
To prove optimality for finite $b$, maximize pointwise over $r\ge0$ the concave function
$$
t\sqrt r-\frac a2 r-\frac{b-a}{2}(r-1)_+ .
$$
The two possible tangent solutions and the intervening corner give (3). The chosen density saturates both integral constraints by (2), so integrating proves the bound with uniqueness of the density almost everywhere. At $\delta=0$ constrain $r\le1$ directly and keep the first multiplier only. Integrate $t y_*$ using the Gaussian first and second tail moments for the displayed value. This is a scalar specialization of [established capped filtering and excess-mass principles](ceiling-protocol.md). Uniqueness of the density does not mean uniqueness of a physical detector.

For $p=1-1/\sqrt2$ the zero-slack solution has $a=1.703209899\ldots$, $F_*=.977777962\ldots$ and $\delta_*=.032620904\ldots$. This improves on the [fixed-calibration ceiling](payment-proof.md) by changing the calibration. At zero slack, $F_*$ tends to one as $p$ tends to zero and to $2/\pi$ as $p$ tends to one. For the first limit $a\to\infty$ and $pa^2\to1$ by dominated convergence. For the second $a\to0$ and $(1-Q(a))/a\to2\varphi(0)$. At $p=0$ no conditional fraction exists. At $p=1$ the zero-slack optimizer has a sign jump at zero, also of infinite mean occupation.

**Scope.** If the signal is only required to put one excitation somewhere among many modes, placing it in an untested mode leaves the specified histogram unchanged. The hypothesis concerns a specified matched output. Also, an exact histogram on vacuum is weaker than a nondemolition device on all incident states. Equal first and second moments alone do not supply the tail cap.
