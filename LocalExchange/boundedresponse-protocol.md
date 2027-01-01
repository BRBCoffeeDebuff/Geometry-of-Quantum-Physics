# 76W · What if the apparatus cannot make arbitrarily sharp changes?

1 January 2027 UTC · [Source 5136f477](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5136f477da4cbefa77952c3c342899cdb395b383) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Continue [76V](betweenlines.md). The preceding smooth examples require finer and finer structure. Test a finite bound on the action response when one moves energy between the two incoming modes keeping their sum and the angles fixed. Seek a quantitative improvement on $1/6$ in squared bin widths, a cost in Hamiltonian control, and examples identifying which assumptions a test actually needs. Preselect an interior pair of bins whose neighbors also obey the fixed-grid law.

* [Nutz and Wang, Thms. 2.1–2.2](https://arxiv.org/pdf/2002.08717#page=7), [Annals of Applied Probability](https://doi.org/10.1214/21-AAP1712), address extremal dependence with one directional constraint. [Puccetti and Wang, Thm. 3.1 and smooth mixing sources](betweenlines-protocol.md) give the unrestricted optimum and a physical approximation. Look for the difference due to two pinned ends of each section.
* [Bobok and Troubetzkoy, § on perturbations pp. 3–4, Fig. 1 and Lemma 5](https://arxiv.org/pdf/1906.07558#page=4), [Nonlinearity](https://doi.org/10.1088/1361-6544/aba5e6), already use continuous piecewise affine three-branch maps preserving Lebesgue measure. Separate these relaxed interval maps from invertible area preserving flows. Indexed public papers only, no priority claim.

## Checks set before calculation

Compare an action label, a uniform continuum with conservation, a bounded-slope interval map and smooth canonical dynamics. Test the identity limit, unbounded response, moving the boundary, and the necessity of continuity and uniform marginals. Solve independent discretized couplings at multiple resolutions. If claiming sharpness specify exactly in which class, and test equality examples by direct integration. Tolerance $10^{-9}$ for identities and explicit finite grid error estimates. Seed 76023.

For a held-out maximum gain 3 read the [two independent shifts](betweenlines.md) on 4,000 independent trials with joint .005 systematic rate allowance, .001 one-sided sampling and .001 calibration risks. Seek at least 95% power against .15 true mean square in bin units, or document failure. Simulate 20,000 campaigns. No measured gain is assumed available without independent control or calibration.

## Search log

~~~text
bounded slope interval map preserving Lebesgue maximum average squared displacement Lipschitz boundary tent map optimal
measure preserving [0,1] Lipschitz maps extremal covariance identity endpoints optimal transport folding W map Lebesgue
optimal transport with constrained support [0,1] y < kx lower covariance countermonotone uniform variables bounds copula
minimum Spearman rho copula bounded ratio support band constraint support uniform piecewise linear shuffle M
countermonotonic coupling given order constraint y less than x directional optimal transport lower bound
optimal transport increasing convex order directional constraint minimum correlation coupling Nutz Wang optimal transport
maximum displacement Lipschitz measure preserving Hamiltonian incompressible maps fixed boundary interval uniform minimum correlation
Lipschitz incompressible flows mixing costs upper bound displacement square pinned boundary rearrangement quasi rotations
site:arxiv.org "directional optimal transport" two-sided constraints support supermodular copula bounds generalized
site:arxiv.org constrained martingale transport "directional" copula bounds with prescribed support extremal distribution
site:arxiv.org optimal transport both constraints y in interval [a(x), b(x)] minimal correlation concordance directional optimal transport
"two-sided" "directional optimal transport" coupling maximal negative dependence constraint upper lower support
sharp lower bound copula support increasing curves bounds region restriction Spearman rho
"Lebesgue measure-preserving" "window perturbation" maps [0,1] piecewise linear slope 3 fold tent
site:arxiv.org "Lipschitz" "Lebesgue measure" maps interval endpoints folding linear three branches
"Typical properties of interval maps" window perturbations arxiv Bobok definition
"window perturbation" "Lebesgue" linear branches k-fold arxiv
"The directional optimal transport" DOI Nutz Wang Theorem version
"two-sided" constraints optimal transport directional optimal dependence copula lower envelope distribution function supermodular
"directional optimal transport" "generalized" extension upper and lower bounds copula 2026
~~~
