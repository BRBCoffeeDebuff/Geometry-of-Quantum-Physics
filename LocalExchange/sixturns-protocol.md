# 86T · Can six private polarization rotations frustrate a detector with unlimited angular resolution?

2 January 2027 UTC · [Source 101c3070](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/101c307011dc374f7d75d8dde6fc9bc30727f5da) · [Plan](../RESEARCH_PLAN.md)

## Surviving optical question

[86S](fineclock.md) rules out a certain finite test on a circle. Replace the scalar hand with a uniformly distributed pure polarization direction on the Poincaré sphere as the only shared input reaching B. One random polarization rotation is independently selected at B. Test whether this can constrain the unconditional double report rate without any angular frequency cutoff. Compare to ordinary detectors at a balanced splitter with direct counting. Separate actual phase, polarization, shared noise and private choices.

* [Lubotzky, Phillips & Sarnak, Hecke Operators and Distributing Points on S² II, Eq. (1.2), following example and §2](https://ma.huji.ac.il/~alexlub/PAPERS/Hecke%20Operators%20and%20Distributing%20Points%20on%20S2%20II.pdf#page=1), [Communications on Pure and Applied Mathematics 40 (1987)](https://doi.org/10.1002/cpa.3160400402), prove the absolute norm bound for six rotations. [Breuillard & Lubotzky, §4, p. 12](https://arxiv.org/pdf/1807.03879#page=12) restate the example. Credit the full spectral result and the standard mixing inequality. The particular detector readout is the application to check.
* [Delgosha & Beigi, §1.1 and Eq. (1)](https://arxiv.org/pdf/1307.2747#page=2), [CMP](https://doi.org/10.1007/s00220-014-2105-y), discuss maximal correlation and local operations. [Temporão & von der Weid, §I](https://arxiv.org/pdf/1109.1016#page=1), manuscript, distinguish physical scrambling and ensemble ignorance in polarization. Compare [45K](../OpticalStates/quietshare-proof.md) and [86R](shakethehand-protocol.md) for the actual optical comparison. Search included later treatments of spectrum, averaging sets, optical scrambling and binary noninteractive agreement. Indexed material and selected full texts. No priority claim.

## Checks fixed before computation

Uniform choice from the three coordinate rotations through arccos(−3/5) and their inverses. Use a balanced splitter, marginal .475 per counter. Contrast with only one axis, with a set giving zero mean Stokes vector and with a perfectly shared bypass. Check sphere rotations against a Jones implementation, exact low angular harmonics against numerical matrices up through degree 24 with 29 and 32 held out. Test arbitrary binary functions including high frequency and randomized outputs by simulation. Precision $10^{-9}$ apart from integration and gates. Seed 8620.

Use [86R's](shakethehand-protocol.md) calibrated photon example including dark and pair events, 30,000 fresh independent gates, simultaneous .01 error over marginal lower and coincidence upper probabilities by one-sided exact binomial limits plus .001 bias per field. Allow total variation .005 in private command probabilities. Reject only if the conservative mixing floor exceeds the upper coincidence limit. Report sufficient size and hold out a 70/30 split and .8 efficiency. Assess separately whether rotations known only within an angle tolerance justify the inference.

## Search log

~~~text
"rotations" "Ramanujan" Lubotzky Phillips Sarnak sphere 6 rotations spectral bound 1/sqrt5 2 sqrt 5/6 explicit generators
site:arxiv.org LPS 6 rotations S2 Ramanujan averaging operator sphere "quaternions" generator norm sqrt 5 SO(3)
site:arxiv.org finite rotation averaging 6 generators z axis x axis cos 3/5 "optimal" SO(3) sphere spectral gap rotations LPS
site:arxiv.org "spectral gap" "polarization" randomized optics sphere detectors classical photon beamsplitter hidden directions averaging
site:arxiv.org non-interactive simulation nonabelian expander shared randomness finite group random rotations agreement spheres "maximal correlation"
site:arxiv.org single photon anticorrelation detectors shared polarization hidden variable classical "polarization scrambler" polarized beam splitter coincidence model
site:arxiv.org "non-interactive" "spectral gap" distillation common randomness hidden variables correlated binary outputs agreement maximal correlation Witsenhausen
site:arxiv.org "sphere" "spectral gap" finite rotation optical polarisation unpolarized hidden angular momenta single photon
site:arxiv.org "golden gates" 6 generators LPS optimal averaging sphere 5 rotation explicit gap quaternion
Lubotzky Phillips Sarnak Hecke operators and distributing points on sphere I Theorem "rotations" 6 3/5 explicit theorem sqrt p
"rotations" "arccos" "Lubotzky" 3/5 Sarnak Phillips operator on sphere norm explicit rotations "sphere"
"rotations" "arccos" "Lubotzky" 3/5 SO(3) sphere Ramanujan graph discrepancy
"rotations" "Lubotzky" "3/5" averaging operator SO(3) spectral norm rotation 5 rotations axis Sarnak sphere 6
"distributing points on the sphere" rotations LPS theorem averaging operator 6 rotations coordinate axes golden gates norm full proof pdf
"On the distribution of points on the sphere" rotations Lubotzky Phillips Sarnak Hecke operators rotations 5 norm quaternion explicit generators
site:arxiv.org optimal "averaging" rotation generators Sarnak Lubotzky "sphere" 3/5 2sqrt 5 6 spectral gap LPS 3d
"Hecke operators and distributing points" "II" 10.1002 Sarnak rotations 1987 1986
"Can a polarization scrambler really depolarize light" experiment Stokes correlations plate theory polarization averaging
site:arxiv.org "maximal correlation" "operator" agreement stochastic eigenvalues Witsenhausen Theorem 1 non interactive
"maximal correlation" "expander mixing" classical hidden variable "polarization" spectral gap generators photon coincidences
site:arxiv.org "Lubotzky" polarization "spectral gap" Bell quantum witness finite scrambling rotations classical correlations nonlocality
"Ramanujan" "polarization" randomized scrambler optics Poincare sphere spectral gap Haar
site:arxiv.org "free rotations" Poincare "independence" geometry independent subset measurable coloring sphere LPS Hoffman spectral bound
"expander mixing" "sphere" Sarnak rotation invariant sets Banach Ruziewicz independence chromatic number spectral graph rotations
~~~
