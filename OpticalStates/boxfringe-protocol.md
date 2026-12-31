# 47J · What sets the exact coefficient in the thermal fringe law?

30 December 2026 UTC · [Source f8eaec5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f8eaec54e106df84bc620e27811650f6b21a7d6b) · [Plan](../RESEARCH_PLAN.md)

## Problem and existing ingredients

[47I](thinfringe-proof.md) obtained matching orders but different constants for the best negative log visibility when each one-mode state is **exactly** Gibbs, and entanglement depth is bounded by $k$. Seek the exact constant as $N\to\infty$ at fixed $k$, squared displacement $b_0>0$ and thermal occupation ratio $0<\eta<1$. Allow arbitrary mixtures, partitions and non-Gaussian correlations. Ask separately about increasing $k$.

* [Haagerup and de la Harpe, Proc. AMS 115 (1992), pp. 371–379, main theorem](https://access.archive-ouverte.unige.ch/access/metadata/2e3d55fc-f7d2-42af-95ae-6c06df864dbb/download) bound the numerical radius of a nilpotent contraction by a cosine. See also [Gaaya](https://arxiv.org/abs/1202.3962). A shift cut to an interval is a direct example.
* [More et al., p. 4, Fig. 6 and following derivation](https://arxiv.org/pdf/1302.3815#page=4), [Phys. Rev. C](https://doi.org/10.1103/PhysRevC.87.044326), identify a hard-wall length using the first squared momentum eigenvalue in a finite oscillator basis, including the radial case. See [finite quadrature spectra](https://doi.org/10.1088/1751-8113/45/39/395303), [DLMF 18.11.6](https://dlmf.nist.gov/18.11.E6) for the Laguerre limit, and [18.18.28](https://dlmf.nist.gov/18.18.E28) for the Mehler identity. These spectral techniques are prior work.
* Other neighbors include [transport couplings](https://doi.org/10.1007/s00023-021-01042-3), [stabilizers and fidelity](https://doi.org/10.1103/d36t-6w76) and the [47I searches](thinfringe-protocol.md). The question remaining in the sources examined combines exact marginal states, one known displacement, and the best group-limited many-mode coupling. Excerpts and abstracts only for some sources. No claim of priority.

## Tests before derivation

Try an upper bound by confining a translation to the classically allowed interval, and a lower bound from squeezed finite oscillator packets with a hard local occupation cutoff. Compare the single-step loss from the exact displacement against the independently optimized kinetic energy. Test at least one nontrivial group and a failure of a naive cutoff. Check quadrature or matrix identities to $10^{-6}$, and report finite-size drift separately from truncation error. If a limit holds, state why the rate alone does not specify a finite experiment. Retain the finite discrimination test of 47I.

## Queries

~~~text
1 asymptotic numerical radius translation operator finite Fock truncation Weyl displacement oscillator position maximum overlap photon cutoff squeezed eigenvalue
2 site:arxiv.org quantum phase space optimal displacement overlap cutoff Fock number truncated Weyl operator Laguerre numerical radius maximal characteristic function GKP
3 site:arxiv.org Haagerup de la Harpe nilpotent numerical radius truncated shift finite interval translation operator angle
4 site:arxiv.org smallest eigenvalue p squared harmonic oscillator basis cut off Laguerre Hermite asymptotic infrared length effective box More Furnstahl
5 site:arxiv.org boson thermal marginal nonGaussian multimode maximizing characteristic functions correlation k-separable Gibbs asymptotic rare events entanglement depth displacement
6 site:arxiv.org quantum marginal transportation plans cost bosonic displacement Weyl thermal Gaussian optimal transport entangled product quantum couplings
7 site:arxiv.org sharp oscillator eigenfunction concentration Mehler kernel classically forbidden region exponential Hermite projection cutoff
8 site:dlmf.nist.gov Laguerre polynomials Mehler Heine formula zeros DLMF 18.11
9 site:dlmf.nist.gov Mehler formula Hermite polynomials 18.18.28 Mehler equation
10 Haagerup de la Harpe numerical radius nilpotent operators inequality theorem paper DOI 1992 1993
11 site:arxiv.org one dimensional harmonic oscillator basis infrared cutoff 1D momentum squared Laguerre parity smallest eigenvalues oscillator space IR length even cosine
12 site:arxiv.org GKP stabilizer expectation optimal photon number cutoff largest eigenvalue displacement operator shift phase energy cost 2026
13 thermal quantum marginal separable multiple couplings phase space displacement maximum expectation joint characteristic function positive operator domination number cutoff entangled groups Weyl numerical radius
~~~
