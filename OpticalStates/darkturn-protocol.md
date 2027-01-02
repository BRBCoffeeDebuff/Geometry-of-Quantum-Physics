# 49J · How sharply must a local reader respond near darkness?

30 December 2026 UTC · [Source 8776446](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/877644610430ed1ba16dad3485a9596a95c6ce4b) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Use [49F's zero](localdial-proof.md) in [49C](phaseprice-proof.md) at phase zero. At the first two analyzers compare offsets 0 and $h$, 0 and $-h$ respectively, with the third fixed. Record the probabilities of three minus signs on all four settings and the unconditional third minus probability. Ask if the change of hidden response per radian must diverge. Use the [49I statistical distance](dialrate-proof.md) but allow arbitrary shared support and arbitrary private randomness, no antipodal condition. Look for a finite-data inequality using square roots of the four probabilities and the factorization of a product at opposite corners. Test sharpness for those five readings alone. A common law on other angles or the full table requires separate evidence.

## Nearest work

* [Communication complexity lecture notes, Lemma 12.3](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/lectures/l12.pdf#page=2) prove a cut-and-paste identity for Hellinger affinities of transcript distributions in a private-coin protocol. The common product on the diagonals is the same algebra. Here the measured quantities are event probabilities after averaging the instructions, with an additional restriction on each local response under a dial change.
* [Šafránek, Theorem 1, Eq. 13](https://arxiv.org/pdf/1612.04581#page=4), [published](https://doi.org/10.1103/PhysRevA.95.052320) and [Seveso et al., Proposition 3](https://arxiv.org/pdf/1906.06185#page=5), [published](https://doi.org/10.1088/1751-8121/ab599b) explain how second derivatives at vanishing probabilities enter metric and Fisher information limits. [Further work on changing rank](https://doi.org/10.1103/PhysRevA.106.022429) deals with estimation bounds. Our observable need not be differentiated.
* [49F](localdial-proof.md) excluded finite decompositions even with no speed cap and certain differentiable infinite families. [49I](dialrate-protocol.md) surveyed symmetry and response restrictions. Look for a quantitative finite rectangle obstruction to bounded speeds even for unknown nondifferentiable responses. Selected accessible texts and citation searches only, priority unresolved.

## Comparison and controls

Use full analytical probabilities and complex channel propagation, compare to $10^{-10}$ absolute including held-out $h=.043,.127,.51$ radians. Vary $h$ down toward zero with cancellation-aware arithmetic. Compare replacement fractions 0, .000002, .0001, .01. Try to attain the sharp order for the five probabilities and deliberately break a proposed unrestricted-locality interpretation. Include arbitrary product mixtures to check signs. Do not use a continuum extrapolation as a proof.

As a single precision example use $h=.1$ and unit speed at independent .90 efficiency. Give a confidence rule retaining every launch including misses. Use simultaneous .01 family error and explicit absolute systematic budgets. Compare the resulting burden with [49I](dialrate-check.md). Other angles, speed bounds and visibility choices are explanatory and do not add confirmatory tests.

## Queries

~~~text
1 hidden variable local response speed Bell correlations statistical distance zero probability mixed derivative Hellinger individual outcomes Lipschitz constraints
2 site:arxiv.org quantum correlations zeros probability forbidden events continuity constraints response variable hidden shared probabilities Hardy geometry mixed derivative nonnegative factorization
3 site:arxiv.org Fisher information zeros probability classical distributions square root amplitude Lipschitz nonregular singular statistical model vanishing outcomes Hellinger smoothing
4 site:arxiv.org hidden variables smoothness analytical no go classical nonnegative decomposition local correlation zeros Fisher metric conditional distributions behavior at zeros
5 site:arxiv.org Fisher information rank change discontinuity zero probability classical fidelity discontinuity quantum measurements Safranek hessian vanishing eigenvalues
6 site:arxiv.org information geometric model latent variable Fisher observed conditional mixture missing information singular Fisher zero probability mixture observed score matrix
7 site:arxiv.org Cauchy Schwartz Bell constraints probabilities zero local hidden variables correlations inequalities shared randomness nonnegative rank simulation classical probability smooth discrete shared latent variables
8 site:arxiv.org derivative Hellinger differentiability in quadratic mean score vanishing density DQM Fisher mass zeros Pollard
9 site:arxiv.org Hellinger differentiability Fisher information loss statistic score Pollard 2011 DQM assumptions vanishing probabilities
10 site:arxiv.org singular statistical models limits rank changing Fisher information Hellinger metric 2025 2026 discontinuity finite differences Hessian probabilities quantum estimation
11 site:arxiv.org hidden common randomness Hellinger inequalities independent product distributions cut and paste rectangle approximate information complexity
12 site:arxiv.org communication complexity "cut-and-paste" Hellinger distance rectangle property private coins Bar-Yossef Jayram Kumar Saks FOCS lemma standard
13 site:arxiv.org "cut-and-paste" Hellinger lemma information complexity disjointness 2025
14 site:arxiv.org Hellinger based inequalities Daskalakis Pan square roots probability product corner observed cells rectangle information complexity cut and paste local randomness
15 "Cut-and-Paste" "Hellinger" communication complexity lemma transcript rectangle disjointness pdf Braverman 2013
16 "cut and paste" Hellinger distance communication complexity total AND information complexity arxiv Joshua Brody pdf
17 arxiv communication complexity information complexity and disjointness Braverman Rao Weinstein Hellinger distance transcripts lemma
~~~
