# 60Y · Why can a dimmed field force clicks at other settings?

31 December 2026 UTC · [Source 7604955c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7604955cf69301d92519f07bc2e9765ead35658d) · [Plan](../RESEARCH_PLAN.md)

## Candidate comparison after the search

[60X](filters.md) identified a three-term inequality for classical intensity ordering at 17% and 50% transmission. Derive it geometrically without a table search. Quantify what happens if the analyzer axes and attenuations are imperfect. Find whether the factors and transmission limits can be tightened holding the other terms fixed. A counterexample remains useful.

## Nearby work

- [60X's literature log](filters-protocol.md) includes polarizer and sampling tests. [Larsson, Eqs. 40–42](https://arxiv.org/pdf/1407.0363#page=25), [J. Phys. A 47, 424003](https://doi.org/10.1088/1751-8113/47/42/424003), reviews the separate no-enhancement hypothesis. Here a power inequality links **different directions**, where simple removal of an analyzer is not the operation.
- [Rosset et al., Definition 1 and Eqs. 6–11](https://arxiv.org/pdf/1203.0911#page=2), [PRA 86, 062325](https://doi.org/10.1103/PhysRevA.86.062325) and [Morelli et al., Eqs. 1–5](https://arxiv.org/pdf/2202.13131#page=1), [PRL 128, 250501](https://doi.org/10.1103/PhysRevLett.128.250501) treat imprecise quantum measurements. See also [Moreno et al., abstract, v2](https://arxiv.org/abs/2606.20396), 2026 preprint. Our classical null permits discontinuous thresholds, so a small movement in power does not guarantee a small probability change.
- [Zhang, Glancy and Knill, Eqs. 16–17](https://arxiv.org/pdf/1108.2468#page=7), [PRA 84, 062118](https://doi.org/10.1103/PhysRevA.84.062118) give the product-of-factors test with memory. [Wills et al., §II](https://arxiv.org/pdf/1709.04078#page=4), J. Res. NIST 125 (2020), treat test supermartingales. Use these established techniques for a narrower physical null. Indexed search including later work, no priority claim.

## Frozen confirmation design

Nominal transmissions 0.16 and 0.49, otherwise full. Allow absolute pairwise overlap of A axes in Stokes coordinates up to 0.02, path throughput within ±0.5% **relative** of each intended level after common scaling, and an additional conditional mean bias of at most 0.00002 on the signed trial score. Keep the optical benchmark and gates of [60X](filters.md). Independently randomize the three terms in order with probabilities 0.4, 0.4, 0.2. Score a coincidence as +1 in the first, −1 in the others. Score zero otherwise, and −1 for missing trials. Use the product of $(1+0.065 X)/(1+0.065\times0.00002)$, reject at 200 after two million pumps. Compute fixed-size power for the original, brighter and dimmer cases and compare a simulation, allowing five sampling standard errors plus 0.0002. Check geometric inequalities through random and extremal controls including above-limit filters. Numerical tolerance $10^{-10}$.

## Search log

~~~text
site:arxiv.org geometric inequality local monotone polarimeter polarization intensity threshold EPR fair sampling double detections Malus law octahedron three orthogonal axes no enhancement
site:arxiv.org physical classical detector probability polarization thresholds transmission attenuation 17% Malus cubic axis three bases Bell experiments double-click monotonicity no fair sampling inequality
site:arxiv.org 3−2√2 polarization optical intensity ratio 22.5 degrees three mutually unbiased detector threshold local hidden variables Malus
site:arxiv.org redundant polarizers enhancement fair sampling threshold intensity optical fields local realism Clauser Horne coincidence correlations three settings pulse experiments
site:arxiv.org entanglement analyzer calibration uncertainty misaligned reference bases qubit measurement errors witness angle Robust Morelli Rosset optical
site:arxiv.org polarization threshold arbitrary response spheres spherical codes polarization optical local hidden variable detectors faked state efficiency relative probability nonclassical discrimination bright light
site:arxiv.org randomized settings finite statistics Bell trials test martingale probability based ratio Gill Elkouss Bentkus memory effects point null p value prediction based ratios Zhang Glancy Knill win per trial no postselection
site:arxiv.org test supermartingales betting factors Zhang Knill Bernoulli mean bounded exponential evidence Bell experiments adaptive randomized design detector loophole statistics
site:arxiv.org Rosset imperfect measurement setting Morelli imprecise measurements robust entanglement witnesses precise errors bounds 2025 2026 calibration device correlations
~~~
