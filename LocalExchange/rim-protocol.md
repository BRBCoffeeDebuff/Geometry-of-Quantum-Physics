# 80P · Can finitely many extra states fit the whole return curve at 45°?

1 January 2027 UTC · [Source 99ad580a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/99ad580a36506f1dc003dfc1c1e41ee2a16742e2) · [Plan](../RESEARCH_PLAN.md)

## Originality check

Retain the sender, receiver and sign test of [80O](menucost.md). The fixed projection axis $a$ is public. Require the negative rate conditional on pure input $s$ to equal $[1-(s\cdot a)^2]/2$, including directions arbitrarily close to perpendicular. This is one family of matched tests. It does not require the entire post-intervention distribution.

* [80O and its literature review](menucost-protocol.md) use the finite covering bound of [Kostina and Verdú, Theorem 8 and Eqs. (61)–(63)](https://arxiv.org/pdf/1102.3944#page=6). That average permits codebooks failing the conditional requirement. [Montina, PRA 84 (2011)](https://doi.org/10.1103/PhysRevA.84.060303), [abstract](https://arxiv.org/abs/1110.5944), studies lower bounds for simulating channels and subsequent rank-one measurements. [Renner et al., supplement Theorem 1](https://arxiv.org/pdf/2207.02244#page=7) allow a different decoder. The angular cap and correlated arrow are specific to this question.
* [Massar et al., PRA 63 (2001)](https://doi.org/10.1103/PhysRevA.63.052305), [Theorem 1 and proof](https://arxiv.org/pdf/quant-ph/0009088#page=2), distinguish finite expected communication and uniform resource bounds in an entanglement simulation. [Castellano, Sekatski and Brunner, December 2026 manuscript, Theorem 1](https://arxiv.org/pdf/2610.19060#page=3) address finite average message dimension in higher dimensions. Our distinction is between fixed alphabet size and expected binary length for a restricted qubit score. No implication for higher dimensions.
* Searched angular quantization, nonuniform coverage, conditional distortion, thin spherical zones, simulation and average versus worst-case communication. No matching endpoint test located in the sample. A new application of standard covering arguments is possible, with no priority assertion.

## Before calculation

For the ideal ignored north projection compare the full conditional curve with a bounded number of messages per arrow. Below 45° the reachability constraint already fails near perpendicular inputs. At equality, try to prove or disprove finite attainability by counting the missed fraction in an equatorial band of half-width $h$ in axial cosine. A saturating finite code at 45° refutes the proposed obstruction. Check every larger cap, unbounded messages, shared randomness and omission of inputs near the critical direction. Explicitly charge the use of the preparation and target law.

Compare band integrals by two different coordinate systems, keep a conservative analytic subregion bound and refine a lower sum. Use $M=3,h=.04$ for the prospective contrast if a bound survives. Design at total bias one eighth of the certified separation and use a two-sided comparison of the two one-sided risks, each below .001. Report the calibration burden. Check finite and variable length constructions in at least 180,000 direct trials per case with seed 80016, negative rate tolerance .006, including perpendicular, aligned, oblique and a held-out axial cosine .17. Include 45°, 46° and a deliberately truncated variant. Numerical evidence cannot establish the universal claim.

## Search log

~~~text
site:arxiv.org classical simulation qubit finite memory exact angle profile conditional prepare and measure bounded disturbance Bloch sphere moving hemisphere profile conditional cost
site:arxiv.org "qubit" communication simulation classical channel one bit "shared randomness" conditional measurement directions continuous preparation projective dephasing
site:arxiv.org finite classical communication qubit exact correlated source variable side information lower bound continuum of states angular sharpness discontinuity hemisphere support simulation
site:arxiv.org finite direction quantization conditional excess distortion sphere asymptotic singularity tangency logarithmic bound continuous integration
site:arxiv.org finite codebook angle quantization worst case probability outage beamforming correlated side channel instantaneous angular errors circular nonuniform source density singularity
site:arxiv.org spherical caps small angle crossing tangent intersection singular area derivative angular estimates sphere circle strips finite union covering
site:arxiv.org "ontological models" qubit preparation information "Kochen Specker" exact simulation hidden variable angular bounded update single qubit sequential probabilities
site:arxiv.org simulation qubit "finite" "hidden" extra information epistemic models exact communication conditional Montina theorem memory
site:arxiv.org planar quantum protocols qubit simulation "one bit" shared randomness equatorial qubit Schlosser Kleinmann continuum preparations exact simulation 2026
site:arxiv.org finite coding alphabet impossibility uniform sharp pointwise conditional fidelity threshold phase loss estimate atan projection sphere source distortion
site:arxiv.org quantum measurement disturbance exact simulation continuous ontological hidden variables quantum channel finite information Markov process angular bound sphere Bloch cosine sequential measurement
site:arxiv.org lower bound scalar quantization uniform intervals one-dimensional second moment n squared Voronoi nonuniform lower bound Zador
site:arxiv.org lossy compression pointwise variable distortion balls variable radius one shot covering theorem source dependent distortion function maximal error probability side information
site:arxiv.org channel simulation "conditional" "finite" classical messages shared randomness exact average fidelity quantum simulation qubit distortion
site:arxiv.org "qubit" "one-bit" prepare and measure shared randomness cosine conditional simulation angle communication 2026
site:arxiv.org "spherical" intersections of zones near tangency sphere thin band width area square root cap asymptotics
site:arxiv.org Riemannian Morse critical point density square root arcsine distribution tangency area sphere latitude
site:arxiv.org "Kochen-Specker model" extra preparation information measurement disturbance finite memory projective channel survival angular hidden Markov
variable communication finite expected length exact simulation classical qubit hidden variables protocols Brassard Cleve Tapp entanglement finite expectation vs worst case bit length intervals dyadic refinement
site:arxiv.org "expected" "simulation" exact qubit classical resource finite average bits unbounded worst case Massar Bacon Cerf Cleve 2001
site:arxiv.org exact simulation continuous probability classical communication average bits finite expectation variable length simulation rejection sampling prefix agreement angle precision quantum correlations
~~~
