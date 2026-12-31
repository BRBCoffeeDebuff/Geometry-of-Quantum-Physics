# 43E · Can two separated intensity readings see a mixed commutator?

30 December 2026 UTC · [Source cc4fdfb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cc4fdfb648b8543bda3a0d96261ab81a27dbe682) · [Plan](../RESEARCH_PLAN.md)

## Smallest proposal and prior work

Keep precisely the line hypotheses of [43D](mixedprobe-proof.md). For distinct components choose smooth pulses with support in disjoint intervals. Their direct commutator vanishes. Does the connected fourth moment of the two squared signals determine the mixed coefficient $b_{ij}$ from that note? Seek a universal kernel and its sign, without assuming that all commutators already form an affine algebra. Separate a formal moment on the common domain from a joint probability measurement.

* [Dolan and Goddard](https://doi.org/10.1007/s00220-008-0542-1), published 2009, [§2.1, Eqs. (2.10)–(2.16)](https://arxiv.org/pdf/0710.3743#page=6), give current correlations by permutation cycles in a fermion realization and more generally for the given affine algebra. This includes the connected four-current function. Treat the ordinary Wess–Zumino–Witten formula as prior work. [Seet, §2.1](https://arxiv.org/pdf/2509.12200#page=6), manuscript, concerns extracting single traces for a different scattering problem.
* [43D's screen](mixedprobe-protocol.md) covers ground states of given Lie algebras, conformal commutators and separation of commutator variance. [43C](twodrives-protocol.md) provides the standard spin alternative and the displacement comparison. The remaining issue is whether the **on-vacuum** two-commutator information together with positivity, the energy bound and locality leaves a fourth-moment ambiguity. Test missing contact terms and zero-energy projections explicitly.
* Searched affine correlators, non-Abelian counting statistics, commutator reconstruction and direct spin-noise tests. Public versions and indexed material only, incomplete coverage. The absence of a matched reference cannot establish priority.

## Frozen comparison

1. Compare matched independent currents, linearly correlated Gaussian channels and the spin pair. Subtract both Gaussian contractions after centering. Start with smooth nonnegative profiles, then allow sign changes. Require a proof or identify the unresolved distribution. Do not assume that a general conformal Ward identity holds in this problem.
2. For a check use disjoint windows of half-width .65 centered at 0 and 1.65 on a $2\pi$ circle. Use raised cosines vanishing at the endpoints, approximable by smooth compact pulses. Normalize each reading to vacuum variance one. Compute the spin moment directly from a filled fermion sea by Wick or Slater determinants. Compare with the proposed line kernel transported to the circle in this conventional conformal example. Vary cutoff and quadrature separately, demand $10^{-4}$ absolute agreement after refinement. Use a parallel control, one tilted axis, a sign-changing profile and hold out separation 2.2. Inspect a spurious second edge.
3. If nonzero, use the primary two-window square product as the sole decision variable. Target one-sided size and miss .01. Bound variance under the alternatives, include readout error and compare the number of shots with 43C and 43D. State exactly what the detector must measure, including joint observability. Do not infer a new physical interaction from a non-Gaussian correlation alone.

## Queries

~~~text
1 Kac Moody currents four point function chiral current algebra connected correlation functions WZW explicit structure constants 4 point rational
2 site:arxiv.org 'four-point function' Kac Moody currents OPE structure constants four current 2d holomorphic algebra Ward identity
3 site:arxiv.org WZW four point correlation functions current algebra Gell-Mann low J J J J chiral four-current
4 site:arxiv.org reconstruction Wightman four point from double commutator vacuum single discontinuity Lorentzian inversion formula contact ambiguities positive frequencies
5 site:arxiv.org connected 4 point functions free chiral fermion determinantal moments matrix symbol non-Abelian bosonization current correlation
6 covariance squared currents different spin components separated points Kac Moody currents quartic correlated measurements noise
7 site:arxiv.org fourth moment non-abelian Kac-Moody algebra current bosonization full counting statistics disjoint interval correlations
8 site:arxiv.org "four-current correlator" "current algebra" OPE structure constants WZW affIne Wess Zumino current correlators
9 site:arxiv.org "current correlators" genus zero Kac-Moody cycle expansion Dolan Goddard tree amplitudes
10 site:arxiv.org Luescher Mack theorem derivation four point functions Ward identities Wightman distributions two dimensional conformal
11 site:arxiv.org four point functions commutators spectral conditions Wightman s channel double commutator distribution reconstruction
~~~
