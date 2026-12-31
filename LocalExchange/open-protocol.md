# 61E · Can an optical inequality fail when the entire measured table is Bell local?

31 December 2026 UTC · [Source 637fb81f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/637fb81fcde208bf7a1fecb5bacb4897c602c416) · [Plan](../RESEARCH_PLAN.md)

## Comparison

The [classification](ordering.md) recovers an existing optical Bell-type inequality when two polarizers are each dominated by an open setting. Its violation would rule out our specified order on hidden responses. Find out whether **all** the same data can nonetheless admit an ordinary local binary model and whether changing the throughput to guarantee strict ordering still permits the comparison.

## Priority and scope

* See [61D](ordering-protocol.md) for Clauser and Horne (1974) and [Larsson, Eqs. 41–43](https://arxiv.org/pdf/1407.0363#page=25). The additional premise and its relevance at low efficiency are established.
* [Arvind and Mukunda, Phys. Lett. A 259, 421 (1999)](https://doi.org/10.1016/S0375-9601%2899%2900471-5), [Eqs. 2.15–2.18](https://arxiv.org/pdf/quant-ph/9806049#page=7), explicitly assume the hidden order for both polarizers and derive the multiphoton coincidence version. [Kumar, Saxena and Arvind, PRA 103, 042224 (2021)](https://doi.org/10.1103/PhysRevA.103.042224), [Fig. 1, Eqs. 1–2 and Fig. 3](https://arxiv.org/pdf/2008.08426#page=2), use the same single-counter geometry and apply it to squeezed states. Exchange A's labels to align their signs. In interpreting Eq. 2 one must distinguish models preserving the optical order from all local models of the measured frequencies. We test that distinction. No claim that a local model for selected settings reproduces the full state.
* [Tsujimoto et al., PRA 98, 063842 (2018)](https://doi.org/10.1103/PhysRevA.98.063842), [Figs. 1–3](https://arxiv.org/pdf/1808.08370#page=2), study brightness, detection loss and multipairs for a different CHSH test with more counters. See [Brunner et al., Eqs. 17–18](https://arxiv.org/pdf/1303.2849#page=8) for conventional finite locality checks. Searches back through the two optical derivations and forward through named papers and apparatus terms did not establish priority for any exact parameter comparison. They are limited to indexed sources.

**Later citation update during 61F.** [Rodríguez, arXiv:1111.4092v50, Eq. 18 and §III A](https://arxiv.org/pdf/1111.4092#page=6) explicitly models a violation with local instructions when no-enhancement is relaxed. The general possibility is prior work. The narrow result here is the exact comparison for all 36 cells of the specified multipair source with losses and dark counts. See [61F screening](exceptions-protocol.md) for details.

## Fixed inputs and checks

Use the matched two-pair source of [60P](paired.md), mean 0.08 per mode, efficiencies 0.8 and 0.75, independent dark probability 0.0001 per gate. At A take Stokes vectors $x,z$, at B take $(3/5,0,\pm4/5)$ in conjugate coordinates. Both sides may also accept both polarizations in **one** bucket. Use throughput 0.98 at the polarizers relative to 1 when open. For all nine combinations compute the unconditioned four cells exactly. Check the ordinary 64 local instruction pairs and the 25 ordered pairs independently. A feasible claim requires nonnegative rational weights with exact normalization and exact equality in every cell. A failed numerical search alone is inconclusive. Compare a direct photon sector calculation to the closed formula to $10^{-10}$ including a tail bound. Remove coherence as a control, retain zero transmission and hold out means 0.02 and 0.37. Scan 0 to 100% polarizer transmission in 1% steps for design information only.

Use the upper bound of Eq. 42 with analyzer numbering as in [61D](ordering.md). Randomize each side equally and independently among the three settings. Score a coincidence by its coefficient in that inequality, any other complete event by zero and missing data by minus one. On 20 million fresh pumps reject at terminal product $\prod(1+0.008 X)/(1+0.008 b)\ge200$ with conditional upward bias $b=10^{-5}$ on the signed mean. Estimate power under the primary independent source by conditioning on the number of nonzero scores. Keep other settings exploratory. A calibration proving matrix order for **all** relevant input modes is required to test the monotone wave explanation.

## Search log

~~~text
parametric down conversion threshold detector "no enhancement" inequality PDC "polarizers" coincidences type II squeezed vacuum intensity detection efficiency CH Bell pair multiphoton
no-enhancement test threshold Clauser-Horne multimode squeezed vacuum Bell inequality polarizer absence all coincidences probabilities gaussian state squeezed light Kumar Arvind
Bell violation "no-enhancement" "local model" no analyzer experiment Clauser Horne inequality exact full joint probabilities optical three settings single detectors Freeland loss linear programming
site:arxiv.org squeezed vacuum no enhancement polarizer Clauser Horne inequality squeezed state photons Arvind nonclassical violation squeezed light pair coherent experiment visibility
Clauser Horne no enhancement assumption coincidence all pairs CH Bell PDC photon number multipairs squeezed state polarization 2026 2025 "polarizers"
site:arxiv.org photonic Bell test exact local hidden variable model entire probability table inefficiency photon detector linear programming locality polytope 3 settings Clauser Horne Garg Mermin
site:arxiv.org Bell inequalities multiphoton states Gaussian four mode Arvind Mukunda coincidence detectors polarization squeezed light no polarizers
site:arxiv.org Clauser Horne squeezed polarization "polariser" detectors Bell inequality multiphoton squeezed vacuum Kumar Arvind polarizer coincidence
site:arxiv.org 2025 2026 "multiphoton" "Arvind" bell inequality polarization gaussian states squeezed threshold detectors
Gaussian state on off Bell tests PDC squeezing Violation CHSH angles Takeoka Sasaki squeezed 2015 source brightness dark noise unpolarized
Freedman and Clauser 1972 experimental test no enhancement polarizers Open single channel R0 exact angles 22.5 degree test DOI
"Multiphoton Bell-type inequality" Arvind "no enhancement" nonlocality response comment rebuttal loophole 2026
"Multiphoton Bell-type inequality" "Saxena" nonlocality squeezed vacuum model gaussian citations 2025 2026 polarization no enhancement CH detector
"Bell's inequalities, multiphoton states" "no enhancement" local hidden violation polarizer statistical fair assumption probabilities comments 2026
~~~
