# 58N · Does a consistent conditional description force a binary record?

31 December 2026 UTC · [Source 2f9a717](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2f9a717a9dff91d93da64df06928c44b6b439ee9) · [Plan](../RESEARCH_PLAN.md)

## Target

Use the single balanced late choice of [58M](earlierrecord.md), exposing the entire reserve to the same 80%-reliable binary probe. For every initial early share $x$ suppose the receiver has a response law $K_x$ on a sealed record. Is the conditional record given the later sign described by this same family at the updated early share? Impose independence of the unconditional earlier record from the later choice. Ask what remains of $K_x$ with endpoint calibration, with a bounded unbiased meter and with small inconsistencies. The primary measure of fractional action is mean twice the distance to the nearer endpoint on $[0,1]$. Seek a sharp bound at $x=1/2$ with uniform one-step total variation error. No repeated laboratory operations are assumed.

## Closest work

- [Bauer, Benoist & Bernard, Ann. Henri Poincaré 14 (2013), pp. 12–13 of manuscript](https://arxiv.org/pdf/1206.6045#page=12) identify the posterior weights as bounded martingales for repeated nondemolition measurements. [Bauer & Bernard, Eq. 3](https://arxiv.org/pdf/1106.4953#page=2) give the discrete updates. These supply the iteration. Here the unknown is an earlier receiver law compatible with just one later measurement on a family of inputs.
- [Gammelmark et al., Eq. 2](https://arxiv.org/pdf/1305.0681#page=2) and [Gough, Russian J. Math. Phys. 27 (2020), §1](https://arxiv.org/pdf/1904.06364#page=1) concern actual interventions and conditional probabilities. [Liu, Scarani & Bai, PRL 136 (2026), Thm. 1](https://arxiv.org/pdf/2502.10030#page=3) investigate equivalence of beliefs for retrodiction. Do not assume a normalized amplitude is sufficient for general retrospective inference.
- [IISc sequential detection lecture 15, §2.1, Eqs. 23–26](https://ece.iisc.ac.in/~parimal/2016/estimation/lecture-15.pdf#page=5) gives the posterior decision problem with a sampling price and concavity of the risk. Compare [Wald & Wolfowitz (1948)](https://doi.org/10.1214/aoms/1177730197) on optimal sequential tests. Credit standard stopping and decision theory. Test whether this determines an attainable stability limit for noisy earlier laws.
- Indexed web, arXiv and teaching materials, with partial forward coverage. No priority assertion.

## Checks before calculation

Compare the ordinary occupation mixture, deterministic continuous readout, a discontinuous response and a near-consistent three-valued meter. Check both one-step and repeated updates. Compute the worst fractional score independently using a constrained optimization over laws on a finite odds grid, refine the grid extent at fixed precision and compare direct stopping calculations. Include small and large errors, unequal starting shares and a deliberately incomplete check of the calibration family. Target $10^{-8}$ on reported central values. State separately which premise is a law about the detector, which can be tested, and what a finite set of experiments can exclude.

## Queries

~~~text
1 site:arxiv.org Bayesian sequential probability ratio test simple hypotheses posterior stopping risk optimal continuation threshold concavity cost discrete Bernoulli Wald Wolfowitz
2 site:arxiv.org Bayesian sequential testing binary hypothesis posterior odds Bernoulli threshold crossing sequential decision sample cost random walk Bayes risk explicit symmetric
3 site:arxiv.org quantum non-demolition repeated weak measurement martingale collapse probability Born rule conditional backward iteration posterior fixed point no signalling
4 site:arxiv.org operational no signaling later measurements derive probability rule convex linear early ensemble no signaling repeated weak probe martingale fair collapse
5 site:arxiv.org stability harmonic functions posterior martingale approximate fixed point stopping cost Bayesian hypothesis testing total variation binary decision early measurement
6 site:arxiv.org Bayesian persuasion posterior splitting absorbing binary beliefs optimal stopping family Bayes risk information minimizing sample cost value concavity
7 Bayesian sequential hypothesis testing concavity posterior probability continuation region two simple hypotheses proof lecture notes Bayes risk optimal threshold equation
8 Bayes Sequential analysis testing two simple hypotheses Bernoulli random walks threshold observations fixed sample cost Wald theorem DeGroot optimal stopping lecture PDF
9 site:arxiv.org quantum past state retrodiction contextual past quantum state collapse no signaling quantum instrument classical mixture earlier records Markov 2025 2026
~~~
