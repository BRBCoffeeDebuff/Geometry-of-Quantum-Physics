# Orthogonal translations at minimum oscillator energy

[Guide](foldedruler.md) · [Prior work](foldedruler-protocol.md) · [Checks](foldedruler-check.md)

Assume a single oscillator as in [47S](alltotals-proof.md), a pure translation $e^{-iqP}$ and no loss. Require perfect naming of every additive total with one fixed seed, but permit **any** measurement on the final oscillator and an optional untouched partner. The cost is excitation **before** translation, measured only on the oscillator. By 47S the difference group must be $d\mathbb Z$, $d>0$. Each nonzero multiple occurs as a difference between allowed totals.

## 1 · Fold momentum onto a circle

Put $L=2\pi/d$. In the momentum representation set $\mathcal H=-\partial_p^2+p^2$ and define the fold $\mathcal P f(t)=\sum_{j\in\mathbb Z}f(t+jL)$ on one period. The exact minimum is

$$
n_{\rm coh}(d)=\tfrac12(\Lambda-1),\qquad
\Lambda=\min_{\mathcal P|u|^2=1/L}\int_{\mathbb R}(|u'|^2+p^2|u|^2)\,dp .
$$

To see this, purify the ready state, allowing even the extra purifying system to be read. Perfect discrimination forces orthogonality of distinct translated vectors. Indeed their respective effects must act as identity on one and zero on the other. For the momentum vector $\Psi(p)$ with values in the partner space the overlaps are the Fourier coefficients at $md$ of $\|\Psi\|^2$. Their vanishing for all nonzero integers is equivalent to a uniform fold by uniqueness of Fourier coefficients. This is the classical root-Nyquist condition.

Set $u=\|\Psi\|$. Its weak derivative has magnitude at most $\|\Psi'\|$ a.e. by the norm inequality. Its scalar energy cannot be larger. Conversely a scalar feasible wave is normalized and has orthonormal translates. Measure their projections, adding the unused orthogonal complement as an extra effect. Hence even an arbitrary partner cannot lower the price.

## 2 · Characterization and uniqueness

The constraint is feasible by [the box construction](wavecall-proof.md). Bounded oscillator form implies compactness in $L^2$ by local compactness and the quadratic tail. Squared moduli converge in $L^1$, and folding contracts that norm. Lower semicontinuity gives a minimizer, chosen real nonnegative by absolute value.

The minimizer is a positive ground wave solving

$$
\mathcal H u=A(p)u,\qquad A=L\mathcal P(|u'|^2+p^2u^2).
$$

In particular $A$ is periodic and integrable over one period. Here is a direct way of taking the infinitely many constraints into account. For real compactly supported smooth $v$ replace $u+\epsilon v$ by

$$
\frac{u+\epsilon v}{\sqrt{L\mathcal P[(u+\epsilon v)^2]}} .
$$

On the circle the denominator stays positive and the reciprocal is differentiable in $\epsilon$ in $H^1$, using the finite sums involving $v$ and the one-dimensional algebra property. Such periodic multipliers act continuously on the oscillator form domain of this wave. In the derivative term, the integral of $u^2$ times a periodic squared derivative is just its period average. The first variation is $v-Lu\mathcal P(uv)$. The cross term with the derivative of the multiplier vanishes since $\mathcal P(uu')=0$ distributionally by differentiation of the constant fold. This gives the equation in the weak sense by testing against $v$.

Local integrability of the coefficient implies a locally absolutely continuous first derivative. A zero would have zero slope by nonnegativity and force the solution to vanish by uniqueness of the integral ODE. Thus $u>0$. For compactly supported smooth $v$, integration by parts gives

$$
\langle v,(\mathcal H-A)v\rangle=\int u^2 |(v/u)'|^2\,dp\ge0 .
$$

The periodic $L^1$ potential is infinitesimally form bounded by applying the interval sup norm bound on each period and summing. Extend the inequality by density. Equality forces constant ratio on every compact interval by local convergence. Every feasible wave has the same expectation of $A$, its period average $\Lambda$. Hence the scalar minimizer is unique up to global phase and even by reflection. An equivalent exact spectral dual is

$$
\Lambda=\sup_{V}\lambda_1(\mathcal H+V)
$$

over real period-$L$ integrable $V$ of zero mean. The easy direction follows by testing a feasible wave, and equality uses $V=\Lambda-A$. Smooth trigonometric polynomials suffice for the supremum by $L^1$ approximation and the same form estimate. No claim that orthogonalizing an arbitrary trial pulse gives the optimum.

## 3 · Strict advantage and limits

* At every finite $d$, $\Lambda>1$ since the oscillator vacuum has nonzero translated overlap. The coherent price is **strictly below** the ideal position price. Otherwise the Fourier transform of the centered [box ground wave](wavecall-proof.md) would minimize. This real even transform changes sign. Integrating by parts twice gives a nonzero multiple of $\cos(pd/2)/p^2$ plus $o(p^{-2})$, since the wave vanishes at both walls with nonzero opposite slopes and its interior second derivative is integrable. That contradicts strict positivity up to global phase.
* As $d\to\infty$ the position upper bound tends to zero excitation. As $d\downarrow0$, folding gives $\langle P^2\rangle\ge L^2/12$ by putting each residue at its nearest representative. The abrupt uniform band would cost infinite derivative energy. Make an even pulse of height $1/\sqrt L$ up to $L/2-\delta$, then use $L^{-1/2}\cos(\pi(s+\delta)/(4\delta))$ for $s=|p|-L/2$ in $[-\delta,\delta]$ and zero beyond. The two overlapping squared edges sum to $1/L$. The derivative cost is $\pi^2/(8L\delta)$. The extra momentum cost is at most $2\delta^2$ because swapping a mass at distance $s$ to its outer representative adds $2Ls$ per unit mass with density at most $1/L$ on each side. Choose $\delta=L^{-1/3}$ for large $L$. Thus $\Lambda=L^2/12+O(L^{-2/3})$. The position price has leading oscillator form $\pi^2/d^2$ by the box and cosine bounds. The ratio of coherent to position excitation tends to **one third**.

The ideal projections, driving work, control timing and cost of retaining a result are excluded. Orthogonal records in Hilbert space remain a statement about distinguishability, without a mechanism selecting one of them.
