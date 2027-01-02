# 90U · What can two on/off detectors say without a known response curve?

2 January 2027 UTC · [Source 09a04661](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/09a04661322d86cf729d26b9c8bf91d964a81e74) · [Plan](../RESEARCH_PLAN.md)

## Candidate distinction

Take the two settings of [90T](dimexit.md). In the direct setting attenuate only the first arm. Use identical on/off counters with unknown monotone response to integrated energy and independent noise conditional on the inputs and that common response. Can one classify **all** four direct probabilities and the difference click rate? Include an unknown hard threshold, arbitrary intensity variation and a threshold that changes jointly. Look for a failure with unequal responses or correlated noise.

## Originality checkpoint

* [Jacques et al., manuscript §III, pp. 2–3](https://arxiv.org/pdf/2011.12664#page=3), following [Grangier, Roger and Aspect, EPL 1, 173 (1986)](https://doi.org/10.1209/0295-5075/1/4/004), use anticorrelation and a separate interference experiment. The equal-input split of the semiclassical comparison is explicit. Here arbitrary paired classical waves enter a late choice. No use of fair sampling or prior known path balance.
* [Sperling et al., PRL 118, 163602, (2)–(7)](https://arxiv.org/pdf/1701.07640#page=2) and [Bohmann et al., manuscript (4)](https://arxiv.org/pdf/1905.12645#page=2) treat multinomial mixtures and positive association for one split classical input. Unequal path energies with arbitrary correlations break that simple argument.
* The repository already uses the same attenuation scale in [60Y](angles-filter.md) and [90C](quarterflags.md) with two phase or several direction settings. [61D](ordering.md) and [90J](README.md#research-record) show the danger of waveform-sensitive counters. Retain only the exact feasibility problem for one direct pair and one monitored output with just two choices. Accessible preprints, indexed journal material and existing citation chains do not establish priority.

## Predeclared checks

Let $t$ be intensity transmission in the first direct arm. Use $t=.16$ for the experiment. Derive the critical transmission. Test necessity on arbitrary waves, multi-step responses and held-out smooth ones, and sufficiency by physically constructing threshold mixtures for 2000 random tables. Challenge the threshold on each side and check a deliberately mismatched or correlated receiver. Tolerance $10^{-8}$, seed 90021.

Use the equal one-photon superposition with the same photon-number mixture, common efficiency .8 and false probability .001 as 90T. Improve difference probability to .001 and hold out .01. One linear comparison only, first-only rate less the difference rate, ten times the direct coincidence rate and .025 times the direct blank rate. Allow .003 total upward bias, one-sided risk .005 and two million independent launches per setting. If the inequality is invalid explain why and do not issue a rejection rule. Keep no-click, single, double, erased and late outcomes. No test assumes a fixed quantum of energy per click.

## Search log

~~~text
classical threshold detector attenuation interferometer anticorrelation dark output test single photon attenuation filters Grangier semiclassical models
site:arxiv.org classical threshold model single photons anti correlation interference delayed choice attenuation dark detector La Cour inequalities
light nonclassicality unbalanced detectors monotone response classical anticorrelation inequality matched detectors attenuation probabilities coincidence cavity splitter
site:arxiv.org unbalanced beam splitter monotonic detector click response nonclassical anticorrelations Chebyshev inequality detector independent classical light
site:arxiv.org quantum foundations interferometer triangle inequality classical light particle wave indivisibility path attenuation detector clicks common threshold model wave dark port
site:arxiv.org complementary wave particle duality single photons attenuation unequal beam splitter anticorrelation delayed choice detector threshold loophole classical waves
~~~
