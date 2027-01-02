# 92O · Can two coordinated thresholds extend to three ports?

2 January 2027 UTC · [Source 49b3e376](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49b3e37638aea001208d072e0b20a1a80e89ce88) · [Plan](../RESEARCH_PLAN.md)

## If the meters can agree on their thresholds in advance

Keep [92N's divisible pulse](capwaves.md). At given incoming brightness $w$, a station receiving net fraction $t$ marks with the calibrated marginal probability $\min(1,tw)$. Allow arbitrary common instructions between detectors, even depending on $w$ as long as the conditional calibration holds. The brightness law is unchanged across random settings. First try two complementary thresholds for the full attenuation range. Then send the light to three simultaneous outputs. Compare the probability of at least one mark in a uniformly chosen pair to single-station data at several other transmissions. Seek a sharp inequality with no brightness fit. Test an ordinary coherent laser as well as the almost-single source.

## Provenance

* [30N](../Absorption/locality-proof.md) and [66X](tapefficiency.md) give the known half-input conflicts and complementary pair for a single excitation with reused response at equal local fields. [Puccetti and Wang, Prop. 3.2](https://arxiv.org/pdf/1512.03232#page=14) treat pairwise maximal negative dependence, with Dall’Aglio's characterization. [McNeil and Nešlehová, Prop. 3.2](https://arxiv.org/pdf/0908.3750#page=11) supplies the two-station simplex example. These are prior. The question is whether an observable constraint persists with an arbitrary continuous source distribution and a **calibrated** conditional marginal. Nearby work includes the fixed-sum constructions in [arXiv:2309.17346, §3](https://arxiv.org/pdf/2309.17346#page=10).
* [Sperling et al., Eq. (2)](https://arxiv.org/pdf/1701.07640#page=2) compare with a mixture of multinomials at a multiplexed detector. The present null allows correlations conditional on field strength and restricts response to a particular function. Check explicitly whether an ordinary laser violates it. A violation by a laser disqualifies the test as a general witness of quantum light.
* Screen included accessible originals, earlier references and later work. No claim of priority for the resulting comparison.

## Design

Use a fair random pair of the three equal ports at common efficiency .90. Retain all three bits. Record any hit within the selected pair. On separate launches use one station at transmission .90 or .45 with probabilities 1/3 and 2/3. Primary source is an ordinary coherent pulse with mean 3 in photon units, independent dark probability $10^{-5}$ per gate. Hold out the [92N](capwaves.md) source, exact one, two and higher number states. A single illuminated input with vacuum elsewhere. Include vacuum, losses, unobserved stations and coordination. Use 200,000 independent launches on each side of the comparison. Require the empirical excess above the proposed upper limit to exceed two adverse .001 allowances plus independent bounded-variable sampling margins at total risk .005. Missed comparison trials are scored against rejection. Separately test the ideal one-excitation case across all physical splits using the established efficiency criterion.

Use direct number routing, explicit couplings, linear programming and quadrature to tolerance $10^{-8}$. Test at least one broken calibration and the counterexample with correlated thresholds. Seed 92015.

## Search log

~~~text
pairwise countermonotonicity joint mixability heterogeneous uniform random variables at most two nondegenerate distributions Dall'Aglio exclusive risks Frechet bounds
multipartite Bernoulli variables minimal pairwise coincidences given identical marginals joint mixability lower bound Fréchet extremal negative dependence exchangeability
noncontextuality single photon local detector model optical classical waves multiple outputs shared randomness threshold anticorrelation attenuated detector efficiency
pairwise countermonotonicity nondegenerate incompatible lower Frechet marginals mutually exclusive theorem pairwise countermonotonic Wang Wang Puccetti risk complete mixability d 3
identical events lower bound sum pairwise intersections Dawson Sankoff bound inclusion exclusion vertex probability detector contextuality single-photon path 3 detector coincidences
occupancy negative dependence detector efficiency click counting classical light binomial quantum subbinomial Sperling three arms saturation threshold multiphoton split nonclassicality
classical threshold mixture uniform uniform threshold correlated three detectors negative dependence sum Bernoulli photon beam splitter pulse pair correlation conditional marginals Jensen inequality union probabilities
~~~
