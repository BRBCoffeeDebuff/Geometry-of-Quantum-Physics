# 38O · Can a series of linear pushes replace the nonlinear rotation?

29 December 2026 UTC · [Source d4f23bd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d4f23bdafce74f44d37da82a7c4c321e68199d46) · [Why try two levels?](level-proof.md#escape-routes)

## Scope

One stored, real quadrature $X$ drives a ready two-state detector via $H_0(t)+XB(t)$, in dimensionless units with $\hbar=1$. Controls are predetermined and can be noncommuting. Count the integrated spectral width $W=\int(\max B-\min B)dt$. The same input coordinate remains available throughout. A blank tests the initial ray. Can such a detector with finite $W$ give $b(x)=\exp(-x^2/2)$, exactly or approximately? A prescribed action step, stable two-state readout, mode storage, switching and reset are separate costs. Contrast a single translation, a nonlinear rotation with the law supplied, a Gaussian oscillator, and the usual quantum-control construction.

## Literature screen before proof and computation

* [Beauchard, Coron and Rouchon, CMP](https://doi.org/10.1007/s00220-010-1008-9), [Theorem 5(i), Eq. 22](https://arxiv.org/pdf/0903.2720#page=12), establish holomorphic frequency dependence of a finite-time ensemble of Bloch vectors. Analyticity alone allows the Gaussian. [Górecki et al., PRL 2020](https://doi.org/10.1103/PhysRevLett.124.030501), [Eq. 4 and discussion](https://arxiv.org/pdf/1907.05428#page=2), already bound the bandwidth of the state after parameter interrogations interspersed with arbitrary controls. Their [supplement on the prior](https://arxiv.org/pdf/1907.05428#page=7) uses a fourth-power window with compact spectral support. Here we need a test of a response probability, without estimating an unknown phase.
* [Yang et al., preprint 2026](https://arxiv.org/pdf/2609.09132#page=25), Theorem S11 and Eq. S117, use the same unequal-duration one-quadrature Rabi controls and a derivative bound to obtain a cost for polynomial **phase gates** on an oscillator input class. The target here is a return magnitude, so their phase lower bound does not suffice. Their references 51–53 lead back to generalized signal processing, Low–Chuang and Haah.
* [Sinanan-Singh et al., Quantum 2024](https://doi.org/10.22331/q-2024-07-30-1427), [Theorem 2, Eqs. 8–9](https://arxiv.org/pdf/2311.13703#page=8), encode bounded Laurent polynomials using an oscillator and a qubit. [Haah, Quantum 2019](https://doi.org/10.22331/q-2019-10-07-190), [Theorem 2](https://arxiv.org/pdf/1806.10236#page=4), and [Laneve, preprint, Theorem 2](https://arxiv.org/pdf/2503.03026#page=4) give the polynomial product construction. Credit spectral factorization, pulse synthesis and width addition to existing work. Followed the product theorem forward to the Rabi work. The [mixed analog-digital paper](https://arxiv.org/abs/2408.14729) appeared in search but its PDF was unavailable through this tool.
* [Carneiro, Littmann and Vaaler, Trans. AMS](https://doi.org/10.1090/S0002-9947-2013-05716-9), [Theorems 1–3, Eq. 1.13](https://arxiv.org/pdf/1008.4969#page=4), solve Gaussian approximation by entire functions in integrated absolute error and one-sided problems. The present task imposes bounded probability, actual control factorization, finite aperture and a test with prepared quantum inputs. No novelty presumed for the obstruction or approximation rate. Search covers indexed material and accessible manuscripts only.

## Frozen comparisons

1. Test exact agreement even on an open interval and after convolution with fixed Gaussian input noise. Derive a quantitative width obstruction. Attempt a constructive approximation on finite intervals and bound the role of returns outside the interval. Do not claim a static ensemble of incoming pulses implements feedback with a stored mode.
2. Primary readout uses quadrature variance $v=1/4$, a known Gaussian squeezed input shifted by $m$. Draw $m$ with density proportional to $\operatorname{sinc}^4(0.15m)$ on $[-64,64]$, with $\operatorname{sinc}(x)=\sin(x)/x$. Compare the mean blank bit times $\cos(2.12m)$ against a receiver with independently certified $W\le1.5$. Include the worst possible error for excluding larger shifts. If the separation exceeds 0.002 use midpoint, 0.001 systematic budget per prediction, 1% directional risk. Coherent $v=1$, pointwise $v=0$, zero drive, gain error, and excessive width are diagnostics. Keep missing bits and all preparations.
3. Compare Gaussian Fourier approximants with explicitly propagated two-state controls and independent convolution. Vary the number of pulses and the integration grid separately. Target absolute $10^{-9}$ for resolved computations. Hold out nonuniform shifts and the first return beyond the approximation interval. Report numerical instability, recurrence and any failed variant. Distinguish a bound on interaction strength from work, energy and a universal quantum of action.

## Search ledger

~~~text
n9710  quantum signal processing continuous time bounded controls analytic functions exponential type bandwidth query lower bound Hamiltonian Gaussian survival
n9711  NMR exact controllability Bloch ensemble finite time analytic frequency compact support Paley Wiener pulse synthesis spin selective excitation theorem
n9712  quantum signal processing synthesis Gaussian filter continuous variable oscillator qubit conditional displacement Gaussian function return probability
n9713  Shinnar Le Roux pulse design arbitrary bounded trigonometric polynomial unitary spin Fejer Riesz algorithm proof nonlinear fourier quantum signal processing
n9714  continuous time quantum metrology bandwidth finite generator integrated spectral width convolution probability Paley Wiener lower bound adaptive estimation
n9715  Gaussian filter quantum signal processing oscillator quadrature conditional displacements function qubit polynomial construction
n9716  Gaussian function approximation bandlimited entire function best approximation Gaussian Beurling Selberg extremal entire functions Carneiro Littmann
n9717  continuous quantum signal processing entire function exponential type nonlinear Fourier analysis continuous limit pulse design
n9718  site:arxiv.org qubit oscillator 'Gaussian' quantum signal processing qubit filter quadrature Gaussian POVM mixed analog
n9719  site:arxiv.org exponential type bandwidth quantum phase estimation arbitrary interspersed unitary trigonometric polynomial Born probability integrated Hamiltonians continuous parameter
n9720  site:arxiv.org Shinnar le roux algorithm nonlinear Fourier transform QSP fully coherent proof Fejer Riesz general quantum signal processing Haah product decomposition
n9721  site:arxiv.org "Gaussian" quantum signal processing factorization approximation Gaussian functions continuous finite step filter cosine frequency lower bound
n9722  quantum metrology bandlimited likelihood lower bound finite query frequency spectral gap Fourier nonnegative witness beyond bandwidth trigonometric polynomial interpolation functional nonlinear continuous variable
n9723  quantum Rabi sequence oscillator query complexity Gaussian Kraus filter bounded total time continuous variable Fourier support gaussian recurrence probability detector qubit
n9724  quantum signal processing trigonometric approximation gaussian kernel thermal state preparation gaussian filtering truncated Fourier series Hamiltonian evolution time lower bound error
n9725  nonnegative trigonometric polynomial probability synthesis bounded spin rotation boxes one qubit finite exact measurement GQSP binary outcomes
n9726  bandlimited prior quantum metrology finite Fourier support distinguishability single shot post processing sinc fourth power phase discrimination spectral gap likelihood
n9727  arbitrary pulse strength same quadrature qubit oscillator quantum filter return Gaussian measurement QSP Gaussian state preparation Fourier coherent shift heterodyne test
n9728  site:arxiv.org Gaussian filter functions normalized Fourier series truncated quantum algorithms Gaussian thermal state approximation arXiv degree sqrt log
n9729  site:arxiv.org quantum signal processing phase estimation difference probability lower bound finite bandwidth test function sine squared envelope Fourier support
~~~
