# 78D · Can one random dimming step protect the test when thresholds change order?

1 January 2027 UTC · [Source 6d3d879e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6d3d879e0cff71dd897a63f9507eea52d9cc9697) · [Plan](../RESEARCH_PLAN.md)

## Claim

Allow the identity of the easiest or hardest counter to change arbitrarily from trial to trial, before the controls. Assume the largest positive threshold is at most 1.001 times the smallest. Retain [78A's mixer and action rule](threeports.md), all internal modes and no bound on input brightness. After commitment flip an independent fair coin to choose power transmission 1 or $20/21$ uniformly across all inputs. Can the sole-report probability still be bounded below the single-photon reference with no dependence on the absolute level of the thresholds? Try to bound the effects of mismatch separately for a narrow spectrum of the incident coherence matrix and one with a larger range. Seek a precision requirement on the mixer setting law.

## Prior results

* [30O](../Absorption/shuffle-proof.md) already uses log-uniform attenuation to hide a small relative power error. [76V](betweenlines-protocol.md) considers random offsets and [Jacques and Cambareri, p. 10](https://arxiv.org/pdf/1607.00816#page=10), [Information and Inference](https://doi.org/10.1093/imaiai/iax004), already give the two-offset quantization identity. Here try just two physical transmissions in a threshold test where the source can concentrate arbitrarily close to a discontinuity.
* [Dunkl et al., Remark 4.4 and Fig. 2](https://arxiv.org/pdf/1010.4189#page=9), [Linear Algebra Appl.](https://doi.org/10.1016/j.laa.2010.12.003), recall the one-dimensional spline density of Hermitian quadratic forms on a complex random ray. The elementary triangular law in dimension three is prior geometry. Use it to relate unequal thresholds to an equal comparison rather than assuming a smooth incident ensemble. [78C](lastlamp-protocol.md) screened detector mismatch and [78A](threeports-protocol.md) the diagonal orbit. Searched dither, concentration functions and optical controls across open texts and indexes. No priority assertion.

## Decision

For a one-photon state of arbitrary direction take .95 uniform reporting efficiency before the additional attenuation. Include the lost counts. Nominally require .005 maximum harmful-event probability per launch conditional on previous trials on each side. Allow .001 separate joint calibration risk and .001 sampling risk. Use 8,192 scheduled launches, score exactly one report, no postselection. Use the median-threshold replacement bound from the narrow versus broad split if it works. Target .95 power. Other dimming choices diagnostic only.

Check spectra around degeneracy, at the proposed split and far away, random threshold permutations, equality, single-control failures and a switch leak. Use complex QR propagation and independent integration over the simpler marginal. Check exact calculations to $10^{-8}$, mesh and sample errors separately. Seed 78004.

## Search log

~~~text
common random attenuation log uniform threshold uncertainty sensor array equal thresholds mismatch optical detectors dithering window probabilities energy detection
site:arxiv.org random dithering common thresholds mismatch one-bit quantization dither probability crossing perturbation stability bounded norm
site:arxiv.org photon detector random attenuation efficiency mismatch threshold photons random choice transmission gains detection response monitoring classical fields
optical measurement threshold drift shared attenuation log uniform random gain photon counting dither detection mismatch random matrices threshold crossing
site:arxiv.org randomized quantizers dither minimum error discrete uniform shift total variation concentration interval uniform random translation log scale invariance
common logarithmic dither finite levels optical energy threshold mismatch uniform attenuation gain randomization hardware histograms
Lévy concentration function optimization geometric distribution optimal placement equally spaced points maximum mass every interval probability mean decreasing payoff
probability measure concentration function interval bounds maximal expectation decreasing function discrete uniform lattice Rogozin distribution quantile atom allocations
site:arxiv.org random attenuation threshold photon detector response varying efficiencies cross over finite gain discrete dither probability step
site:arxiv.org 2025 one bit dither error tolerance threshold mismatch common dither uniform probability interval measurement comparison robust embedding
site:arxiv.org Hermitian numerical shadow three dimensional diagonal density B spline maximum 2 random pure state numerical range distribution expectation values
site:arxiv.org changing threshold discrete dither one bit concentration smoothing random projections offsets distribution uniform bounded
optical common attenuator two levels unequal thresholds unfair sampling detection efficiency balance classical wave single photon beam splitting dither threshold detectors
~~~
