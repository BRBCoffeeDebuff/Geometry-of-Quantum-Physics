# 34X · Why the same diffusion cannot preserve ordinary interference

[Start with the two mixtures](diffusion.md) · [Sources and frozen test](diffusion-protocol.md)

## What grouping fixes

For every finite list of shares $p_i\ge0$ of sum one take a time-homogeneous diffusion in the simplex with continuous drift $b$ and instantaneous covariance $a$. No auxiliary clock, distinguishable species or unobserved initial variables affect the transition law. Empty types remain absent. Equivariance under **every** surjective labeling is required at equal physical times. In particular a relabeling makes equal shares exchangeable. These assumptions concern an ideal family of experiments, including arbitrarily fine resolutions.

At a uniform subdivision into $n$ equal parts the drift is zero by symmetry and conservation. All variances are equal, all distinct covariances equal, and the rows sum to zero. Thus $a=\gamma_n(\mathrm{diag}(p)-pp^\top)$ with $\gamma_n\ge0$. Sum these increments over any groups. The result has the same form with the grouped probabilities and unchanged coefficient. Refining any two uniform subdivisions of sizes at least two to a common multiple fixes the same $\gamma$ on both. Rational shares, then continuity, give

$$
 b_i=0,\qquad a_{ij}=\gamma p_i(\delta_{ij}-p_j).
$$

The covariance result is [prior work](diffusion-protocol.md). Permutations alone allow the factor $1+\sum_i p_i^2$ multiplying this covariance, or selection drift proportional to $p_i(p_i-\sum_j p_j^2)$. Neither survives general grouping. At $\gamma=0$ nothing happens. The inverse on tangent directions in the interior has the Fisher line element up to scale, $\sum_i dp_i^2/p_i=4\sum_i(d\sqrt{p_i})^2$. The Itô drift in share coordinates matters. Ordinary isotropic Brownian motion on a round sphere of amplitudes would move an empty share away from zero.

For $\gamma>0$ write $t=\gamma t_{\rm lab}$. The shares are dimensionless, so $\gamma$ is an inverse time. A realization with independent Brownian increments is

$$
 dP_i=\sqrt{P_i}\,dW_i-P_i\sum_j\sqrt{P_j}\,dW_j .
$$

The sum of increments vanishes and multiplying out gives the displayed covariance in scaled time. This is neutral Wright–Fisher diffusion. One existence construction uses counts of $N$ tokens. For each ordered pair of distinct types transfer one token from $j$ to $i$ at rate $n_i n_j/2$. The shares are bounded martingales with precisely this bracket and jump size at most $\sqrt2/N$. Bounded bracket gives a uniform second-moment bound on increments after stopping times, hence tightness on bounded intervals by the stopping-time criterion. Jumps vanish. Taylor expansion on polynomials gives the indicated generator in any limit, since the remainder is $O(1/N)$ uniformly. The generator maps each space of polynomials of bounded degree into itself. Their conditional moments solve a finite linear system with unique solution. Polynomial density on the compact simplex then fixes the transition laws and by iteration the path law. Nonnegative martingale coordinates stay zero after hitting zero. The lattice construction also respects grouping directly.

## Terminal probabilities and duration

Use $L=\frac12\sum_{ij} p_i(\delta_{ij}-p_j)\partial_i\partial_j$. For the first vertex time $\tau$ define

$$
 H(p)=-2\sum_i(1-p_i)\log(1-p_i),\qquad 0\log0=0.
$$

Each summand has second derivative $-2/(1-p_i)$ below one. Thus $LH=-\sum_i p_i=-1$ on every nonterminal face. Stop first at $\max P_i\ge1-\epsilon$ or time $s$, whichever comes first. The expected elapsed time plus the expected remaining $H$ is $H(p)$. Continuity of paths lets the stopping times increase to $\tau\wedge s$. Nonnegativity gives $\mathbb E\tau\le H(p)$ by letting $s$ increase. Hence absorption occurs almost surely, and boundedness and continuity of $H$ now give equality. Bounded martingale stopping yields $\Pr(P_\tau=e_i)=p_i$. In the binary case $L[x(1-x)]=-x(1-x)$, so its expectation is exactly $e^{-t}x(1-x)$. These identities concern a stochastic path and its terminal value. They supply no mechanism for converting an action into a fixed packet or preserving a mark.

## A phase-independent obstruction

Allow the post-interruption state on two paths to be any positive trace-one matrix with the actual instantaneous shares on the diagonal. It may depend on the full history. Its mean off-diagonal element $z_t$ obeys

$$
 |z_t|\le f_t(x):=\mathbb E_x\sqrt{P_t(1-P_t)}
 \le \tfrac12\Pr_x(\tau>t)\le H(x,1-x)/(2t).
