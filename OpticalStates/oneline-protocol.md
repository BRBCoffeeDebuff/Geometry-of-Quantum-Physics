# 47R · Can many separate decision regions beat a single line?

30 December 2026 UTC · [Source 8ac9865](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ac98656bf63fbf1f9268645b9f59e323ebd6a4d) · [Plan](../RESEARCH_PLAN.md)

## Question, comparators and sources

[47Q](softmeter.md) treats any seed with one decision threshold, or the optimized seed with arbitrary classical decisions. Optimize the pair jointly, still using a single position measurement, fair opposite shifts, fixed mean excitation and additive normal noise. The target is a **global** bound or a counterexample. The conventional expression for the best classifier uses the total variation between translates of the blurred intensity. Its energy constraint comes from the quantum oscillator. It also describes a classical wave with the same intensity sampling and energy functional.

* [Pólya–Szegő and equality cases](https://doi.org/10.1512/iumj.2015.64.5652), [Burchard and Ferone](https://arxiv.org/abs/1407.6567), and [Baker, Loss and Stolz](https://doi.org/10.1007/s00220-008-0507-4), [Theorem 1.1](https://arxiv.org/pdf/0707.3988), are relevant to symmetrization and moving wells. Several alternating decision regions need not act like a single translated potential.
* [Vinterbo, p. 6](https://arxiv.org/pdf/2202.11393#page=6) and [canonical noise, §3](https://arxiv.org/pdf/2206.04572#page=5), preprints consulted, describe monotone likelihood ratios of log-concave location families. The Neyman–Pearson argument is standard. The input intensity optimized here is not assumed log-concave.
* See the [previous BPSK and uncertainty screen](softmeter-protocol.md), also [average confidence width, Theorem 2](https://arxiv.org/pdf/2606.31443#page=5), preprint. No claim of priority. Indexed papers, citation context and available extracts only. Test whether derivative bounds after smoothing, one-dimensional ground comparison and a square completion can settle joint optimization.

## Preassigned challenges

Use $d=2,\sigma=.2$ at the [47Q](softmeter-data.csv) price. Try displaced, disconnected and multiple alternating decisions. Check separately at $d=1,\sigma=.2,n=.4$ and $d=3,\sigma=.4,n=.1$. Compare the dual eigenvalue with the centered solution and force a deliberately broken assumption such as a fixed multi-peaked preparation. Check numerical ordering to $10^{-6}$ with cutoff and mesh refinement. If a bound relies on a sign estimate for a half-line wave, test it on both sides of the center against an independent integration. A mathematical extension giving identical error predictions uses the same single test and calibration as [47Q](softmeter-check.md), without a second significance claim.

## Queries

~~~text
1 sharp bound total variation of shift probability density Fisher information translation energy ground state wave function interval rearrangement
2 site:arxiv.org shift total variation distance bounded Fisher information optimal distribution translation sharp inequality concentration function symmetric decreasing
3 optimal translated noise binary hypothesis testing total variation minimization variance energy constrained optimal receiver multimodal additive noise nonlinear decision threshold BPSK binary
4 site:arxiv.org maximizing total variation between translates energy constraint non-Gaussian homodyne detection binary phase shift coding multi threshold receiver
5 site:arxiv.org symmetric decreasing rearrangement total variation translations shifted overlap maximization concentration function derivative bounds
6 site:arxiv.org Schrödinger ground state energy minimization bang-bang design optimal potential derivative bounded primitive interval rearrangement continuous operator
7 site:arxiv.org one dimensional Schrödinger operator distributional potentials bounded primitive derivative H minus one oscillatory optimal potential ground energy bounds
8 site:arxiv.org log-concave isoperimetric profile Bobkov dilation translation sharp derivative smoothing gradient estimate Gaussian shift Neyman Pearson randomized smoothing uniform
9 site:arxiv.org bounded drift Hamilton jacobi bellman one dimensional brownian optimal control bounded drift bang bang gaussian concentration Ornstein Uhlenbeck
10 site:arxiv.org total variation Gaussian smoothing additive differential privacy Lipschitz quantile randomized smoothing log concave distributions derivative
11 site:arxiv.org Bobkov shift inequalities log-concave isoperimetric inequalities translation 1 dimension cdf transport derivative
12 one-dimensional ground eigenvalue optimal bounded derivative potential harmonic oscillator translate single well Riccati rearrangement constrained primitive optimal control comparison principle
13 site:arxiv.org sharp shift inequalities translated density total variation ground state Schrodinger operators Riccati optimal control hypothesis testing homodyne BPSK optimal wave
14 site:arxiv.org translated densities binary shift channel log concave noise halfspace optimality Fisher information variational testing convolution optimal homodyne maximum distinguishability
15 site:arxiv.org ground state energy Sturm Liouville derivative of potential bounded primitive Riccati half-line logarithmic derivative Wronskian ground state transform
~~~
