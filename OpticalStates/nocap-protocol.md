# 48X · Can finitely many bounded readings approximate the single weight without any photon ceiling?

30 December 2026 UTC · [Source 5023e7c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5023e7c491567f2227b71d4e944817e933e5b0d4) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

In the [48V](visibility-proof.md) collector, vary the first splitter to tune a **nonzero** contrast and measure one output total at known detector efficiency. Permit any photon law, including an unknown mean and arbitrary internal and temporal states, stable across settings. Ask whether a finite number of rates can uniformly approximate the incident single weight at any accuracy. Compare exact identification and finite precision. Try silence after calibrated attenuation, then a bounded signed reading of a number counter. Test equivalence to a geometric problem on a two-variable generating function without relying on temporal dephasing.

## Prior and distinction

* [Brida et al., Optics Letters, Eqs. (1)–(5)](https://doi.org/10.1364/OL.31.003508) treat joint statistics via on/off probabilities. [Zambra et al., Eq. (1) and following truncation](https://doi.org/10.1103/PhysRevLett.95.063602) vary efficiencies. [48S](darkmode-protocol.md) discusses inverse Bernoulli transforms. Credit population recovery by linear functionals and analytic continuation to [Theorem 4 and Eqs. (39)–(42)](https://arxiv.org/abs/1702.05574). The erasure observations there differ from losing light from one output.
* The question is uniform approximation, for one delayed output whose instrumental parameters are linked, over all unknown occupations. Search also covers decoy intensity and inverse counts, selected references and recent papers. No exhaustive priority claim.

## Checks before computation

Compare one fixed nonzero setting to an open interval of positive visibilities. Challenge exact recovery by finitely many settings via 48V. For an illustration choose total detection efficiency at most .90, contrast magnitude from .25 to .75, average the two opposite global phases. Compare hardware on/off with a number-derived bounded statistic in $[-1,1]$. Seek a uniform deterministic approximation error below .021 with no input cutoff. Use a finite linear program, validate rounded coefficients in exact arithmetic and bound every omitted row. Retain bright-pulse and naive truncation failures. Verify transmission reduction against independent propagation, tolerance $10^{-8}$. Refine setting grids separately.

Illustrative single estimation task is half-width .05 at 99% coverage under .0001 absolute bias on each expectation, every launch retained. Report the sufficient sample size if feasible. Show the effect of a worse detector model or saturation. Do not treat sensitivity for an unconstrained source as a count of physical trials already run.

## Fallback before the second optimization

The first few generating-function weights are large and the coarse silence-only solver does not always converge. Keep those outcomes. Test a finite score per registered count with one overflow symbol scored zero. Minimize the sum across settings of the maximum absolute score. Keep the same uniform tolerance and the same bias budget on each **unit-normalized** expectation. Credit the linear functional program of Theorem 4 above. Compare [click-based reconstruction](https://arxiv.org/abs/1706.00949) and [discrete functional estimation](https://arxiv.org/abs/1406.6956), abstracts. This is an alternate design, not an independent experimental hypothesis.

## Queries

~~~text
1 photon number distribution lossy photocount inverse Bernoulli transform bounded estimators analytic continuation entire population binomial thinning minimax singles no cutoff
2 site:arxiv.org lossy population recovery analytic continuation erasure smoothing linear estimator complex variables minimax rates Polyanskiy Suresh Wu
3 site:arxiv.org reconstruction arbitrary photon number probability distribution inverse losses smoothing loss compensation cutoff efficiency 50 threshold divergent series photon statistics
4 site:arxiv.org photon count coefficient recovery efficiency single photon input lower bound variable detector efficiency finite photon excitation no constraints
5 site:arxiv.org analytic continuation smoothed Good Toulmin estimator minimax population recovery thinning missing probabilities photon loss
6 site:arxiv.org lossy population recovery sharp constants harmonic measure one dimensional binomial channel extrapolation minimum distance Hahn Banach
7 site:arxiv.org bosonic pure loss inverse tomography distributed tail sampling complexity estimating occupation density matrix binomial transform 2025 2026
8 site:arxiv.org Stable analytical continuation power series bounded photon number distributions cascaded loss inverse Bernoulli
9 site:arxiv.org bipartite photon statistics reconstruction on off detectors variable quantum efficiencies joint photon number probabilities double modes no clicks
10 site:arxiv.org bivariate photocount photon detection probability generating function two variable attenuation joint distribution reconstruction maximum likelihood cutoff
11 site:arxiv.org multiphoton detector decoy method bounding single photon pair yields linear programming truncation exponential tail channel inversion QKD source probing intensity counts
12 site:arxiv.org unbounded photon number detector efficiency photon pair estimate no click inverse bound estimation few attenuator settings photon number tomography direct joint reconstruction
13 site:arxiv.org minimax estimation of linear functionals discrete mixtures population recovery minimum norm bounded statistic smoothing finite support dual counts sample complexity
14 site:arxiv.org finite click histogram estimation single photon projection upper lower bound arbitrary states linear programming photon number detector saturation truncation calibrated detector response
~~~
