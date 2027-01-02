# 86S · Can a finite phase calibration certify the continuous shift test against unlimited angular resolution?

2 January 2027 UTC · [Source 0bf66ffc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0bf66ffc1ef93f984530f3c92df7420cb758986f) · [Plan](../RESEARCH_PLAN.md)

## Claims and prior work

Challenge [86R](shakethehand.md) under three forms of calibration. Consider an exactly known finite set of shifts including irrational values, then exact expectations of finitely many measured functions, then a finite random sample of true shifts with detector records. In each case ask whether any positive coincidence floor survives, keeping the uniform common hand and independent shift. Hold out high efficiency and asymmetric splits.

* [Bayer & Teichmann, Corollary 2 and Remark 2](https://arxiv.org/pdf/math/0502473#page=3), [Proc. AMS](https://doi.org/10.1090/S0002-9939-06-08249-9), give exact finite matching of expectations. Use their theorem and the elementary simultaneous approximation argument by pigeonholes. The spectral obstruction to averaging finitely many circle translations is classical. See [Bekka & Francini, Theorem 2](https://arxiv.org/pdf/1802.08996#page=2) ([published version](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/spectral-gap-property-and-strong-ergodicity-for-groups-of-affine-transformations-of-solenoids/9E77EC1F5087BC012E5C3AB1F3511C45)).
* [Ermakov, §3](https://arxiv.org/pdf/1403.6296), manuscript, studies distinguishability and uniformly consistent tests. [Arias-Castro et al., introduction and lower bounds](https://arxiv.org/pdf/1607.08156), [Journal of Nonparametric Statistics](https://doi.org/10.1080/10485252.2018.1435875), discuss smoothness and minimax testing. Use standard mixture lower bounds. Seek a joint law for phase and triggers that can defeat inference even with an absolutely continuous shift density. Searches included later work on moments, rotations, support and goodness of fit. Limited full text and indexed references. No priority claim.

## Registered checks

Use target uniform shift in $[-.1,.1]$ turns. Try opposite arcs at integer harmonics. For the sample question, test a shift with a hidden restriction on one block of base-64 digits. Include an ideal one-photon loss table at 95%, the [86R](shakethehand-protocol.md) benchmark with pair and dark reports and an adversary that knows which frequency is tested. Compare full records, direct draws and independently computed likelihoods. Check .70/.30 and unit efficiency, including failures of exact exclusion. Seed 8619. Exact checks $10^{-9}$, 99% simultaneous sampling bands, explicit dependence of impossibility on sample size. Keep the distinction between a prespecified shift mechanism and statistical certification from output samples.

## Search log

~~~text
site:arxiv.org finite supported probability measure compact abelian group circle "spectral gap" translation no spectral gap finite support torus almost invariant
site:arxiv.org "no spectral gap" rotation circle finitely generated compact groups torus approximate invariance finite set Følner
site:arxiv.org "noninteractive" simulation agreement common randomness no spectral gap irrational circle rotations maximal correlation
site:arxiv.org Tchakaloff theorem exact moments finite support measures positive cubature arbitrary functions correlation constraints convex hull
site:arxiv.org impossibility distribution free goodness of fit continuous uniformity testing no smoothness arbitrary alternatives total variation random support distribution Paninski lower bound
site:arxiv.org "uniformity testing" "continuous" without smoothness impossible finite samples continuous density minimax nonparametric goodness of fit TV
site:arxiv.org nonparametric testing identity finite random support birthday paradox sample indistinguishable i.i.d. total variation discrete nonatomic
site:arxiv.org "angle" Tchakaloff Dirichlet approximation shared randomness phase dithering finite alphabet harmonic aliasing timing detectors anti coincidence
site:arxiv.org impossibility of testing density property nonparametric no free lunch finite samples smooth density indistinguishable high frequency oscillations
"spectral gap" "torus" "finite" translations irrational rotations no spectral gap amenable action circle Dirichlet rotations
"uniformity" "impossible" uniformity testing continuous distributions density no assumptions finite sample hypothesis testing minimax goodness-of-fit Paninski
"no" "consistent test" total variation topology uniformity goodness of fit densities arbitrarily high frequencies alternatives empirical distinguishability chi square
site:arxiv.org "testing" "uniformity" "continuous distributions" no assumptions impossible smooth alternatives goodness of fit testing perturbations
site:arxiv.org "uniformity testing" "circle" Fourier density Sobolev smooth goodness of fit periodic minimax adaptivity high frequencies
site:arxiv.org existence non testability oscillatory alternatives impossibility "uniformly consistent" sequence densities arbitrary L2 Fourier tests Ermakov
site:arxiv.org simultaneous Diophantine approximation "Dirichlet" pigeonhole finite irrational phases recurrence rotations
"uniform" "density" tests nonparametric "arbitrarily close" impossible Bahadur Savage uniform distribution no assumptions distinguishability high frequency
site:arxiv.org minimax testing "chi-square" mixture second moment lower bound testing sparse detection identity distributions Ingster
site:arxiv.org "randomness" "uniformity testing" continuous random variable bits uniform sequence hidden bias independence sample complexity discrete infinite domain
site:arxiv.org "hidden" "binary digits" distributions testing uniformity minimax goodness of fit orthogonal infinite hypotheses moments identifiability
site:arxiv.org "Richter" moment theorem finite atomic representing measure functions exact expectation Tchakaloff
"The proof of Tchakaloff's theorem" Bayer Teichmann 2006 DOI
"Spectral gap property and strong ergodicity" Bekka DOI solenoids affine applications torus
"Remember the curse of dimensionality" tests Ingster lower bound 2018 DOI
~~~
