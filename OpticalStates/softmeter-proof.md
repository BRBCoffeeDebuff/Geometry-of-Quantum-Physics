# Minimum error at a fixed displacement and meter resolution

[Reader guide](softmeter.md) · [Prior work](softmeter-protocol.md) · [Numerical checks](softmeter-check.md)

Take the [47P oscillator](wavecall-proof.md), initial excitation at most $n$, $B=1+2n$, $a=d/2>0$. Fair signs shift position by $\pm a$. Add independent normal error with standard deviation $\sigma>0$ in position units. Decide plus on positive readings. Conditioning on the initial position $x$ gives the loss

$$
W(x)=[\Phi((x-a)/\sigma)+\Phi((-x-a)/\sigma)]/2.
$$

Here $\Phi$ is the standard normal CDF. This is even, bounded and strictly increasing with $|x|$. The seed-independent lower bound $W(0)$ would require knowing the initial position exactly.

## Theorem

For $0<n<\infty$ the unique optimal density operator is the ground ray of

$$
K_k=H+kW(Q),\qquad H=-\partial_x^2+x^2,
$$

with the unique $k>0$ giving $\langle H\rangle=B$. Writing $E(k)=\lambda_1(K_k)$, the risk equals $(E(k)-B)/k$. It is strictly better than any Gaussian seed or the confined seed when feasible. Zero threshold is optimal even if one can change the **single** threshold along with the seed. For this optimized seed all decision rules are covered. Simultaneously changing the seed and allowing disconnected decision sets needs a separate argument.

**Proof.** The potential is confining with bounded perturbation, giving compact resolvent and an isolated simple strictly positive ground wave. Bounded perturbation and simplicity give analytic dependence locally. By differentiating the normalized equation,

$$
E'=\langle W\rangle,\quad
E''=-2\langle v,(K_k-E)_{\perp}^{-1}v\rangle<0,\qquad
v=(W-E')u_k.
$$

Strictness follows since $W$ is nonconstant on the positive wave. Thus $E-kE'=\langle H\rangle$ increases strictly for $k>0$ and starts at 1. Localized smooth trials at zero show $E/k\to W(0)$, so $\langle W\rangle\to W(0)$. Bounded $\langle H\rangle$ would give a strongly convergent subsequence by the oscillator spectral tail bound. Its limit would have all mass at zero, impossible in $L^2$. This proves existence and uniqueness of the multiplier.

Any density operator obeys $B+k\operatorname{Tr}(\rho W)\ge E(k)$ at the budget. Equality uses the full budget and requires ground support. This also rules out gains by randomizing seeds at fixed average energy. A positive Gaussian cannot solve the equation since its second derivative divided by itself is quadratic while $kW$ is bounded and nonconstant. A confined wave vanishes on open sets. At $n=0$ only vacuum is affordable.

**Readout.** Any threshold $z$ replaces $W(x)$ by $W(x-z)$. Rearrange the absolute wave symmetrically about zero as in [47P](wavecall-proof.md). Kinetic and position energy weakly decrease. Integrating superlevel sets against the centered decreasing function $1/2-W$ shows that the penalty with centered threshold cannot increase. Apply to each pure component and average. The same dual bound then applies even to labels selecting different thresholds. Uniqueness implies the centered optimizer is even decreasing. Its convolution with Gaussian noise is even decreasing by the interval superlevel representation. Of the two shifted densities the plus one is larger on the positive side, proving Bayes optimality for that wave. A similar rearrangement argument covers any unimodal post-noise density for which the shifted likelihoods cross only once. A multimodal law need not have this property.

**Limit of a perfect reader.** As $\sigma\downarrow0$, $W$ tends almost everywhere to $\tfrac12{\bf1}_{|x|>a}$. Convergence of risks is uniform over bounded-energy seeds. Indeed $\|u\|_\infty^2\le 2\|u\|_2\|u'\|_2$ bounds even a mixture density by $2\sqrt B$, while convolution of the interval indicator with a narrow normal changes its $L^1$ norm of the difference by at most $2\sigma\sqrt{2/\pi}$. Below the [box budget](wavecall-proof.md) the same ground argument works at zero blur. There $\langle H\rangle$ rises to $\lambda(d)$ since the ground energy is bounded above by the confined trial and compactness forces every limiting wave to vanish outside the interval. At or above this budget zero error is attainable. At equality every limiting positive minimizer is the box ground wave by compactness and uniqueness. At positive blur no finite budget attains zero error.
