# 75X · Can one forward test check the same action across colors?

1 January 2027 UTC · [Source d72c3021](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d72c3021ef98acd0116290ae5b69591b479c2922) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Ask whether an independently prepared thermal copy of the **local** receiver, compared with its marked state, suffices to test a common unknown energy per angular frequency across carriers. Avoid [75W](blanktherm.md)'s need to reverse the write and prepare every hidden partner. Screen local thermometry, variance, imaginary-time filters, mixed overlap, work statistics, copy methods, and frequency calibration.

* Ekert et al., [PRL 88, 217901](https://doi.org/10.1103/PhysRevLett.88.217901), [Eq. (2)](https://arxiv.org/pdf/quant-ph/0203016#page=2) give exactly the independent-copy overlap, including mixed states. See also their cyclic construction on p. 2, and Huggins et al., [PRX 11, 041036](https://doi.org/10.1103/PhysRevX.11.041036), [§II and Algorithm 1](https://arxiv.org/pdf/2011.07064#page=3) using powers of a density operator. Fanizza et al., [PRL 124, 060503](https://doi.org/10.1103/PhysRevLett.124.060503), [Fig. 1 and discussion](https://arxiv.org/pdf/1906.10639#page=2), compare overlap strategies for pure states. There is no presumption of optimality here.
* [33D, three signed experiments](../ActionScale/swap-proof.md) checks a proposed transition gap by using two thermal copies, both directions of a transition and a signed swap. [33E](../ActionScale/local-proof.md) includes the hazards of using an interacting marginal as a thermal reference. [75W](blanktherm-protocol.md) reviews single-exponential tests. Positivity, the overlap formula, and zero variance as an equality test are established. Here it is the forward distribution of a **final local energy** starting from a ready energy eigenstate. The target is a test pooled across colors with unknown partition functions, no proposed unit, unrestricted partners and explicit costs.
* Public indexes, accessible papers and the earlier backward and forward searches. No systematic coverage or priority claim. A direct local energy measurement would give the answer immediately if allowed. Compare quantum exchange and classical collisions between independently drawn microstates in a common energy basis.

## Comparison set before simulation

Use distinct angular frequencies 1 and 1.5, a fixed store with energies 0, .5, 1, 1.5 and 2, equally many launches in expectation and mark probabilities .9 and .6. Contrast constant action 1, different deterministic amounts, equal mixtures with the same mean and a rare hidden partner in the reverse preparation. Use inverse temperatures $1/\omega$ and $2/\omega$ in fixed units, count a specific ready state, and combine trials across colors only with common weights. Include complex states, unequal partition sums, missing marks, degenerate levels, a held-out frequency, deliberate reference correlations or temperature error, and a bypass of part of the store. Check direct projection probabilities against energy spectral sums to $10^{-9}$. A nonzero variance on a valid common amount, an exact zero with differing amounts on occupied settings, or disagreement with the classical energy-basis computation breaks the test.

Primary design uses three independent batches of $2^{24}$ forward trials, paired blanks or signed exchange with the other blank, counting all failures as zero. One-sided family risk .001 via bounded-variable limits. Allow .0001 absolute bias in each raw mean after calibration. Simulate 20,000 repeats with seed 75024. Compare the same settings to an ordinary commuting collision measurement. Include all failed variants as exploratory. Report how the sensitivity changes with hidden degeneracy, sampling weights and the cost of the reference.

## Search log

~~~text
quantum "Gibbs state" SWAP test overlap energy distribution Laplace transform thermometry excited energy certification
quantum state "swap test" direct overlap expectation two states density operator Ekert quantum measurements
"thermal state" "swap test" Gibbs operator overlap quantum thermodynamics energy "partition function" eigenstate certification
energy eigenstate verification two temperatures Gibbs overlap SWAP "variance" imaginary time energy spectroscopy
quantum energy distribution Laplace transform "Gibbs" "overlap" multiple temperatures state thermometry purity ground state
test Planck relation different frequencies fixed energy deposition thermal photons detectors h frequency action ratio measurement
site:arxiv.org "Gibbs" "swap test" estimate overlap thermal state state energy exponential observable Laplace eigenvalue
site:arxiv.org virtual distillation Huggins density matrix powers swap direct estimation two copies variance expectation energy distribution
site:arxiv.org Ekert direct estimations linear nonlinear functionals swap overlap two quantum states recent experimental overlap learning
site:arxiv.org "Gibbs state" energy measurement overlap SWAP test thermal state energy spectroscopy quantum measurements "inverse temperature"
site:arxiv.org energy eigenstate verification energy variance witness eigenstate imaginary time operator projector ground state
site:arxiv.org overlap estimation density operators 2025 2026 optimal entangled swap measurement Ekert
site:arxiv.org quantum Jarzynski equality characteristic work distribution imaginary time overlap thermal state swap test
~~~
