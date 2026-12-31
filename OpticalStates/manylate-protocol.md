# 58P · The price of a long record

31 December 2026 UTC · [Source a288e7e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a288e7ebba49a7780cc1573a42b17a5673aeec0d) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Start with a fixed physical share $p$ in a store. Before each report use the current share and an affine calibration between two different endpoint laws. Require fresh conditional noise given earlier reports and the current share. Allow arbitrary randomized movements after each report. What is the least expected sum of absolute changes needed to match the record of one unknown binary occupation? Must the store physically track the usual updated probability?

## Literature checkpoint

- [Bauer, Benoist & Bernard, Ann. Henri Poincaré (2013), §3](https://arxiv.org/pdf/1206.6045#page=7), [DOI](https://doi.org/10.1007/s00023-012-0204-x) develop likelihood updates for repeated nondemolition readings. See also their earlier work cited in [58O](twolate-protocol.md) and [a more recent preprint, §2.2.1](https://arxiv.org/pdf/2512.22235#page=5) on steady state invariance under monitoring. A probability update need not change the underlying occupation.
- [Engström, Leskelä & Varpanen (2015), §3.1 and their ref. 15, Prop. 4.7](https://arxiv.org/pdf/1310.2725#page=10) give the standard maximal coupling identity. Applied here the common part of two response laws can produce the same answer for both endpoints. Treat that decomposition as known.
- [Beiglböck & Juillet, Ann. Probab. (2016)](https://doi.org/10.1214/14-AOP966), [pp. 1–4](https://arxiv.org/pdf/1208.1509) optimize with prescribed marginals. The observable marginals here are those of reports. The latent amount has no prescribed distribution after the start or imposed martingale law. [Simulating extremal temporal correlations](https://doi.org/10.1088/1367-2630/abb899) is a neighboring memory question. I checked accessible full text for the first three sources and search listings for neighboring work. No priority inference for the constrained optimization here.

## Comparisons before computation

Ordinary diagonal probes and an initially random endpoint give the same word probabilities. The latter costs zero if the fixed initial share condition is dropped. Compare continuously updating that amount to arbitrary hidden changes. Seek a lower bound even with just adjacent report tables, a construction for all words and a counterexample to any unwarranted uniqueness. Cross-check using an independent finite linear program with slack interior states. Fix $p=1/2$, yes chances 0.2 and 0.8 and include asymmetric preparations, unequal strengths, full and blind probes, and more labels. Reject a claimed sharp expression on one violation or attainable improvement larger than $10^{-8}$. Treat numerical grids as checks only.

## Queries

~~~text
1 minimal total variation cost simulating quantum nondemolition repeated measurement sequential classical disturbance temporal correlations absolute variation
2 site:arxiv.org quantum nondemolition repeated measurement convergence martingale Bauer Bernard filters occupation updates 2025
3 minimum expected total absolute increments martingale bounded variation optimal controlled martingales Bernoulli endpoint displacement variation
4 site:arxiv.org unambiguous reveal common probability mass overlap maximal coupling total variation Bernoulli split hidden Markov regeneration
5 site:arxiv.org minimal classical disturbance reproducing temporal correlations hidden Markov calibrated hidden variable sequential measurement contextuality cost
6 site:arxiv.org 2025 2026 quantum trajectories total variation martingale weak continuous measurement collapse posterior jumps
7 martingale transport minimal cost conditional marginal constraint absolute deviation repeated noisy observation strategic Bayesian persuasion splitting
8 site:arxiv.org textbook maximal coupling construction min total variation common part lemma coupling overlap probability identity Thorisson
9 site:arxiv.org optimal transport marginal martingale constraints Beiglbock Juillet theorem absolute difference minimum
~~~
