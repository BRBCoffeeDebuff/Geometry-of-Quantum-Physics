# 86X · Can an equilibrium residual be reused between trials without leaving a trace in the labels?

2 January 2027 UTC · [Source 9c105857](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9c10585719725915e1a533fdb36c38a8c55ee6f2) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

Keep one equilibrium vector of [86W](stirtherace.md) between launches. A read labels the current vector without disturbance, followed by a fresh private mixer command. Compare binary labels two steps apart with independent fresh preparations. Test whether arbitrary finite reversible rotation menus can hide the difference. Take the [known stationary selector](../RELATED_WORK.md) as given.

* [Reversible-chain covariance representation, Proposition 1 and §2](https://arxiv.org/pdf/2207.12705), [Annals of Statistics](https://doi.org/10.1214/23-AOS2335), implies the standard nonnegativity of even-lag covariances. [Underdispersion, Proposition 1 and p. 2 discussion](https://arxiv.org/pdf/2011.07503#page=2), manuscript, includes the minimum-variance integer distribution. [Bilyk, Mastrianni & Steinerberger, §1, pp. 5–6](https://arxiv.org/pdf/2308.00694#page=5), [Advances in Mathematics](https://www.sciencedirect.com/science/article/pii/S000187082400327X), and [Bilyk & Brauchart](https://arxiv.org/abs/2502.15984), manuscript, study cap discrepancy. The two-step probability here can be viewed as squared cap discrepancy for a small weighted rotation set.
* [Stipčević & Bowers, p. 4](https://arxiv.org/pdf/1410.0724#page=4), [Optics Express](https://doi.org/10.1364/OE.23.011619), identify dead time and afterpulses as ordinary causes of serial dependence in split-beam measurements. [Barrett et al.](https://doi.org/10.1103/PhysRevA.66.042111) address a different memory problem for Bell tests. Search included earlier and later serial tests, latent measurement dynamics and equivalent discrepancy bounds. No priority claim.

## Comparison set before computing

Use the six [86T](sixturns.md) rotations at equal weights, resample the command at every step. Keep every launch. Primary comparison is the probability that the first and third labels match in an independently restarted stationary triple, fixed equal gains. Secondary checks at .70 and a point halfway between multiples of 1/6. Include equal and unequal weights, a half-turn flip control, a fresh reset and a nonreversible example. Use exact sphere geometry and numerical integration independently of direct complex propagation. Inspect ties, gaps, silent trials and model dependence. Compare with conventional independent photons and with coherent waves using the same memory. Primary design 40,000 independent triples, .005 absolute error in the match statistic, one-sided Hoeffding at .01. Reject if the upper bound is below the retained prediction. Report power. Seed 8624, algebra tolerance $10^{-9}$.

## Search log

~~~text
site:arxiv.org successive measurement Born outcome shared residual simplex reused hidden variable response correlated trials memory detection
site:arxiv.org "memory" serial correlations single photon beam splitter sequential random number delay afterpulsing loophole temporal correlations detector recovery
site:arxiv.org "serial correlations" "quantum random number" single photon detectors beam splitter afterpulsing dead time autocorrelation adjacent outcomes
site:arxiv.org "stationary reversible" spectral measure autocorrelation even lags Jensen lower bound Markov chain covariance integrated autocorrelation time reducible chain
site:arxiv.org "even lags" "reversible" autocorrelation stationary Markov chain spectral measures binary statistic functions Jensen bounds positive covariance
site:arxiv.org sign random hyperplane probability arcsin Sheppard formula Goemans Williamson spherical binary correlation random walks rotation hemisphere disagreement
site:arxiv.org spherical random walk sign hemisphere overlap correlation random rotations Hecke sphere successive binary values noise stability
site:arxiv.org hidden variable repeated measurement deterministic unitary correlations between independent photon trials not entanglement memory reset Bell measurement spins
site:arxiv.org "serial correlation" "hidden variables" quantum measurement photons anticorrelation memory loophole contextual hidden state reuse
site:arxiv.org stationary temporal correlations of deterministic hidden variable Born rule through iterated chaotic dynamics independent trials random walk simplex
site:arxiv.org "systematic sampling" randomized rounding integer variance minimum fractional part unbiased floor ceiling variance
site:arxiv.org "minimum variance" "randomized rounding" Bernoulli sum stratified sampling integer variance floor fractional part
site:arxiv.org variance bound integer valued distribution fractional part mean lower bound variance Conway Maxwell Bernoulli lattice
site:arxiv.org "autocovariance" stationary reversible Markov chain "spectral measure" even lags nonnegative Geyer sequence
site:arxiv.org "random hyperplane" separation probability angle arccos rounding Goemans Williamson Lemma
site:arxiv.org photon splitter random number serial autocorrelation neighboring bits beam splitter dead time detector Stipcevic exponential
site:arxiv.org "randomized lattice" star discrepancy expectation integrated squared shift systematic sampling variance differences
site:arxiv.org randomization systematic resampling count minimum variance floor ceiling "resampling" particle filter marginal
site:arxiv.org "measurement" "Born rule" successive trials statistical independence simplex memory hidden variables color process autocorrelations
site:arxiv.org "classical" "reuse" measurement randomness memory deterministic selector role noise probability correlations consecutive shots
"Sheppard's formula" "arccos" probability sign Theorem correlated Gaussian random hyperplane site:arxiv.org
"reversible Markov chains" "even" autocorrelation measure moments spectral measure nonnegative Geyer site:arxiv.org
site:arxiv.org reversible Markov autocovariance sequences moment sequence positive autocorrelation chain nonnegative pair variance
"lag two" autocorrelation Markov reversible eigenvalues variance conditional probability categorical function stationary correlations
"minimum variance" integer random variable given mean floor ceiling discrete probability variance bound statistics
site:arxiv.org spherical cap discrepancy fixed radius vanishes hemispheres antipodal point sets zero discrepancy finite sum cap indicators constant
site:arxiv.org "fixed radius" "discrepancy" spherical caps nonzero lower bound almost every radius general results hemisphere antipodal balance integral squared discrepancy
site:arxiv.org "single radius" "spherical cap discrepancy" fixed radius lower bound exceptional angles discrepancy Beck hemisphere Bilyk
site:arxiv.org "constant" "spherical caps" exact multiple tiling fixed radius hemisphere antipodal finite measures spherical cap discrepancy
site:arxiv.org spherical cap discrepancy probabilistic autocorrelation spherical Markov rotations index random walk angular wedges agreement threshold
"Single radius spherical cap discrepancy" 2026 subsequent results sphere exceptional radii single lower bound
"spherical cap discrepancy" hemisphere single arbitrary radius lower bound arxiv 2026 theorem
"Efficient shape-constrained inference" reversible Markov chain journal doi
~~~
