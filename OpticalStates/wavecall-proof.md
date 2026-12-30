# A thermal obstruction and the price of disjoint readings

[Explanation](wavecall.md) · [Sources and scope](wavecall-protocol.md) · [Checks](wavecall-check.md)

Use $[Q,P]=i$, $P=-i\partial_Q$, $H=P^2+Q^2=2\hat n+1$. Energies above vacuum are in units $\hbar\omega$. A fair unknown bit translates a single seed in $Q$ by $\pm d/2$, $d>0$, so $d=\sqrt{2b}$ in [47O](raretag.md). Classical side data are prepared before the bit, independent of it. A conclusive answer must have zero probability of being wrong. A deterministic perfect reading also never abstains.

## Part I · No conclusive signs from a labeled thermal oscillator with Gaussian operations

Let $\int \rho_y\,d\nu(y)=(1-e^{-g})e^{-g\hat n}$ for any $g>0$. Conditional states may be non-Gaussian and the label continuous. For fixed $0<t<g$ monotone convergence gives $C_y=\operatorname{Tr}(\rho_y e^{t\hat n})<\infty$ almost everywhere. On finite sums of number vectors the positive matrix $e^{t\hat n/2}\rho_y e^{t\hat n/2}$ is bounded by its trace. Hence $\rho_y\le C_y e^{-t\hat n}$. The comparison state can be normalized by changing the constant.

1. Either displacement, adjoining Gaussian ancillas, any finite Gaussian unitary and discarding modes preserve domination by some finite multiple of a Gaussian state. At a fixed past history take the actual controls used there. Measuring and removing one mode by homodyne also preserves this property for almost every observed value. Indeed the positive operator measures obey the same ordering on every measurable set. Take densities against Lebesgue measure on a countable dense set of matrix tests and use the Gaussian conditioning formula for the comparator. Renormalization at positive density costs a finite scalar. Heterodyne is covered by adding vacuum and measuring commuting quadratures.
2. Every nonzero normalized state so dominated has a position law equivalent to Lebesgue measure. Reduce to the mode read, rotating axes as needed. Its momentum density is bounded by a multiple of a Gaussian. Pick any positive-weight eigenvector of the state. Its squared momentum amplitude satisfies the same bound up to its weight. Its inverse Fourier transform therefore extends to an entire function by Gaussian integration, with all derivatives locally dominated. Nonzero analytic functions have real zeros of measure zero. The mixture has at least this positive contribution almost everywhere.
3. Both signs thus have equivalent finite-history laws conditional on almost every label. Integrate over the common label law. Classical randomization, coarse graining and the union over finite stopping rounds preserve the absence of a positive-probability exclusive answer. This includes ordinary fresh repeated attempts with independent tags. No statement here on a limit read only after infinitely many measurements, singular squeezing, arbitrary nonlinear couplings or arbitrary non-Gaussian ancillas.

**Quantum side information.** A two-mode squeezed purification has marginal position variance $x/2$, covariance $\sqrt{x^2-1}/2$, $x=\coth(g/2)$. Global Gaussian readings still have the obstruction. After reading the signal at $z$, the pure partner has position mean $\sqrt{x^2-1}(z\mp d/2)/x$ and variance $1/(2x)$ with no momentum offset. The two candidate rays have overlap $r=\exp[-(x-1/x)d^2/4]$. Choose a candidate uniformly and project onto its orthogonal complement. Success identifies the other sign with probability $(1-r^2)/2$ averaged over the choice, independent of $z$ even though posterior odds vary. This vanishes for $x=1$. That last projection is outside the allowed wave readings.

## Part II · Arbitrary seed and one ideal position reading

Drop the thermal law. Require a correct sign on every trial up to null sets. Among all finite energy seeds, mixtures, preassigned classical labels and arbitrary position decision regions, the sharp mean cost is

$$
n_{\rm seed}(d)=\frac{\lambda(d)-1}{2},\qquad
\lambda(d)=\lambda_1(-\partial_Q^2+Q^2,\ (-d/2,d/2),\ \mathrm{Dirichlet}).
$$

The two translated position densities must be mutually singular. For each label and each pure component of positive weight this forbids two points of nonzero amplitude separated by $d$. Indeed the finite-energy wave has a continuous $H^1$ representative, so any such pair gives overlap on an interval. Each connected component of nonzero amplitude is an open interval of length at most $d$. Restrict to each component. The wave has zero boundary values. Taking absolute value and then symmetric decreasing rearrangement weakly decreases the kinetic integral by the one-dimensional Pólya–Szegő inequality and the potential integral by centering each superlevel set. Extend by zero to the centered interval of length $d$. The Rayleigh bound gives at least $\lambda(d)$ times that component's mass. Sum and average. Equality is attained by the centered positive Dirichlet ground wave extended by zero, with sign read at zero. Even disconnected decision sets cannot lower the price. This uses the energy form domain, not a finite second moment of energy.

## Part III · The optimal separation is unique

Averaging the two displacement signs cancels the linear term and adds $d^2/8$ in excitation units for every seed. Rescale the normalized even ground wave to $u_t$ on $[-1/2,1/2]$ with potential $t y^2$, $t=d^4$, eigenvalue $\mu_t=d^2\lambda(d)$. Domain differentiation gives

$$
\lambda'(d)=-|u_t'(1/2)|^2/d^3.
$$

Indeed differentiate the unscaled eigenvalue equation inside the box and pair with the ground wave. Integration by parts leaves the endpoint products of the spatial derivative with the shape derivative. At each moving end the latter equals minus the spatial derivative times the signed endpoint speed $\pm1/2$. Evenness adds the two terms. Simplicity and rescaling to the fixed interval justify differentiation.

For $t_2>t_1$ the Wronskian $u_1 u_2'-u_2 u_1'$ vanishes at center and edge. Its derivative $[(t_2-t_1)y^2-(\mu_2-\mu_1)]u_1u_2$ changes from negative to positive exactly once on the right half since it integrates to zero. Thus $u_2/u_1$ strictly decreases there. Equal norms force its endpoint limit, the ratio of endpoint slopes, below one. Hence $\lambda'$ is strictly increasing. The total is strictly convex and diverges at both ends by

$$
n_{\rm seed}(d)+d^2/8\ge \pi^2/(2d^2)-1/2+d^2/8.
$$

A cosine trial at $d=2$ together with this bound confines the minimum to $(1,4)$. The [computed minimum](wavecall-data.csv) is numerical. Letting $d\to\infty$ drives seed excitation to zero by truncating the free oscillator ground wave, at unbounded displacement cost. No choice of $d$ with additive noise of everywhere positive density gives exact separation.
