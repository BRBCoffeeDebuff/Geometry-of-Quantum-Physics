# 51N · When does a boundary probability give the least mean clock energy?

30 December 2026 UTC · [Source af09c5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/af09c5b10f38a08c834879a5b9f6c391638eadb3) · [Plan](../RESEARCH_PLAN.md)

## Specific target

A free clock has generator $\omega N$ with orders $0,1,\ldots$ and dimensionless mean $B$. One fixed detector, uniform phase and the full conditional probability law. First bound the mean by a double boundary integral of measured divergences. For a shift-covariant likelihood $p(\theta-\phi)$ with uniform reference angle, test if **every** admissible profile attains the bound on some such clock. Allow choice of the state and detector with a phase reference. Separate a full joint likelihood from its averaged histogram of differences. Check extensions to arbitrary records without assuming they are all simple phase estimates.

## Prior work and possible overlap

* [Carleson's representation formula (1960)](https://doi.org/10.1007/BF01162477) is the central theorem. [El-Fallah, Kellay and Ransford, Thms 2.1–2.2, Eq. 2](https://arxiv.org/pdf/0809.4557#page=3) give the inner factor inequality and the boundary log formula for the Dirichlet integral. [Bouya and Hartmann](https://arxiv.org/abs/2301.10104) and [a recent weighted extension](https://arxiv.org/abs/2605.13787) give related extensions. [Minimum phase on the half-line](https://doi.org/10.1088/0266-5611/28/6/065020) discusses energy concentration in signal processing. Treat the scalar identity and its minimizer as prior.
* [Busch et al., §1, phase matrix](https://arxiv.org/pdf/quant-ph/0105036#page=1), [J. Phys. A](https://doi.org/10.1088/0305-4470/34/30/304), already give the covariant readout representation. [Qian and Gagatsos](https://arxiv.org/abs/2606.18169), abstract, consider optimization for given costs with sign restrictions on Fourier coefficients, a different inverse question. [51E](softprice-proof.md) permits both signs of the generator. Here both the generator and cost use only nonnegative orders.
* The issue left by these results is how far the scalar formula answers the clock question for arbitrary instruments and what the data can certify. Accessible manuscripts and indexed sources only. No priority conclusion.

## Predetermined checks

Compare coefficients of a scalar analytic wave, direct circular integration from intensities alone and numerical outer reconstruction using log Fourier coefficients. Use a degree-one polynomial and its reversed coefficients, two positive polynomial factors with complex phases, and a held-out asymmetric smooth log intensity. Check a flat shift, an incoherent mixture, an exact zero arc and point zeros separately. Refine boundary mesh. On smooth examples require agreement to $10^{-8}$ for independently computed minimum energies. Deterministic. No claim that a continuous likelihood can be measured without calibration error.

## Queries

~~~text
1 Carleson formula Dirichlet integral outer functions logarithm difference boundary modulus integral energy finite
2 site:arxiv.org Dirichlet Carleson formula outer function integral p log p Dirichlet space circle 2025 2026
3 site:arxiv.org Hardy space outer functions phase measurement mean photon number Carleson formula phase statistics quantum optics polarizations
4 site:arxiv.org Dirichlet form modified logarithmic Sobolev inequality Poisson semigroup circle fractional entropy production cauchy half Laplacian
5 site:arxiv.org phase distribution determines minimum photon number fixed phase probability canonical measurement minimum phase quantum optics analytic Hardy
6 site:arxiv.org Hall phase entropy optimal phase estimation mean energy M Berry Wiseman multiphase loss concentration tail probability semicircle
7 Carleson Dirichlet outer function formula 'A representation formula for the Dirichlet integral' 1960 DOI
8 site:arxiv.org estimate phase density wave function Hardy H2 unilateral shift Fourier photon number phase minimum mean energy entropic inequality phase canonical probability phase operators
9 site:arxiv.org optimizing phase distribution with finite mean photon number confidence tail covariant phase measurement phase probability distribution optimal probe Berry Hall 2026
10 site:arxiv.org quantum optical phase POVM canonical purity extremality phase distributions minimum average photon number phase probability density constraint exact optimal information
11 site:arxiv.org inverse phase retrieval given modulus Hardy outer minimal Dirichlet norm minimum phase delay group average
~~~
