# 65O · Can a fastest response select a physical exit basis?

31 December 2026 UTC · [Source 50bf7b85](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/50bf7b85432190799cf51546ff679a2b9cac874c) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison and prior results

Place a frequency-independent unitary analyzer after [65N](otherpulse.md). Keep the early fraction summed over both exits, and measure the frequency-conditioned output matrices on the two halves with separate analyzers. Can the same device saturate the coarse timing bound for every choice? If that fails, minimize the bound over analyzers. Is that limit attainable for every pair of measured matrices? Allow unobserved internal modes that the analyzer leaves alone.

* The Fuchs–Caves minimization of overlap is prior work. See [Ericsson, Eqs. (13)–(19)](https://arxiv.org/pdf/quant-ph/0508133#page=3), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/44/L01), including the geometric mean and the cross term in the geodesic, and [Chen and Zhu, Theorems 1–2](https://arxiv.org/pdf/2511.22487), preprint version, for the optimal measurement. The measured matrices here are conditional exit coherences. Treat identification of the optimal distinguishing basis as established.
* [Qiu, p. 447, after Proposition 3.3](https://ems.press/content/serial-article-files/38536#page=9), Rev. Mat. Iberoam. 31 (2015), gives the geometric mean at the center of the disk for exactly two matrix weights. [Cree and Sikora, Lemmas 3.3–3.4](https://arxiv.org/pdf/2006.06918#page=8), preprint version, compare its trace with ordinary root fidelity. Those formulas use exact spectral profiles or a matrix positivity condition. Here only two **averages** are fixed. Screen the additional requirement that a causal transfer attain the upper bound on a growing pulse. Searches across analyzer fidelity, covariance interpolation, matrix spectral factors and the symmetric product drew on indexed texts and selected citations. No novelty claim.

## Test before derivation

Use two observed exits with exchanged diagonal probabilities .80/.20 on the two halves. Test equal real cross terms zero, .24, .32 and .38. Demand positive definite conditional matrices. Test the unchanged and balanced analyzers, including recombination with a quarter turn. Compare a direct harmonic construction to quadrature on both halves with target $10^{-7}$. Test at least one invalid covariance or negative direction. Keep both possible resources distinct, an arbitrary unresolved space and a strictly single mode at each port.

Use 100,000 independent launches per family, seed 65015. Measure both halves in two bases and the early fraction. Ask whether the early fraction can equal the overlap in both bases, rejecting if it lies below either propagated lower limit by more than the corresponding measurement allowance. Use .003 adverse bias and .01 sampling margin per probability. Include all misses and power escaping through ports outside the model. Include a device with no sorting as a control. A rejection concerns the postulate of simultaneous fastest response alone.

## Search log

~~~text
site:arxiv.org Fuchs Caves minimal Bhattacharyya coefficient optimal quantum fidelity measurement basis POVM equality characterization 2025 2026
site:arxiv.org "minimum phase" matrix spectral factorization Jensen maximum prediction vector column channel covariance two constant matrices outer
site:arxiv.org matrix Szego theorem prediction error Wold spectral density two intervals piecewise constant noncommuting geometric mean complex interpolation matrix weights
site:arxiv.org operator geometric mean two weights phase complex interpolation analytic functions harmonic mean matrices boundary two halves Hilbert space
site:arxiv.org quantum measurement fidelity maximal classical overlap equality minimum basis interference measurements sharp Cauchy Schwarz
"Matsumoto fidelity" measurement geometric mean quantum fidelity reverse test positive block pure state matrix means
site:arxiv.org "Matsumoto fidelity" Fuchs Caves "geometric mean" positive semidefinite Jordan product geometric quantum fidelity
site:arxiv.org "Jordan product" "Fuchs" "fidelity" positive anticommutator optimal measurements geometric overlap Bures matrix traces
site:arxiv.org complex interpolation operator geometric mean integral harmonic interpolation matrix weights two-valued function disk harmonic extension
site:arxiv.org "Fuchs" "Caves" statistical distance generalized measurement optimal fidelity quantum states 1995
"matrix" "spectral factorization" piecewise constant complex interpolation operator mean Kubo Ando two points prediction covariance filter outer
site:arxiv.org matrices "Matsumoto" "fidelity" geometric mean Cree Sikora semidefinite program Uhlmann maximum
site:arxiv.org Bures geodesics explicit "Fuchs" density matrix geodesic cross term anticommutator quantum Fisher positive states
site:arxiv.org "Bures" "Procrustes" positivity cross term "Jordan product" optimal transport covariance matrices displacement interpolation Gaussian
site:arxiv.org prediction matrix weights "geometric mean" spectral factorization interpolation limits outer functions weighted Hilbert spaces
site:arxiv.org "matrix weights" "complex interpolation" two points matrix mean outer interpolation family counterexample Qiu
"Interpolation" "matrix" "outer" Qiu harmonic measure two valued matrix outer function complex interpolation unit disk measurable functions
"A formula for the local Dirichlet" "complex interpolation" matrix weights outer two values disk Hilbertian norms Qiu
"Fuchs" "Caves" fidelity minimum Bhattacharyya root measurement DOI 1995 2026 Chen Zhu optimal measurement fidelity
~~~
