# 73H · Can independently bounded mean delay replace a hard last arrival, and can we certify the bound?

1 January 2027 UTC · [Source 050584cb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/050584cba0a74a9c5ff85ea0185eff6a5d96a7ac) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior result

Take [73G's time gates and counter](movinggate.md) on a half-line. Given a bound B on the unconditional expected sum of photon delays per launch, seek the largest guaranteed click rate at a specified nonvacuum weight q under a mean gate duration budget L. Include schedules with holes or skipped trials. Then use a single fixed design to test [73F](blankmode.md). Can even ideal timing data alone certify B with no tail condition?

* This is **already a solved game** once reduced to a nonnegative variable per player with bounded mean. [Hart, §2.3 Theorem 1](https://math.huji.ac.il/~hart/papers/blotto.pdf#page=4), [International Journal of Game Theory](https://doi.org/10.1007/s00182-007-0099-9), gives the two uniform laws with a zero atom for the smaller budget, citing [Bell and Cover §2](https://isl.stanford.edu/~cover/papers/paper48.pdf) for equal budgets. See also [Kovenock and Roberson, working paper Theorem 1](https://www.ifo.de/DocDL/cesifo1_wp5291.pdf#page=16), later [Economic Theory](https://doi.org/10.1007/s00199-020-01272-2). No new optimization theorem claimed. Hart gives a signed score with ties. We need a sharp optical probability allowing arbitrary observation subsets and multiphoton signals, including an unknown vacuum weight.
* [Ramdas and Manole, Theorem 1.2](https://arxiv.org/pdf/2304.02611#page=2), arXiv text, already give the randomized Markov inequality. Compare [recent robust search](https://arxiv.org/abs/2611.04559), preprint, on moment constraints in a different decision problem. For the missing calibration compare [Bahadur–Savage impossibility, summarized in Theorem 1.1](https://home.uchicago.edu/~amshaikh/webfiles/bahadur_savage.pdf) and the earlier [rare energy test](onealarm.md). The present delay counterexample should work for nonnegative variables and finite means.
* Screened the backward and forward game references and neighboring photon timing literature. Several sources have only abstracts or snippets accessible. Bell and Cover's scanned document was not text-searchable here. Use Hart's exact theorem. No priority inference from an incomplete search.

## Predeclared checks

One delay unit is a calibrated time interval. Use B=.1 delay units per launch, L=.5, a design weight .10 chosen before data, nominal efficiency .80, floor .78. Compare a fixed gate to the game strategy, an independent linear program optimizing over arbitrary fractional coverage of time bins, and directly sampled arrivals. Check L below, equal to and above the mean delay conditional on a nonempty pulse, plus zero delay, missed outputs, multiple photons and schedules chosen with the pulse. Show the cost in mean and maximum listening time.

Use a vacuum plus one-photon output with the photon uniform over the game interval for the design weight. Include a late, almost never seen component. Register two arm sizes 5,000 and 100,000, seed 73008, five sampling errors plus .0001, exact calculations to $10^{-9}$, discretization reported separately. Use the [73G acceptance and return model](movinggate.md), biases .0005, .002 and .003, .001 total one-sided error equally split between arms. Rejection requires the upper joint return limit to fall strictly below the model minimum. Do not tune the gate to the observed click count. Check if an uncalibrated duration premise invalidates the result.

## Search log

~~~text
optimal search for target known mean arrival time unknown probability distribution random moving sensor minimax continuous exponential effort first moment
search games only knowledge of first moment hidden object distribution bounded mean hiding cost time randomized detection minimax uniform
"search games" moment constraints "mean" continuous hiding distribution randomized search time bounded mean value
optimal randomized threshold Markov inequality sharp "uniform" randomized Markov inequality expectation bounded time censoring
maximin probability observation random intervals mean length under second moment known distribution minimax coverage distributionally robust
"randomized" "Chebyshev" inequality "uniform" smoothing randomized Markov probability bounded variance
distributionally robust minimax search probability density moment constraint hidden target search effort game theory detection linear uniform constant
site:arxiv.org adversarial search inspection "mean" continuous game search hider cost budget linear detection distribution
"uniformly randomized Markov inequality" sharp Ramdas optimal cost random threshold expectation constrained
"Randomized" "Markov's inequality" "tightness" uniform variable average cost sharp subsequent Ramdas Manole randomized
"Distributionally Robust Search" moments 2026 detection probability target game optimization bounded mean uniform
minimax selling against mean constrained adversary uniform distribution stingy seller games optimal mixed pricing buyer valuation moment
target distribution known mean randomized coverage (0,b) upper bound probability search inspection designed experiment first moment constraints
"mean constraint" "optimal" general Lotto continuous games uniform asymmetric budget first moment randomized response richman
"general lotto" optimal weak player uniform atom zero value asymmetric budgets continuous Hart Bell Cover first moment inequality
"general Lotto" random variable with bounded mean probability larger than second mean budget symmetric game threshold uniform result theorem
Hart continuous general Lotto games theorem 1 budget Bell Cover uniform 2a mean DOI
recent asymmetric general Lotto games Nash equilibrium uniform distribution continuum Hart 2008 value 1/2 Kovenock Roberson
"general lotto" detection random deadline inspection photon delay moment
"General Lotto" "search" detection probability random hiding time deadlines mixed strategy arrival
Bahadur Savage 1956 no upper confidence bound mean distribution finite expectation rare contamination theorem original pdf
first moment of photon temporal distribution dwell time integral stored energy passive cavity group delay Smith energy conservation photonics
continuous variable optical emission Markovian open quantum systems integral expected photon detection delay passive network Gramian bound decay rate
photon quantum memory bounded mean waiting time minimax detection time gate pulse duration photon recovery moment probabilities
"Some nonparametric" Bahadur Savage 1956 "means" DOI corollary impossibility mean inference theorem
"randomized and exchangeable improvements" markov DOI ramdas manole uniform distribution Markov journal
"Generalizations of the General Lotto" budget continuous games solution equilibrium mean uniform theorem 2021 DOI
"Competitive optimality" Bell Cover expected value uniform 0 to 2 paper theorem pdf 1980
"general Lotto" search duration detection "mean" gate randomized probability optical output lower vacuum all photons
~~~