$$

For each fixed $t>0$ this is $O(x\log(1/x))=o(\sqrt{x(1-x)})$ as $x\downarrow0$. A map respecting all equivalent input ensembles is affine on the Bloch ball, by preparing convex mixtures. At both poles the output coherence is zero. Thus neither a constant nor the population imbalance can contribute. Only a real-linear function of the two quadratures of input coherence remains. Send pure waves of arbitrarily small first share, first in one phase and then in quadrature. The bound forces that linear function to vanish on both axes.

**Every such affine evolution must erase all coherence at every positive time.** This contradicts continuity of the averaged state from the identity at time zero for a coherent input. An instantaneous complete dephasing evades the continuity premise. An unmeasured apparatus share need never be the diagonal of the state returned for interference. A controller informed of the preparation is another different experiment. No result concerns general hidden-variable theories.

## Fixed phases and comparison

Write $h(x)=\sqrt{x(1-x)}$. If phases stay aligned, recombination reads $1/2+f_t(x)$. In mixture A symmetry leaves the same answer. In B it gives $1/2+2h(x)f_t(1/2)$. At time zero both have diagonal $(1/2,1/2)$ and real off-diagonal $h(x)$. For any fixed quantum operation followed by a measurement, or any linear map on coherent classical amplitudes followed by a quadratic mean, the result depends only on this common matrix. Fixed-phase diffusion instead has $Lh=-1/(8h)$ in the interior. The initial fractional decay depends sharply on imbalance.

As a control use $dP=2P(1-P)dW$ with phases fixed. Now $Lh=-h/2$ and the coherence decays as $e^{-t/2}$, matching the original balanced initial slope at every input. The log odds have bounded drift $2(2P-1)$ and constant noise coefficient 2, so starting in the interior one never reaches a pole in finite time. It is impossible to extend that variance law consistently to all resolutions. At $x=1/2$ it requires $\gamma=1$ while $x=1/4$ requires $\gamma=3/4$ in the grouping formula. Ordinary continuous monitoring can retain linear averages by using information about which distinction is being monitored.

## Independent calculations

[Solver](diffusion.py) · [Plot code](diffusion_plot.py) · [Matched averages](diffusion-data.csv) · [Visibility](diffusion-curve.csv) · [Refinement](diffusion-grid.csv) · [Absorption](diffusion-vertices.csv)

* For endpoint-zero observables use $h^2 P_\ell^{(1,1)}(2x-1)$ in the backward equation. Substitution of the Jacobi equation gives eigenvalue $-(\ell+1)(\ell+2)/2$. With measure $dx/h^2$ the squared norm is $(\ell+1)/[(2\ell+3)(\ell+2)]$. For observable $h^{2a}$ the projection numerator is $\int_0^1 h^{2a}P_\ell^{(1,1)}(2x-1)dx$. Gauss–Jacobi quadrature with the corresponding weight integrates the residual polynomial exactly in exact arithmetic. Use 72 modes. For survival ($a=0$) take endpoint values zero. This expansion at positive time follows also by approximating the interior indicator from below by continuous functions vanishing near the endpoints. The projections are dominated by the polynomial maximum growing at most linearly in degree and the exponential series converges absolutely. Time zero is evaluated directly.
* Separately diagonalize the transient tridiagonal generator of the token chain. From site $i$ both hop rates are $i(N-i)/2$. Symmetrize by the square root of this diagonal factor without the half. Retain the 72 slowest modes. The omitted eigenvalues are bounded away from zero by $73\cdot74/2$ when present, as follows by applying the generator to monomials in order of degree. At $t\ge.05$ their exponential is negligible even with the finite diagonal rescaling. The primary contrast moves from .08357328 at $N=100$ to .08326022 at $N=6400$, within $8\times10^{-7}$ of .08325946 from the continuum. Survival convergence is slower, with maximum discrepancy .000179 at $t=.25$ on the last four-input grid. These are convergence checks, not statistical error bars.
* Independently solve the untruncated three-type finite generator including edges by sparse linear systems. At $(.7,.2,.1)$ all the winner weights agree to $10^{-10}$. Mean absorption time moves from 1.17516 to 1.26284 as $N$ goes from 10 to 160, approaching 1.26906. No random seed or sampling was used.
* The [design](diffusion-test.csv) uses only the fixed $x=.05,t=.25$ difference $\Delta$. For two independent groups of $n$ readings in $[0,1]$, Hoeffding gives directional tail $\exp(-nu^2)$ for their mean difference. With $u=\Delta/2-.003$ take $n=\lceil\log(100)/u^2\rceil$. The figure connects discrete calculations for clarity. Numerical grids and held-out controls add no confirmatory trials.
