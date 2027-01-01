# 76J · How different can two meters be if their histograms agree?

1 January 2027 UTC · [Source ff307dc6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ff307dc64694f0b190f2ff8cac2f5052633ff6a1) · [Plan](../RESEARCH_PLAN.md)

## Question and search

In [76I](missinghalf.md) the level of interest was identified by subtracting a companion reading from a sharp total. Drop the splitter, known total and one-particle law. Use arbitrary finite reference tags and choose between two fixed, calibrated, sharp tests on the same input ensemble. For corresponding clock and energy bins at an independently chosen action, bound how differently the two tests could act on the state. Use just their separate outcome histograms conditional on the tag. Seek the entire attainable interval and a separate interferometer that could disprove it. Question the classical assumption that the two alternatives have a common outcome table.

* [Ozawa, Thm. 3.2](https://arxiv.org/pdf/quant-ph/0501081#page=9), [Ann. Phys.](https://doi.org/10.1016/j.aop.2005.08.007), characterizes perfect state-dependent agreement. [Vidick, §2.3 Lemma 2.8](https://arxiv.org/pdf/2103.02468#page=7), [J. Math. Phys.](https://doi.org/10.1063/5.0056512), relates two measures of consistency with an outside system. See [75Z](spectralmatch.md), [71X](quietoperator.md) and [the delayed comparison](delaycheck.md). A reference need not provide an exact label in this question.
* [Liu and Cheng, Prop. 1, Eq. (19)](https://arxiv.org/pdf/2504.09238#page=4), preprint, give an entrywise bound on a Kirkwood–Dirac table at specified marginals. [Review](https://doi.org/10.1088/1367-2630/ada05d) discusses ways to observe such tables. [Spatiotemporal transport, §§5–6](https://arxiv.org/abs/2611.23462), preprint, varies states and channels with constraints on marginals. Here the data are ordinary probabilities of two different projective tests on one state. Dimensions, degeneracies and relative orientations can vary.
* [Bhatia, Jain and Lim, Thm. 1](https://arxiv.org/pdf/1712.01504#page=2), [Expo. Math.](https://doi.org/10.1016/j.exmath.2018.01.002), optimize alignment of factors with prescribed Gram matrices. Use that existing geometry. Check separately whether the extremal factors come from actual projectors with a common state.
* Public articles and indexed excerpts. Searched projective measurement consistency, optimal transport, quasi-probability bounds, covariance, geometric matrix alignment, subsequent and related work. No priority claim.

## Predeclared design

Compare the actions of the projectors in mean squared length on the illuminated state, with a common ordering of bins chosen before the run. Attempt an independent measurement of this length by coherently comparing two markings with an identical output register. Calculate the classical common-label bound and usual quantum predictions. Test 2, 3, 4 and 7 bins, exact zeros and disjoint supports, uniform and peaked equal histograms, unequal laws, coarse tags, a hidden extra degree of freedom, phase bias and a broken marking. Compare analytic extrema, independent construction of projective measurements, random orientations and an explicit controlled circuit at $10^{-9}$ tolerance. One valid out-of-range example refutes the interval. For a primary uniform three-bin example use 600 independent interference attempts, a .02 absolute systematic allowance on the measured probability, seed 76010 and 20,000 simulated campaigns. Aim at one-sided size .001 against a classical model of agreed labels or orthogonal records with no additional phase. Do not treat this as a test against all classical waves. Include a rule for finite calibration samples.

## Search log

~~~text
quantum measurement calibration remote correlations condition conditional state predictor RMS Ozawa triangle unequal moments anticommutator bounds noncommuting observables
device independent quantum correlation bounds covariance anticommutator given marginals variance Cauchy Schwarz Landau Tsirelson binary Jordan product quantum
quantum optimal transport arbitrary noncommuting coupling observables fixed classical distribution Fréchet Hoeffding covariance extremes pure state
synchronous correlations POVM consistency state dependent distance two sides most measurements triangle inequality exact robustness
quantum steering EPR measurement inference conditional states quadrature Reid criterion minimize conditional variance residual estimate
measurement device verification detector tomography correlated ancilla faithful state full rank bipartite calibration Schmidt Ozawa perfect correlations
commuting measurements same label noncommuting measurement quantum correlation alignment Procrustes fidelity covariance matrix trace norm projector distance
quantum Fréchet marginal noncommutative probability operator covariances bounds fixed spectral distributions centered standard deviation
"projective measurements" "prescribed" marginal probabilities maximal inner product projectors vector correlations semidefinite synchronous
"probabilities" "Kirkwood-Dirac" bounds sharp given marginals individual projection anticommutator Cauchy Schwarz
"Bures" centered covariance matrix "categorical" probability distributions optimal transport vectors Wasserstein Procrustes alignment joint measurements
"Gram" "synchronous" vector correlations first level NPA almost quantum marginals projective measurements state dependent distance
"Procrustes" "Bures" distance covariance matrices maximal trace coupling singular optimal transport Gelbrich lower bound arxiv
site:arxiv.org consistency projective measurements quantum approximate synchronization state dependent distance definition Vidick
site:arxiv.org EPR steering inferred variance conditional mean Reid 1989 review Eq
site:arxiv.org quantum probability Fréchet bounds Kirkwood Dirac quasiprobabilities fixed outcome probabilities maximal correlation
site:arxiv.org On the Bures Wasserstein distance between positive definite matrices Theorem 1 Bhatia Procrustes
site:arxiv.org "Gelbrich bound" covariance inequality arbitrary distributions theorem semidefinite
site:arxiv.org "Kirkwood" "marginals" "bounds" finite dimensional distributions maximum sum projectors marginal probabilities anti commutator
site:arxiv.org "distance" "projective measurements" "consistency" quantum low-degree test squared norm
site:arxiv.org "correlations" "Lüders" "Gram" two successive measurements pair temporal projective correlation matrix sequential projectors sum
site:arxiv.org quantum transport cost projective frameworks prescribed position marginals covariance fidelity coupling
two measurements Kirkwood Dirac distribution characterize realizability prescribed marginals positive semidefinite Gram projectors arbitrary dimension constraints qubit
"boundary of Kirkwood-Dirac" quasiprobability marginal probability matrix unitary overlap bounds doi
"Kirkwood-Dirac" "Gram matrix" quantum realization necessary sufficient two projective measurements dilation covariance marginal
arxiv "projectors" "Gram" sequential correlations first level NPA realizability vector strategy two measurement temporal moment matrix
Bhatia Jain Lim Bures Wasserstein positive definite matrices DOI
site:arxiv.org Kirkwood Dirac "covariance" geometry PVM matrix bounds complex orthonormal bases marginal probabilities
site:arxiv.org "Kirkwood-Dirac" "marginals" characterization attainability distributions projective measurements singular values 2026
"Kirkwood-Dirac" "singular values" "marginals" matrix constraints characterize realizability coarse grained probabilities dilation Margenau Hill
"Quantum Monge-Kantorovich optimal transport in spacetime" fixed marginals states optimization
"boundary of Kirkwood-Dirac" Liu Cheng later "bound" quantum projectors 2026
"On the Bures–Wasserstein distance between positive definite matrices" exmath 2018 DOI
~~~
