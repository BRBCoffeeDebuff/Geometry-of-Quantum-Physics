# 46D · Can a sparse set of click tests enforce smoothness?

30 December 2026 UTC · [Source e732093](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7320930e209c1b50aa99d1a8e08a3f8b7b99470) · [Plan](../RESEARCH_PLAN.md)

## Precise question and screen

In [46C](oneabsent-proof.md) replace smoothness by mere continuity of a bounded normalized one-mode scan. Use only the difference of two independent copies. For an odd integer $m$ take a fixed total share $R=1/16$ of the difference into $m$ equal taps. The proposed extra condition is nonnegativity of the single event “all taps click and the unsplit remainder is quiet,” calculated through the same optical marginal law. Try only $m=3,7,15,\ldots$. Seek a Fourier tail bound from these signs and identify exactly what experimental accuracy it needs.

* [36K, Eqs. (1)–(3)](parity-proof.md) already gives the Gaussian Fourier identity and smoothness from a complete difference-count generating law consistent with a radial histogram. [35I](../OutcomeGeometry/divide-proof.md) and its [prior work](../OutcomeGeometry/divide-protocol.md), especially Kallenberg Theorem 1.26, obtain a count mixture from consistency of the full family of subdivisions. Neither proof needs to be repeated. Here assume neither counts nor all subset laws across all divisions. Distinguish the scalar sign hypotheses actually used from any fuller physical model supporting them.
* [Zambra et al., PRL, Eq. (1)](https://doi.org/10.1103/PhysRevLett.95.063602) give no-click generating probabilities. [Sperling et al., PRA, Eq. (1) and §II](https://doi.org/10.1103/PhysRevA.89.043829) use multiplexed threshold detections. See also [2026 preprint, Eq. (3) and §IV](https://arxiv.org/pdf/2603.06237) on witnesses for multiplexed systems and [loss and beam splitters, Lemma 3](https://doi.org/10.1007/s40509-026-00402-0). A usual quantum count description readily supplies the sign. The question is the converse for an autocorrelation, not another test for nonclassicality of a quantum density operator.
* [NIST DLMF 18.12.13](https://dlmf.nist.gov/18.12.E13) and [18.9.1 with Table 18.9.1](https://dlmf.nist.gov/18.9) give the Laguerre generating and recurrence formulas. Check the derivative sign through the largest root or an elementary recurrence bound. Related work screened includes endpoint moment tests, heat-kernel regularity, photon statistics, click inequalities and subsequent citations. Some sources accessible through excerpts or abstracts only. No priority claim. A proof with exact threshold arrays may be inefficient for experiments.

## Comparison before calculation

1. Use the pair autocorrelation, no hidden integer or pure-state representation. Derive all factors in the Fourier convention. Try both arbitrarily small divisions at each fixed order and **one fixed total tap strength** for each sparse order. Check what happens with finite calibration tolerance. Apply any resulting smoothness only with the other premises of 46C.
2. Compare the Laguerre formula against direct differences, number allocations and a direct integral or hypergeometric representation. Evaluate integer radial powers as controls against a fractional dark zero with power $3/2$ and another held-out power. Check thermal and empty controls. Separate cancellation, integration error and finite order. Use precision doubling, absolute error goal $10^{-9}$ on resolved cases and verify signs at high precision for tiny differences. Include a deliberately reversed sign or an even order.
3. Give a physical event probability at one accessible order and its sampling cost, including missed detections, backgrounds and uncertainty. Do not infer regularity from finitely many observations. A negative formal value is a mathematical failure and cannot be sampled. No separate experimental decisions at higher orders.

## Queries

~~~text
1 site:arxiv.org quantum optics difference two copies overlap Laguerre polynomial Fourier transform characteristic function photon number Erlang representation parity Wigner Fourier
2 site:arxiv.org power moments from Laguerre polynomial expectations nonnegative characteristic function quantum photon number probabilities conditions finite differences endpoint positivity moment existence
3 site:arxiv.org Laguerre polynomials nonnegative coefficients Fourier positive functions uncertainty principle quantum resource Fraunhofer Wigner photon number parity
4 site:arxiv.org click counting Kallenberg photon number detection optical multiplex finite differences photon distribution linear response threshold unbalanced taps moments Sperling
5 site:arxiv.org passive attenuation reconstruct Husimi Q function smoothing Fourier Wigner heat convolution s parameter parity no click tomography Wallentowitz Vogel quantum state
6 site:arxiv.org characteristic function differentiable origin moments finite converse Schoenberg positive definite unbounded orders finite difference one sided Laplace transform measure
7 site:arxiv.org two copies balanced beam splitter odd photon numbers identical quantum state Laguerre squared characteristic functions purity quantum optics photon statistics
8 site:arxiv.org absolute monotone at one point forward difference positivity unbounded odd derivative Gaussian smoothing Hausdorff moment sequence Laguerre measure
9 site:arxiv.org Aronson caloric regularity gaussian heat kernel autocorrelation at origin moments smooth function finite differences Laplace transform spectrum
10 site:arxiv.org no click probability attenuation reconstruction photon statistics on off variable efficiency finite displaced parity Wigner tomography 2025
11 site:arxiv.org Laguerre polynomial generating function optical photon number distribution Wigner function generating function difference port two copy Wigner function nonnegative quantum states Chabaud optical quantum
12 site:arxiv.org "click-counting" inclusion exclusion forward differences occupancy click detectors combinatorics Sperling Vogel Agarwal on off
13 site:arxiv.org "absolute monotonicity" "moment" one sided signs derivative Bernstein Widder regularity Laguerre positive coefficients derivative conditions
14 Laguerre polynomials generating function DLMF 18.12.13 Laguerre moments derivative complete monotonicity Gaussian heat
15 site:arxiv.org Fourier characteristic function finite differences origin smoothness absolute moments theorem converse existence positive definite
16 site:arxiv.org "two copies" nonnegative Wigner functions balanced beam splitter Laguerre polynomial Fock probabilities positivity Cv Werner 2025
17 site:arxiv.org mathematically quantum Laguerre positivity cone orthogonal polynomials nonnegative radial states generating sequences witness Van Herstraeten Wigner 2025
18 Laguerre polynomial Fourier optics fixed fraction multiplex detectors uniform equally split monotonicity endpoint self overlap regularity optical taps negative odd order all click detector
19 site:arxiv.org heat semigroup characterization smoothness Fourier tail from high order finite differences sparse samples Besov approximation Gaussian smoothing regularity
20 site:arxiv.org endpoint inequalities positive kernel finite difference implies exponential moments characteristic function finite differences high derivative Laplace transform Laguerre
21 site:arxiv.org generalized Laguerre polynomial bounds largest zero less 4n inequalities Szego Jacobi matrix |L_n| e^{x/2} Fejer
22 site:arxiv.org detector array number bins click statistics binomial inclusion exclusion all click even odd optical phase space positivity smoothness characteristic functions
23 site:arxiv.org optical quantum state characterization multiplexed detectors complete monotonicity finite difference loss probability all click witnesses 2025 2026
24 site:arxiv.org quantum optics optical clicks high frequency signature regularity via positivity Wigner spectrum Fourier tails Laguerre moments
~~~
