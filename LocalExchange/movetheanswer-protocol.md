# 79F · Can the same rule minimize the geometric error and the action moved between pads?

1 January 2027 UTC · [Source 04215aca](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/04215aca24e1b76018ad4bc6e65059f99f030f82) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis and closest results

Fix one preparation axis, then vary the analyzer setting independently. This reuses the angular probability of [79E](hiddenplans.md) with the roles of state and setting exchanged. Couple the deterministic assignments to the lossless two-pad receiver in [32F, Cost and equality](../Receivers/hemisphere-proof.md). One costly choice is marking an irregular answer region on a sphere. A different cost is the normalized action moved from one pad to the other. Test for the exact least squared affine residual for each upper budget on mean motion. Check whether the pre-transfer polarization needed for this saving is observable.

* The action endpoint and the completely aligned case are already in 32F. [Montina, Eqs. 10–13](https://arxiv.org/pdf/1206.2961#page=4), [PRL 2012](https://doi.org/10.1103/PhysRevLett.109.110501), gives the earlier cosine construction and communication in bits. [The earlier projective simulation bound](https://doi.org/10.1103/PhysRevA.84.060303) also concerns communication. Neither quantity counts redistribution between receiver pads.
* [La Cour, Foundations of Physics 2014, pp. 1060–1061](https://arxiv.org/pdf/2104.12801#page=3), [journal](https://doi.org/10.1007/s10701-014-9829-6), uses component thresholds and omits events with no or multiple crossings. Every trial counts here. [Puccetti and Wang, Thm. 2.1](https://doi.org/10.1214/15-STS525) and [the previous search](hiddenplans-protocol.md) cover the convex ordering method. Here there is a second objective and an independently measurable field direction.
* Searches include subsequent work on simulation, threshold receivers, projective measurement energy costs, contextuality, harmonics and fixed marginal couplings. No accessible match to this joint optimization located. This is a limited search, without a priority claim.

## Registered comparisons and checks

The quantum comparator for a pure two-mode photon gives the target labels. An ordinary wave produces two continuous shares. An exclusive classical receiver moving the full fixed unit into one arm is a distinct assumption. Use independent uniform analyzer choices, direct motion and the entire probability curve. Test the sharp weighted bound for every nonnegative relative price by taking a concave minorant, checking both endpoints and seeking the attaining ensemble. Also ask what happens under perfect input alignment, extra motion and exact relabeling. Avoid inferring a physical loss or a click from a least squares fit.

Before runs, set a $10^{-9}$ comparison between integration and the claimed optimum at randomly held prices and endpoint limits. Compare an independent discrete linear optimization over areas under hinge constraints to that bound to .001 at the finest spacing. Sample at least 100,000 direct trials per cut with seed 79006. Demand agreement of mean action and first moment to .006, include a price chosen after setting the grid, reverse an input direction deliberately, and keep the unaltered label statistics. Check selected settings for the ideal wave and one-photon controls. A rejection test must use an accessible field reading and an independently stated receiver hypothesis.

## Search log

~~~text
site:arxiv.org qubit Born model hidden variables hemisphere minimize action transfer between detectors fixed energy redistribution cost analyzer
site:arxiv.org measurement cost single photon projective qubit redistribution energy detector outputs classical simulation Born probabilities hemisphere model
site:arxiv.org cost of moving action between channels classical wave detectors model quantum mechanics threshold measurement Kochen Specker model
site:arxiv.org minimal cost simulation qubit measurement hemispherical model Montina 2026 channel communication Kochen Specker prior
site:arxiv.org spherical response harmonic least squares deterministic qubit classical model tradeoff convex order projection hemispheres
site:arxiv.org tradeoff cost simulating qubit measurement ontological models deterministic contextuality response minimum information bias outcome antipodal
site:arxiv.org weighted tradeoff optimal distribution indicator spherical caps first harmonics random sets fixed marginal maximal dependence common quantile convex order
site:arxiv.org single qubit projective measurements simulation tradeoffs channel coding optimally compressible classical protocol 2026 Leifer Kochen Specker
site:arxiv.org qubit polarization Malus classical field energy redistribution output channels absorption exact projects threshold quantum detector pulse redistribution single click
site:arxiv.org energy transfer during measurement one qubit two outcome measurement minimum cost measurement conserving energy projectors 2026
~~~
