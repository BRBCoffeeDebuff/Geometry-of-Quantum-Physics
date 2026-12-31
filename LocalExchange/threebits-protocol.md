# 65X · Can three readings rule out every reversible thermal rate model?

31 December 2026 UTC · [Source b7310b8a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b7310b8acd216d820179f6d81823dd1f401f18db) · [Plan](../RESEARCH_PLAN.md)

## Scope and nearest results

Use all eight stationary probabilities of three passive readings of one binary variable at spacing $\tau$. Test for existence of **some** finite, continuous-time, detailed-balance model with this exact triple. No assumptions on hidden size or connectivity at first. Then require a connected rate matrix. Compare discrete-time detailed balance. Compare the full laws at a further delay whenever possible. This uses no post-write assumptions.

* [Aldous and Fill, §3.5, Eqs. (3.50)–(3.52)](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html) imply decreasing equilibrium autocorrelation. [65V](restingbit.md) uses the nonnegative conditional covariance from past and future changes. Take both as known. The remaining issue is whether those tests exhaust the information in this observation scheme.
* [Theorem 3.3 in the three-state analysis](https://arxiv.org/pdf/1101.5482#page=5) gives reversibility of the observed process from hidden reversibility. [Binary hidden Markov models and varieties, pp. 20–21](https://arxiv.org/pdf/1206.0500#page=21) gives a semialgebraic approach for two hidden states. These are preprint versions. Time symmetry of a three-reading law and two hidden states both differ from unrestricted thermal realizability.
* [Hao, Theorem 1.2](https://hexagonmath.org/pdf/2612.09414v1#page=2), posted manuscript dated 27 December 2026, studies when three lags of matrix readings determine reversible realizability of a full curve on a specified five-state class. We have only one joint law of three binary symbols. [Jia, Theorem 2](https://doi.org/10.1016/j.spl.2016.04.020) assumes the whole transition matrix is supplied.
* [Skinner and Dunkel, supplemental section on non-monotonic waiting times](https://arxiv.org/pdf/2105.08681#page=9), [PRL](https://doi.org/10.1103/PhysRevLett.127.198101), infer nonequilibrium from dwell times. We sample regular times regardless of intervening jumps. Searches by binary processes, hidden chains, moment realization and entropy inference are incomplete. No claim of priority.

## Predeclared test

Use $q=P(0)$, $e=P(01)=P(10)$, $z=P(101)$, $w=P(010)$. Try to realize the law with a single switching pair and residual states. Include zero flow, equalities, a negative step eigenvalue, and zero variance in just one group. Check an independent exponential evolution and stationary triple enumeration, including at least 100 random full chains. Compare the two earlier examples at the unused central value. Desired deterministic accuracy $10^{-10}$. No calibration by fitting a later lag.

For a control with $q=.5,e=.2,z=.14,w=.11$ compare with a continuous admissible source at the same $q,e$ and with the [65V](restingbit.md) and [65W](continuousbit.md) preparations. Score a triple as the indicator of two changes minus one quarter the number of changes. Reject continuous detailed balance for a mean above .025 over 20,000 independent equilibrium trials. Include unresolved observations with the minimum score, keep all attempts, allow .005 total adverse bias, seed 65024. Other inequalities and delays are diagnostic only. Distinguish stationarity from thermal equilibrium and do not turn a violation into a quantum claim.

## Search log

~~~text
reversible continuous time Markov hidden chain binary three observations characterization length three binary stationary triples detailed balance inequalities realizability mixture exponential
site:arxiv.org length three binary hidden markov models representable reversible latent chain equilibrium three consecutive observations semialgebraic classification
site:arxiv.org time correlations autocorrelation Markov binary process length-3 statistics stationary dichotomous equilibrium relaxation complete monotonicity hidden chain
site:arxiv.org continuous time hidden Markov model reversible dynamics hidden states three time probability distributions realizability trajectory sampling bound nonequilibrium binary
site:arxiv.org single molecule kinetics three point probability binary signals detailed balance collapsed states lumped memory Chapman Kolmogorov equilibrium
site:arxiv.org observable statistics reversible hidden Markov model positive spectrum equilibrium semidefinite three point probabilities three moments binary exchangeable triples
"Reversible realizations" "three observation lags" Markov arxiv binary observations bounds continuous
site:arxiv.org hidden states equilibrium realizations finite lag observables reversible Markov Koopman spectral moments discrete time direct lumping projection 2026
site:arxiv.org equilibrium-compatible time series entropy production reversible observable statistics three time probability bounds hidden Markov chains equilibrium test
site:arxiv.org "hidden Markov" "three-time" stationary binary irreversibility equilibrium bit Chapman-Kolmogorov Markov order transition statistics time series
site:arxiv.org Markov reversible realization theorem prescribed autocovariances two point statistics hidden reversible Markov positive definite matrix realization continuous arbitrary states
site:arxiv.org distinguish equilibrium nonequilibrium stochastic signals coarse-graining detailed balance time-symmetric observables hidden dissipation binary records stationary 2026
site:arxiv.org entropy production time symmetric statistics one two consecutive jumps two step transition hidden reversible Markov Skinner Dunkel time series Estimating entropy production
site:arxiv.org stationary binary sequence necessary sufficient inequalities three symbols realization mixture Markov chains reversible 3 blocks mixtures two-state Markov
"two-state" "mixture" reversible "three" binary Markov processes equilibrium correlations telegraph stationary realizability three-point
site:arxiv.org Markov chain reversible realization problem binary observations moments time symmetry detailed balance inequality necessary sufficient test continuous time partial observations
"Estimating Entropy Production" "Dunkel" "Skinner" two-step statistics hidden dynamics arxiv source PMCID
site:arxiv.org "Estimating entropy production from waiting time distributions" "Skinner" first-order transitions 2-step Markov hidden states
site:arxiv.org "reversible" embedding binary triples three-point constraints equality two state Markov chains mixture correlation minimal number of states
~~~
