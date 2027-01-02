# 91M · Does the four-phase obstruction force a measurable excess return?

2 January 2027 UTC · [Source f6500df2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f6500df25e494686c51678811b9602626dabbb3a) · [Plan](../RESEARCH_PLAN.md)

## Finite margin for one receiver

[91L](pairedflashes.md) proved strict exclusion by exact rigidity and compactness. Does a **fixed distribution of test times** make the four-port return strictly larger than .25 by a specified amount at $A=.60,T=1.65$? Keep the same controls, common exposure, pair speed bound in darkness and lossless comparison. Try a quantitative arc bound on overlapping time intervals. If every sampled short interval nearly attains its arc minimum, the two groups of arrows may have to stay together so long that the signal returns to a distant reference. Seek a positive excess on at least one entire window. Include that extra cost in a lower bound with arbitrary exposure, including the case with no light there.

* [Nechita, Puchała, Pawela and Życzkowski, published paper, manuscript Proposition 18](https://arxiv.org/pdf/1612.00401#page=14) relates the distance of two unitary channels to the smallest spectral arc by the numerical range. The paper points back to Watrous, Theorem 3.57 in its cited text. This single-pair geometric fact is established. The question here concerns many correlated pairs across one phase trajectory.
* [Mazari and Ruiz-Balet, SIAM J. Math. Anal., 2022](https://doi.org/10.1137/21M1393121), [manuscript Proposition 24, (45)](https://arxiv.org/pdf/2010.10798#page=22) gives a quantitative quadratic loss in density distance under level-set regularity. The later [author synthesis](https://www.ceremade.dauphine.fr/~mazari/data/medias/hdr.pdf#page=93) discusses that direction. Our cost also depends on the admissible vector motion. Try avoiding a separate regularity assumption by pricing the whole window directly.
* The [earlier screen](pairedflashes-protocol.md) includes frame, modulation and translated-kernel results. Searches on almost optimal evolution, stability and phase codes did not identify this joint return bound. Only indexed and open material checked, with incomplete forward coverage. No priority claim.

## Decision before tuning

Design the reference distribution and intervals mathematically or by search, then freeze integer weights and certify the continuous-time result independently. Success requires a positive rational margin at 1.65, including quadrature and rounding, for every allowed input. Report even an impractically small margin. Any admissible lower counterexample defeats the claim. Repeat on finer meshes. Test arbitrary admissible phase ramps with seed 91013, fixed two-group motion and forbidden instantaneous independent sign changes. Compare direct path integration and the matrix return within $10^{-8}$. Hold out one longer duration. No measured data used.

For the [91K measurement](phasebudget.md), a classical coherent input predicts the same normalized return as an ideal single excitation. One future comparison at 1.65, randomized according to the certified weights. Score ambiguous and missing gates as returns. With margin $g$ rounded down, require independent adverse bias at most $g/4$ and choose $N=\lceil8\log(200)/g^2\rceil$ independent gates. Reject only below $.25+3g/4-\sqrt{\log(200)/(2N)}$, risk .005. Forecast efficiency loss separately. Never treat a proof about phase codes as a detector quantization rule.

## Search log

~~~text
stability inequality almost orthogonal phase codes speed limit Welch frame potential shortest curve projective designs isotropic trajectory near saturation secant bound geometric quantum speed limit stability
site:arxiv.org "quantum speed limit" stability almost saturation pure states geodesic curvature projective distance time dependent Hamiltonian bounds states near geodesic
stability Cauchy arm lemma almost equality Schur chord length rigidity CAT Alexandrov length bound quantitative extremal cosine trigonometric arc
site:arxiv.org quantitative bathtub principle distance mass stability L1 constrained maximizer inequality eigendensity
bounded speed phase modulation minimum maximum cross correlation continuous phase codes orthogonal lower bounds time integral frame learning optimal angle constrained transmit codes finite signals
site:arxiv.org narrowband phase only waveform design phase derivative limit finite length cross-correlation lower bounds MIMO waveforms time band product orthogonal signals
"quantitative bathtub principle" Mazari Theorem proposition arxiv
site:arxiv.org quantum speed limit minimum fidelity eigenvalue difference phase arc bound Chau unitary arc discrimination maximum angle
"quantitative bathtub principle" Mazari application stability sharp condition cites arxiv 2025 2026
site:arxiv.org "Mazari" "bathtub" RB Schrödinger quantitative eigenvalues turnpike proposition
site:arxiv.org convex hull eigenvalues arc discrimining unitary channels minimum fidelity theta perfect distinguishing unitary unitary operations discrimination Theorem
"On the distinguishability" "random quantum channels" proposition smallest arc 1612.00401 doi
"2010.10798" "Proposition 24" quantitative bathtub Mazari cites stability
"Almost all quantum channels are equidistant" doi 2018 "diamond" cited unitary channels shortest arc
~~~
