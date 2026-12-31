# 48M · Does the three-phase mechanism extend to more than two hidden arrivals?

30 December 2026 UTC · [Source b775807](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b775807f35b72a013eb8389dfb34fc3603726a06) · [Plan](../RESEARCH_PLAN.md)

## Problem

In [48L](pairalarm-proof.md) replace two by any fixed integer $k\ge2$. A single phase on the delayed copy is chosen independently each start. The input can be arbitrarily entangled over any finite number of times and has at least $k$ photons. Score collecting at least $k$ in the one retained output. Find the optimal **length-independent** guarantee, the minimal number of settings, and the cost as $k$ increases. Distinguish this task from finding the exact finite-length floor. Seek also a finite-width approximation to a worst pulse.

## Screen

* [Spagnolo et al., Theorems 1–2](https://doi.org/10.1103/PhysRevLett.111.130503) address averaged bunching and full bunching for specified mode inputs. [Experimental counterexamples, Eq. (1)](https://doi.org/10.1038/s41377-026-02250-4) warn that assumptions about photon identity matter. The current test asks for a multi-time port with a single hidden phase.
* [Projection of maximally entangled states, Eqs. (6)–(11)](https://doi.org/10.1103/PhysRevA.73.023808) and [four-photon demonstration](https://doi.org/10.1103/PhysRevA.74.033812) already use equally spaced phases to remove the intermediate powers of a polynomial. [48L's screen](pairalarm-protocol.md) supplies the direct delay comparison. Credit Fourier averaging and this optical identity. The remaining comparison reverses the optimization by asking what an input can hide against a randomized measurement. Selected citations and article excerpts, no priority claim.

## Tests

Propagate a small arbitrary symmetric three-photon wave before averaging. Check $k+1$ settings against a dense phase scan and $k$ settings. Try a family of finite disjoint packets with a common frequency offset at $k=2,3,4,8$, one phase the source knows, and a second detector model with per-quantum loss. Target $10^{-8}$ for identically equal quantities. For a single blind higher-count test take $k=3$ with .90 efficiency and .001 absolute residual bias, risks .01. Keep finite phase sampling error distinct from a designed quadrature and from detector failure.

## Queries

~~~text
1 multi photon Hong Ou Mandel Mach Zehnder mean phase coincidence probability all photons same output interference suppression root of unity product polynomial phases
2 site:arxiv.org Mach Zehnder multi photon interferometer Fourier phase harmonics order N trigonometric polynomial phase sampling N+1 highest frequency phase average
3 site:arxiv.org NOON states photon bunching equally spaced phases coherent multi photons roots of unity phase super-resolution projection multiphoton interference
4 site:arxiv.org quantum optical time-bin phase random delay interferometric count measurement minimum probability detecting N photons single port arbitrary entanglement
5 site:arxiv.org Mahler polynomial roots unit circle coefficients minimum l2 Parseval norm binomial two coefficient extremal polynomial roots of unity elementary symmetric
6 site:arxiv.org general multiphoton bunching probability lower bound arbitrary distinguishability phase averaging bosons random interferometer
7 site:arxiv.org arbitrary N photon interference different phases roots of unity factorization NOON states Hofmann Fiurasek time delay coherent weak fields
8 site:arxiv.org phase cycling exact extraction multiphoton coherence pathways Fourier trigonometric polynomial minimal steps harmonics quantum metrology quadrature circle positive Szego rules
9 site:arxiv.org multiple photons counting single port distribution correlation probability upper lower bounds bosonic bunching partial distinguishability time frequency
10 site:arxiv.org discrete randomized phases k design circle equispaced phase optical parameter shift Fourier exact spectral integration roots unity
11 site:arxiv.org "roots of unity" NOON state projection creation operators phase measurements N photons linear optics Sun Ou
12 site:arxiv.org Hofmann "quantum bottle" photon NOON state single photons phase cancellation equally spaced roots polarization postselection circular
13 site:arxiv.org "NOON-state projection" coherent photons phase super-resolution Ou roots of unity
~~~
