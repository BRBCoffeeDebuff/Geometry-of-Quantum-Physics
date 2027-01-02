# 92Q · How much would three out of six stations have to change?

2 January 2027 UTC · [Source fe207ae8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fe207ae85feeb3328190dd688b7a02c24542503f) · [Plan](../RESEARCH_PLAN.md)

## A finite test with three active sites

Use [92P](stationurn.md) with six available stations, a uniform triple and the fair vacuum or two-photon source. Each active input is one third of the same incident mode. The other inputs of the passive splitter are empty. Each active station has efficiency .75 and independent dark probability .0001 per gate in the quantum benchmark. Separate trials by more than the measured recovery time. Inactive records, all times, no hits and triples are retained. Derive a bounded count score with zero local ceiling using the integer polynomial with roots 0, 2, 3. Test optimality against the least total variation change to a compatible table. Does the same score stay optimal if more detectors are available? Retain the first failure.

## Prior work and boundary

* [Infusino et al., Theorem 2.2 and Eq. (2.3)](https://arxiv.org/pdf/1504.02989#page=6) give the full polynomial criterion on finite integer support. [92P](stationurn-protocol.md) supplies the established exchangeability characterization. These include the nonnegative cubic. Attribute the ordinary probability results. The remaining question is an optical realization, exact robustness and a small record with a good effect size.
* [Three settings in arXiv:2601.13869, Eqs. (27)–(29)](https://arxiv.org/pdf/2601.13869#page=4) use the classical mixture curve. [30N](../Absorption/locality-proof.md) uses a pair score on equal active pulses. The current null allows arbitrary correlations within a finite pool and an arbitrary number of simultaneous answers before sampling. No claim of mathematical priority. Earlier references and subsequent available material checked under optical coincidence and finite moment tests.

## Decision

Set 200,000 independent launches. Normalize the score to range one. Subtract .002 for departures from the repeated-input requirement in mean score, plus the one-sided .005 Hoeffding margin. Reject fixed active-site answers only when the result exceeds their maximum. Use minimum score on a lost log and leave the ceiling independent of detector efficiency. Simulate power as that failure rate increases. Separately vary three-photon contamination, efficiency, pool size and independent-Poisson light. Check all integer answers, direct optical occupation probabilities and a linear program to tolerance $10^{-8}$. Include a device that receives the group identity. Seed 92017. Treat other parameter choices as design studies. This is no test of locality without the repeated-input premise.

## Search log

~~~text
finite extension Bernoulli sequence three variables discrete moment problem binomial exchangeable distribution cyclic polytope Erdos Renyi triple marginal facets integer polynomial k-wise independence adjacent roots
discrete truncated moment problem realizability N moment three polynomial adjacent roots finite support Infusino Kuna Lebowitz Bernoulli exchangeability
distance total variation dual separating score finite exchangeability hypergeometric inequalities three marginals extremal triple joint Bernoulli correlation union Bonferroni
multiplexed click probabilities three detectors nonclassicality necessary sufficient inequalities three no clicks vacuum and two photons moment matrix 3 ports anticorrelation witness
contextuality inequality repeated station optical field response triple measurements finite local detector single photon coincidence sample correlated field
~~~
