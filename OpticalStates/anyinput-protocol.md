# 59E · One meter before the input is known

31 December 2026 UTC · [Source 65b888f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65b888f1004ff091e286b48dbd7dbee89d2341cd) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Take one positive diagonal instrument independent of the input with the same pair coherence $C$ for every pair. Minimize its worst expected squared change of shares over all input distributions, including lower-dimensional faces. Compare the result with dividing that cost by the complete-reveal cost of the same input before taking the worst case. Can either choice restore unique whole-path revelation? The issue is important because [59D](shortlist-proof.md) optimizes for a known uniform input. Assume the prior can be used for scoring a record afterwards.

## Prior work and limits

- [D’Ariano, Sacchi & Kahn, PRA 2005, Theorem 1](https://arxiv.org/pdf/quant-ph/0504048#page=2), [DOI](https://doi.org/10.1103/PhysRevA.72.032310), connect minimax discrimination to a prior attaining equal conditional success. Our adversary chooses the distribution used in a nonlinear posterior variance, and all report amplitudes must retain the chosen coherence.
- [Polyanskiy & Wu, manuscript, §2, maximal correlation discussion](https://arxiv.org/pdf/1508.06025#page=5) relates chi-square contraction to normalized variance explained for the best scalar function. Here we take a ratio of sums over all coordinate indicators. These criteria agree on two alternatives. [Kairouz, Bonawitz & Ramage, ICML 2016, §3](https://arxiv.org/pdf/1602.07387) compare randomized responses for estimating an unknown distribution given privatized data. Our input distribution is used for scoring after one report and we impose no privacy budget.
- The known mask decomposition and fixed-input extremal bounds are in [59D](shortlist-protocol.md). Looked for subsequent work on subset designs, universal discrimination and worst-case channels. Indexed search and selected open manuscripts only. No claim of priority.

## Test

Keep the one-time control and vary only the criterion. Compare the fixed full reveal, masks and at least one meter with unequal likelihoods. Try for an exact worst case for three paths, then check higher dimensions without presuming that the same argument closes. Check faces and asymptotically dark inputs as well as balanced ones. Evaluate with direct likelihoods, independent prior grids and held-out cases at four and eight paths. Require $10^{-9}$ agreement in finite identities, report grid bias and gaps in bounds explicitly. No new randomness or fitted constants.

## Queries

~~~text
1 site:arxiv.org minimax channel design posterior variance symmetric alpha subset channels optimal local differential privacy worst case prior conditional mean squared error subset selection
2 site:arxiv.org universal minimax quantum measurement equiangular states input prior purity collision entropy minimax discrimination equidistant states subset state exclusion symmetric
3 site:arxiv.org extremal channel quadratic mutual information binary erasure q-ary input symmetric channels uniform subset list channel Bhattacharyya
4 site:arxiv.org universal prior strong data processing coefficient Chi-square contraction erasure channel most noisy alpha posterior variance maximal correlation
5 site:arxiv.org worst prior minimax unambiguous discrimination state exclusion universal least informative measurement worst case channel subset ambiguous answers randomized response
6 site:arxiv.org combinatorial batch designs worst case variance unbiased subset randomized response local privacy minimax estimation discrete distribution symmetric extremal
~~~
