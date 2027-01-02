# 86P · What is the smallest splitter menu that can exclude four shared instructions?

2 January 2027 UTC · [Source 86d73b5d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/86d73b5d8f82921de5d3d18d1b4ff63b1922676e) · [Plan](../RESEARCH_PLAN.md)

## Prior work and gap

For a finite menu of complementary powers, given both monotone aggregate marginals and zero doubles, classify the least number of common labels. Assume conditional independence and at least one monotone local response at every label. Seek a robust sufficient rejection rule at nonzero double rates. Compare [86O](ninecuts.md), which can become vacuous when only a few settings are available.

* Gallai's theorem for closed intervals is stated in [Kaiser, p. 195](https://doi.org/10.1007/PL00009315) (Discrete & Computational Geometry, 1997). The minimum number of points hitting every interval equals the maximum number of pairwise disjoint intervals. Credit this standard combinatorial result.
* [Cohen, Fried & Weiss, Theorem 11](https://arxiv.org/pdf/1805.07535#page=6), 2018 manuscript, and subsequent [Artificial Intelligence work](https://www.sciencedirect.com/science/article/abs/pii/S0004370224000225) optimize finite approximations of distribution functions. Here the distribution itself can be chosen. The step values have to serve two detectors and there is a joint error table. [45L](../OpticalStates/onecut-proof.md) treats nonmonotone exact exclusion codes. [86N screen](fewthresholds-protocol.md) covers finite resource and optical comparisons.
* Searches by interval packing, restricted distribution support, common randomness, finite approximation and detector efficiency, with backward and forward references where indexed. Abstracts and selected passages only. No claim to priority for the interval or approximation results.

## Comparison fixed in advance

Use one photon at matched efficiency 95% as design target. Find a minimal set of interior cuts for four labels, maximizing the minimum separating probability gap, including the two margins to zero and one. Test with the same source errors as [86O](ninecuts-protocol.md) (0.001 pair, dark probability 0.0001 per end). Use $t=1/3$ for a fixed threshold on conditional response in a robustness bound. Bound both ends of the A-only rate and upper probabilities of neither and both by simultaneous one-sided exact binomial limits at total level 0.01, allowing 0.001 more absolute bias per field. Primary 10,000 independent triggers per setting. Reject if four required ranges are disjoint and internal even after errors. Report a sufficient size for 99% power. Include lower loss, boundary efficiency, dropping a cut, touching intervals, false positives on nonmonotone responses and irregular settings. Check the combinatorial reduction by independent feasibility search over small label patterns, not using the greedy answer. Seed 8616. Tolerance $10^{-8}$.

## Search log

~~~text
site:arxiv.org Gallai interval piercing disjoint intervals minimum hitting set greedy proof intervals closed packing
site:arxiv.org "interval stabbing" monotone thresholds common randomness discrete measure support constraints minimum support finite distributions cdf inequalities
site:arxiv.org order constrained distribution finite support Kolmogorov distance bands optimal approximation few atoms CDF quantization
site:arxiv.org "shared randomness" "interval" discrete simulation monotone thresholds distribution minimum number of points probability
site:arxiv.org "nonnegative rank" zero pattern monotonicity nested rectangles triangular matrix covering robust fooling set approximate zeros
site:arxiv.org finite shared randomness threshold anticoincidence hidden variable detectors beam splitters "efficiency" finite settings monotonic
site:arxiv.org correlated sampling monotone marginal approximation common randomness finite entropy exact Bernoulli noncommunication local simulation probability threshold intervals
site:arxiv.org detector efficiency threshold dimension witness number hidden states robustness random seed common label number settings
site:arxiv.org "optimal approximation" probability distribution "Kolmogorov" discrete support finite support CDF points one sided Kolmogorov
"minimum number of atoms" "p-box" discretization cumulative distributions support step distribution approximation finite intervals
"Gallai" "intervals" piercing theorem disjoint intervals greedy right endpoints site:arxiv.org
"Kolmogorov" "support" discrete approximation consecutive points optimal distribution coarsening follow up approximation
site:arxiv.org "Gallai's theorem" intervals "piercing" exact theorem number families intervals leftmost ending
site:arxiv.org non-increasing distribution order support minimization p-box probability masses upper lower bounds staircase minimum number intervals
site:arxiv.org "optimal approximation" "Kolmogorov" one sided discrete random variables Cohen Beck lazy algorithm
"Gallai" "piercing" "intervals" maximum packing disjoint equal theorem interval graph piercing theorem 1
"Gallai" "intervals" "transversal" disjoint matchings equal Tardos Kaiser theorem intervals on a line proof
"An optimal approximation of discrete random variables" Kolmogorov distance support follow up Cohen optimal DOI uncertainty AAai
"Optimal Approximation of Random Variables" Kolmogorov One sided greedy algorithms Schmay Beadle discrete
~~~
