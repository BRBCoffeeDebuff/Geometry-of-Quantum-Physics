# 73Q · When do dark comparisons and no coincidences force a single shared excitation?

1 January 2027 UTC · [Source da460b87](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/da460b870ee9bfbbdcbf8790cb0d612140be0602) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

A direct measurement of all paths has an any-click rate A and a rate C of two or more distinct firing detectors. Separate settings measure the difference-port click rates $D_i$ of [73P](manyclicks.md). Include vacuum and all photon numbers with arbitrary internal modes. For fixed optical geometry and loss, seek a sharp constant for the weight **outside the vacuum and one photon in the matched path superposition** from the single cost $C+\sum_i D_i$. Also use A to bound the matched one-photon weight. No assumptions on an upstream splitter or unused input. Retain trust in the analyzer, efficiencies and admitted paths.

* [Sekatski et al., §3.3, Eqs. (23–24)](https://arxiv.org/pdf/2112.11370#page=5), [Quantum](https://doi.org/10.22331/q-2022-12-13-875), benchmark one photon without fixing its internal mode by splitting a source into two arms. The distinction between total number and mode purity is essential. Compare [Caspar et al. p. 5](https://arxiv.org/pdf/2104.08216#page=5), [Quantum](https://doi.org/10.22331/q-2022-03-22-671), on path entanglement with local measurements and an auxiliary autocorrelation test. [60V](two-counters.md) uses complementary local axes and coincidence penalties for a different target.
* [Ye, Theorem 1 and Proposition 3, Eq. (47)](https://arxiv.org/pdf/2607.04186#page=7), preprint v2, proves monotonicity and a sharp sector bound for a passive analyzer's cross-click probability. Use this optical monotonicity as established, including the mixture with vacuum. Here the observable is a sum over mutually exclusive settings, including single-output clicks with a common one-particle null space. Check whether the two-particle test has a positive gap even with arbitrary interior modes. No claim to a new general number-reduction method.
* [Luis and Rivas, Eq. (5) and single-photon example p. 5](https://arxiv.org/pdf/1103.5014#page=5), [Physica Scripta](https://doi.org/10.1088/0031-8949/2011/T143/014015), give the coherent-state ceiling. Retain the elementary Poisson calculation. Search covered optical verification, interference, photon-number benchmarks, measurements on shared single photons, follow-up studies and citing works. Several papers screened by title and indexed excerpts only. No priority claim.

## Predeclared checks

One common bypass, squared coupler ratios .70 and .30. The matched mode has path probabilities .50, .35 and .15. Uniform efficiency .80 and one reset on/off counter per output. Hold out .60/.30/.10 and unequal efficiencies, include symmetric and distinguishable modes, a disabled detector, a missing comparison and a correlated two-photon superposition. Compare a two-slot calculation with direct Fock rotations through at least five photons, a single-photon check, exact zero-cost inputs and a coherent pulse. Try certifying the result without coincidences and without local phase comparisons separately. Seed 73017 and error tolerance $10^{-8}$.

Primary synthetic mixture of .295 vacuum, .700 one and .005 two photons in the same matched path. Compare a coherent pulse of mean one. Randomly assign each launch to direct and the two comparison settings with equal probabilities, independent after preparation. Estimate A minus the total cost divided by a conservative verified gap using a single inverse-probability score. Allow .006 absolute bias on that combined mean and use one-sided Hoeffding level .001. At 500,000 launches reject the mixture of ordinary coherent fields with independent Poisson detection if the lower limit on matched one-photon probability exceeds $1/e$. Use 5,000 and 100,000 as diagnostic sizes only. Report a sufficient size for .999 power under the specified alternative, include misses and coincidences, check frequencies within five standard errors plus .0001. A successful test would still assume quantized detector effects for its photon interpretation.

## Search log

~~~text
single photon certification arbitrary input multi mode threshold detectors path coherence visibility W state single photon fidelity lower bound multiphoton coincidences Chou Lougovski
single-photon interference multiple paths coincidence visibility W state certification arbitrary multiphoton threshold detectors single particle delocalized state fidelity
lower bound single photon fraction experimentally measured with on off detectors arbitrary photon number Hanbury Brown Twiss single photon benchmark Sekatski
certify single-photon path entanglement arbitrary multiphotons W state single photon entanglement beam splitter coincidences interference detection efficiency mode
site:arxiv.org multiphoton input "single-photon entanglement" multi mode witness threshold measurements with low efficiency coincidence visibility linear optics fidelity
site:arxiv.org "cross-click" multiphoton monotonicity photodetection optical circuit distinguishable photon two photon minimum eigenvalue PNR linear optics
site:arxiv.org "double-click" "monotonically" multiphoton probability complementary basis single photon lower bound photon-number detection threshold POVM two photon minimum
single photon source characterization arbitrary multi mode state fidelity delocalized single photon path coherence witness without number resolving detectors optica arxiv
photonic W state fidelity certification nonlocal single photon entanglement click statistics coherent projection two path interference visibility loss multiphoton bound arxiv 2026
minimum double-click probability arbitrary multiphoton state two bases polarization threshold detectors analytic monotone first photons experiment
"Local and scalable detection of genuine multipartite single-photon path entanglement" arxiv witness photon number
site:arxiv.org "single photon" "W" "fidelity" verification delocalized single photon measured in different bases vacuum path analyzer coincidences lower bound single-photon subspace Lougovski
site:arxiv.org "multiphoton" "single photon" W entanglement vacuum coherence parameter entanglement quantum memories Lougovski measurement detection of N mode single photon
site:arxiv.org "single photon" "W state" "fidelity" path entangled witness interference coincidences on-off detection eigenvalue W photonic
site:arxiv.org "single photon" "optimal verification" W state excitation number projective measurement local quantum state verification W qudit
"Benchmarking single-photon sources from an auto-correlation measurement" subsequent "multimode" Gaussian photon overlap fidelity measuring photon single mode arxiv 2026
"certifying" "multi-mode" single photon contribution arbitrary linear optics threshold detector mode overlap quantum state certification autocorrelation efficiency W state
"single-photon fidelity" source coherence and multiphoton probability bound path indistinguishability Hong Ou Mandel mode verification arbitrary Fock linear optics
"multiphoton" detection efficiency measurement lower bound single-photon presence self interference visibility first-order coherence heralded single photons 2026
"antibunching" "visibility" single-photon interferometer W state joint verification fidelity double click threshold vacuum paths number interference 2026
site:arxiv.org "single photon" "1/e" nonclassical coherent mixture bound P1 threshold detectors source benchmark Fock state probability Poisson
site:arxiv.org multiplexed photodetector verify photon number one nonclassicality witness maximum single photon probability state coherence vacuum mixture photon bound
site:arxiv.org optical arbitrary modes delocalized single photon certification multimode tomography 1/e classical bound coincidences dark ports fidelity
site:arxiv.org single photon interference "source benchmarking" autocorrelation measurement single photon efficiency arbitrary modes photon with W state entanglement visibility witness 2026
site:arxiv.org "single-photon" entanglement witness conditional visibility probability two excitations optical Chou path fidelity multimode counter threshold
"single photon" delocalization path measurement nonclassicality "click" dark detector and coincident detection multiphoton contamination Mach Zehnder
site:arxiv.org W states optical path certification interference coincidences single photon delocalized quantum state entanglement multiphoton "W" witness detection local states 2025
~~~
