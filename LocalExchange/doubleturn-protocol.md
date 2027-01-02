# 74E · Can a regular and a doubled phase turn determine an unknown active amount?

1 January 2027 UTC · [Source fe354bc8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fe354bc82d8226d064ea573e52d5cab15136c9ce) · [Plan](../RESEARCH_PLAN.md)

## Claim and originality screen

A pulse deposits two nonnegative actions of finite total mean. Use one unchanged law, a calibrated linear phase proportional to their difference, and **only two real interference readings**, at a positive strength and exactly twice that strength. Infer the least mean compatible with the readings and characterize all equality cases. Use the measured mean as a separate check. Leave the active size unknown, without a ceiling or a preferred setting. Try to construct distinct laws matching even more observations when an assumption fails. Ordinary waves with random deposits and a diagonal quantum preparation both predict the same two averages for this instrument. Neither predicts a minimum on this information alone.

* **The scalar moment minimum is known.** [Courtois, Denuit and Van Bellegem, Eq. (4), manuscript p. 3](https://lstat.kuleuven.be/research/seminars_events/files/3afmd/Courtois.PDF#page=3), [Applied Mathematics Letters 19, 1367–1377 (2006)](https://doi.org/10.1016/j.aml.2006.02.006), give the continuous three-convex minimum on an interval starting at zero. Its nonzero node is the ratio of the second moment to the first. They credit [Denuit, De Vylder and Lefèvre (1999)](https://doi.org/10.1016/S0167-6687(98)00053-5), publisher abstract consulted. The transformed cost must satisfy the derivative condition. Use this result rather than claiming a new moment theorem.
* [Radau bracket, Theorem 7.1](https://arxiv.org/pdf/2609.34918#page=12), preprint, states a related quadrature bound for integration on a specific interval. [Chau, §II and the interpolation on pp. 2–3](https://arxiv.org/pdf/1301.0185#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.87.052142), uses polynomial support beneath a cosine to control evolution using energy moments. Here we will bound the inverse cost using moments of a cosine. [74B](onecontrast.md) and [74D](phasemin.md) cover one strength, including a counterexample to independent minimization at each strength.
* Screened speed limits, circular statistics, trigonometric moments, characteristic functions, quadrature and later probability work. Selected full texts or indexed abstracts only. What needs checking is the physical change of variable, the two-port equality and error analysis and the dependence on calibration, with no priority claim.

## Tests set before analysis

* Seed 74005. For the unchanged source in 74D use unknown-to-estimator active amount $a$, blank fraction .25, conditional route 70/30. Compare $k=\kappa a=1.8$ and $2k$ and hold out .4 and 2.95 for the base angle, plus 3.6 as an alias control. Test silence, the rim, unequal amounts, shared actions, extra full turns and changing the preparation between the two settings. Seek matching readings and matched independent means. Compare independently computed interference and principal phase, a positivity check for the interpolation error over random laws and linear programs on 64 to 1024 subdivisions using interior data. Reject identities off by $10^{-9}$, a grid undershoot beyond $10^{-7}$ or a final maximum grid gap above .001. Record any failures. Distinguish numerical quadrature, physical detuning and random sampling.
* Single held-out challenge in the statistical comparison at 1.8. Replace .10 of all launches that were active by equal splits of the same amount, removing them proportionally from both routes. Compare with the original source as a control. For the two independent reference output rates use 65,536 launches each, absolute rate errors bounded by .001 each, mean error at most .002 in units of $a$, exact gain and gain ratio. Set simultaneous coverage .999 by Hoeffding over four tails. Reject attaining the minimum if even the largest bound allowed by the two rate intervals lies below the lower calibrated mean. Allow a proved conservative upper estimate. Check worst covered power and simulate 20,000 repetitions including a descriptive 512 per setting. Check any guaranteed rates with five standard errors plus .0001. Keep blanks. A null result has meaning only within the stated instrument model and resolution.

## Search log

~~~text
"quantum speed limit" "two times" survival probability joint fidelity two measurements energy moment Chau trigonometric polynomial cosine
quantum speed limit multiple times survival amplitude first two harmonics energy bound optimal Margolus constraints two fidelities moments absolute energy
"absolute moment" lower bounds "characteristic function" two samples cos t cos 2t mean absolute deviation sharp probability distribution inequality
"cosine" "absolute moment" two frequencies characteristic function Jensen inequality moment inequalities trigonometric constraints best possible
"arccos" "convex" "1-x" arccos(x)/(1-x) convex functions tangent inequalities arccosine sharp ratio
"arccos" moment problem convex Chebyshev system first two moments endpoint convex envelope probability two cosine moments generalized moment bounds
"mean angular deviation" higher circular moments absolute moment two trigonometric moments lower bound first second resultant length
site:arxiv.org "mean absolute" characteristic function two frequencies constraints bounds two level states quantum measurements first moment convex programming
"arccos" "Gauss-Radau" mean variance bound distribution arccos expectation two moments extremal convexity
"3-convex" "first two moments" random variable distribution support E X^2/E X sharp lower bound third derivative s-convex ordering Denuit extremal
site:arxiv.org three convex stochastic order first two moments continuous "extremal" s-convex 3 random variable moments Denuit Lefevre
"Gauss-Radau" "two moments" third derivative bounds convex expectation known variance two points s-convex orders
"arccos" "third derivative" mean variance inequality "Chebyshev systems" convex integral two moments Jensen
site:arxiv.org "Gauss-Radau" quadrature prescribed 0 node remainder sign theorem positive measure 2n-1
site:arxiv.org "quantum speed limit" "Hermite" interpolation trigonometric polynomial survival amplitude multiple times phase transition Chau more than one moment
site:arxiv.org "characteristic function" "first absolute moment" lower bound two-point distribution sample frequency two values interpolation cosine moments Jensen
"continuous s-convex" "third" lower extremal 3-convex moment spaces Denuit s=3 lower extremal distribution μ2
site:arxiv.org s-convex extremal distributions continuous 3-convex stochastic order stochastic bounds moments extinction theoretical result s=3 minimum
"Gauss-Radau" "3-convex" support left endpoint arbitrary probability measure inequality quadrature general weight theorems Wąsowicz 2007 2008
"extremal distributions" "s=3" continuous moment problem Denuit first two moments minimum probability lower
site:arxiv.org "Chau" multiple moments forbidden time intervals quantum speed limit state evolution polynomial Chau 2013
site:arxiv.org multi time extremal amplitude quantum speed limit at two instants trigonometric polynomial speed limit characteristic function Margolus generalized QSL
"Discrete s-convex extremal distributions" Courtois Denuit Van Bellegem "2006" doi continuous (4)
"quantum speed limits" "forbidden speed intervals" Chau 2026 Hermite two fidelities optimal
"trigonometric moments" cosine estimate mean absolute angular difference expectation two harmonics optimal inequality moment problem extremal distributions
site:arxiv.org "first two" "trigonometric moments" cosine bounds circular sample size extrema conditional expected direction sharp lower bound mean absolute angle
~~~
