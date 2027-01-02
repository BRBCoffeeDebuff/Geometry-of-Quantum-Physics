# 91B · How wide can irreversible payments get after the mark?

2 January 2027 UTC · [Source adef78aa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/adef78aa6aee656fbcf233e75810c30cd06bc29e) · [Plan](../RESEARCH_PLAN.md)

## Question

Can monotone, irreversible payment **in real time** defeat [91A](threeaverages.md) without reducing any earlier load? Keep uniform trigger $T$, initial reserve $1-T$, and mean delivered energy $x$ at every prefix $x$. Permit an initial jump between a preset minimum and one at the mark and a continued filling rate between zero and $\gamma$ per unit of subsequent illumination. Require one common causal history for all shutters. Seek the largest full-exposure variance and whether one device works for every endpoint.

## Prior screen

* [90P](beforetheend.md) and [90Q](unannounced.md) analyze section bounds, maximal quantile sums and common histories. [Boza, Křepela and Soria, manuscript Theorems 1.1 and 2.10](https://arxiv.org/pdf/2103.04292#page=1) extend Lorentz and Gale–Ryser. [Puccetti and Wang, Statistical Science, Thm. 2.1](https://arxiv.org/pdf/1512.03232#page=8) treat comonotone bounds. Those rearrangements alone do not account for a jump confined to each trial's own mark plus the prohibition on filling earlier. [De Klerk and Laurent, §1.1](https://arxiv.org/pdf/1811.05439#page=3) describe the general dual majorant technique.
* Search covered scheduling with release times, convex ordering, detector pileup and majorization. [The 90Z screen](firstbill-protocol.md) covers fixed energy thresholds. The issue is a single continuous illumination after a mark, without a second input photon or postselection. I found no identical extremizer in this limited search. No priority inference.

## Controls and comparison before computation

Compare ordinary unit absorption at one uniform temporal bin, the proposed causal device, and an explicitly interrupted receiver whose physical flow at a trigger is blocked thereafter. Use a quantum input of one narrowband photon and a uniform temporal envelope in energy coordinates. Record the tag, prompt transfer and final load separately. Keep the supply at most one per incoming unit after the jump. Try $\gamma=0,.2,.5,1$ and a strictly positive initial transfer floor. Verify subgroup bounds via a separate time-cell linear program and mesh refinement, direct quadrature and simulation. Include an example with later release from a hidden buffer that violates the rate premise. Hold out .35 minimum and .8 rate. Analytic checks at $10^{-8}$ separately from grid errors. Seed 91002.

Primary observable is mean final energy minus energy committed at the mark for a full pulse. Require a causal tagged integrator capable of measuring that increment, with .02 total upward error, 2000 independent trials and one-sided .005 risk. The null is an immediate fixed transfer without further uptake. An upper bound on variance alone never predicts a positive result.

## Search log

~~~text
maximizing variance terminal process bounded increasing rates given mean flow time random start convex ordering extremal process comonotone rearrangement majorization maximal variance energy schedule
site:arxiv.org optimal convex order bounded process random start terminal distribution given marginals extremal comonotonicity rearrangement variance
filling matrix prescribed column sums monotone mask row sums largest variance scheduling release times majorization Lorentz Ryser continuous theorem bipartite capacity
site:arxiv.org bounded support process cumulative increasing prescribed mean schedule supply chain deadline optimal transport convex order maximizing spread average area random times
threshold detection photon post trigger absorption energy continued calorimetry integration after click detector pileup detector timing energy resolution pulse monotone capture
~~~
