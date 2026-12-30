# 48Q · Can odd and even counts determine every incoming number?

30 December 2026 UTC · [Source fcfee6e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fcfee6edb31125d2ddabc42774315a2027c2c65e) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the two time groups and all four masks in [48P](paritytime.md). Save the whole pair of counts and mask identity. Try to correct the failed third-order rule by combining products with repeated times and opposite times. If successful, go to four. At the first obstruction seek two explicit mixtures with identical **complete** data, including conditioning on the setting. Challenge any example with arbitrary delay phases, independent attenuation of each class and a one-internal-state restriction. Identify one extra measurement that breaks the ambiguity.

## Closest work

* [Higher-order correlation review](https://doi.org/10.1016/j.physleta.2022.128059), [Eqs. (6)–(7)](https://arxiv.org/pdf/2109.01437#page=3) gives the standard factorial moments and number weights. [Shchesnovich, PRA 91](https://doi.org/10.1103/PhysRevA.91.013844), §II, Eqs. (17), (23), (25), gives output probabilities including partially distinguishable particles. [Accurate detection of arbitrary photon statistics](https://doi.org/10.1103/PhysRevLett.123.153604), supplemental inversion discussion, treats detector arrays and reconstruction.
* [48P literature](paritytime-protocol.md), [48K transfer generating function](collectone-proof.md) and [48O loss model](onein-protocol.md). These supply the standard statistical and optical tools. The issue here is identifiability across unknown temporal preparations using a fixed, restricted family of masks and two recorded time groups. Searched indexed papers, selected references and recent work on bunching. Coverage partial. No priority assertion.

## Additional screen before the full time comparison

[Phase control in an unbalanced interferometer, abstract and Fig. 1](https://arxiv.org/abs/2508.15352), preprint consulted, changes the number statistics for a given source. [Time-resolved boson sampling, Eq. (8)](https://doi.org/10.1007/s11128-015-1177-8) uses time-resolved correlations and permanents. Check the information retained in **all** arrival times and a single additional boundary bin. For the parity counterexample use the first-bin hit probability as the prespecified extra readout. For one common internal state and no more than four incident photons ask how large the discrepancy in single probability can be if even arbitrary link phases do not help. Verify any bound by independent finite linear optimization and try at least one longer aperture.

## Precomputation checks

Test the signed moment against direct output amplitudes including the unused port for 3 and 4 incident photons, $M\ge3$, four masks, symmetric and unrestricted test vectors. Check every polynomial coefficient of any candidate equal-output mixtures exactly with rational arithmetic. Independently propagate number states, include arbitrary phases, loss .10 and a second unequal efficiency combination. Numerical tolerance $10^{-8}$. Compare the extra measurement with .90 efficiency and .001 absolute bias in each hypothesis at .01 error risks. Keep preparation cost, tail assumptions and statistical variance separate.

## Queries

~~~text
1 photon number distribution reconstruction higher factorial moments Hanbury Brown Twiss multiplexed time bins signed correlation measurement moments deconvolve loss arbitrary multichannel
2 site:arxiv.org reconstruct higher moments photon counting factorial moments correlation click detectors signed counting bin moments QKD photon number probabilities loss
3 site:arxiv.org measurement factorial moments photon statistics higher orders time delay multiplexing photon photon correlation optical interference arbitrary modes
4 site:arxiv.org incomplete tomography indistinguishable sources one arm click statistics higher correlations particle exchange multi photon counting
5 site:arxiv.org partial distinguishability multi photon interference two output bins sum counts moments hidden symmetry permanents determinant bunching bounds
6 site:arxiv.org measuring high order photon correlations multiple delay correlation functions factorial moments g(3) photon statistics experimental reconstruction
7 site:arxiv.org multiphoton partial distinguishability permutations bunching temporal modes counting coincidences product generating polynomial distinguishability counting statistics interference discrete tomography
8 site:arxiv.org photon number reconstruction finite moments truncation problem photocount statistics null space indistinguishable incident states on-off click measurements
9 site:arxiv.org factorial moment photon number reconstruction displaced correlations loss monitor higher order moments 2025 2026
10 site:arxiv.org approximate photon statistics correlation measurement recover fourth moment bunching distinguishability signed linear combination passive optical channel
11 site:arxiv.org full time resolved photon counts tomography temporal modes incident photon number tomographically incomplete phase modulation one output delay measurement photon distribution fourth order identical
12 site:arxiv.org bosons generating functions counting statistics permanents repeated input tridiagonal matrices hidden output identical probabilities photon scattering multiphoton reconstruction interferometers
13 site:arxiv.org single port delayed time-resolved photon number tomography adjacent time bins indistinguishable measurements tridiagonal optical networks phase mask Hong Ou Mandel fourth-order correlation
~~~
