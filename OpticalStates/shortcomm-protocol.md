# 42Z · Does a local current need a separate Gaussian law?

30 December 2026 UTC · [Source 972eff9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/972eff9cd25a2691e8ea1aed1f74370396c202c2) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Return to [42X §2](samefield-proof.md), dropping the free oscillator representation and the central commutator premise. Consider a single Hermitian local field on a **chiral line**, commuting at disjoint supports, with tempered vacuum distributions, positive translation generator and a unique invariant vacuum in the cyclic sector. Test exact dimension-one scaling for **one** fixed stretch of time. Ask whether a bound at short distances on the vacuum norm of one commutator could replace the symmetry entirely. Distinguish these operator assumptions from auxiliary Euclidean positivity and a vanishing *mean* response.

* [Kukhtina and Rehren, Int. J. Mod. Phys. A (2011), §2 and p. 11 of the preprint, paragraph on two fields of dimension one](https://arxiv.org/pdf/1105.2963#page=11), [DOI](https://doi.org/10.1142/S0217751X11053985), already reduce dimension-one conformal commutators to current algebras. For one component the Lie bracket with itself vanishes. Their setting uses Möbius representation theory and quasiprimary fields. The relevant difference here would be to prove centrality without a conformal group, stress tensor or given operator expansion.
* [Carpi, Raymond, Tanimoto and Tener, Corollary A.3 in the preprint](https://arxiv.org/pdf/2409.08454#page=42), [published version](https://doi.org/10.1007/s00029-025-01063-4), use the Reeh–Schlieder property of chiral Wightman fields on the circle. Check the separating step directly on a translation line. [Scale and Möbius covariance, Theorem 3.3](https://arxiv.org/pdf/1807.04707#page=13) uses additional hypotheses on a two-dimensional net. No general implication from a single scale change to conformal covariance is assumed.
* [Review arXiv:1602.00662, §2.6 and p. 49](https://arxiv.org/pdf/1602.00662#page=12) discusses Jost–Schroer and the massless result of Pohlmeyer. [Rosten, p. 1](https://arxiv.org/pdf/1005.4680#page=1) describes the canonical scalar dimension argument. Our field is a chiral current with translation spectrum on a half-line. It has no assumed relativistic mass shell. A central commutator plus positive energy giving Wick correlations is standard. The open issue is whether the proposed **weaker premises** force that commutator.
* [Klich, Eq. (8)](https://arxiv.org/pdf/cond-mat/0209642#page=3) gives the Fock trace identity. [Ivanov and Levkivskyi, Fig. 1](https://arxiv.org/pdf/1507.07896#page=1) and [40Y's sources](chargecost-protocol.md) cover fermionic realizations and smearing. [Soshnikov, Theorem 1](https://arxiv.org/pdf/math/9908063#page=4) treats related Gaussian fluctuations in random matrix ensembles. Use a finite ladder only as a check. A finite edge is not exactly a local Wightman field.
* Searched localization, chiral commutators, unitarity bounds, dimension zero fields, scale versus conformal invariance, short distance bounds, free-field criteria, and earlier and later work. Limited to indexed and open material. Some older originals only through references. No priority inference.

## Frozen comparison

1. Start with exact doubling of a current and the Wightman domain conditions above. Try replacing scaling by a bound on just the commutator applied to the vacuum for a real nonzero compact smooth pulse and its derivative, shrunk together. Check whether boundedness or $o(1/r)$ along a sequence $r\downarrow0$ suffices. Control products as distributions, the diagonal coefficients, spectral support, separating and uniqueness. Seek failures from a quadratic field, vacuum mixing or a nonlocal commuting rule. State precisely which sector, all moments and single observables are identified.
2. Use an independent periodic fermion ladder with negative levels filled, multiplication by a trigonometric test compressed to the ladder, and no Gaussian rule driving it. Compare the finite Slater determinant with direct occupation-space evolution at small size and the current limit at increasing cutoffs 2 through 64 per side, holding out 32 and 64. Use a single harmonic and a three-harmonic test with amplitude 1.5, test $10^{-8}$ absolute in characteristic functions. Check the vacuum commutator for a sine and a cosine and the operator residual near a boundary. Deliberately use the other order of projection and evolution. Include a counterexample with a random common strength matching the variance.
3. Quantify an accessible bounded comparison for vacuum variance one versus a fifty-fifty mixture of variance .1 and 1.9 at cosine argument 2. Include .9 efficiency with unit vacuum in the loss port, mean bias at most .005, .01 directional error and all launches. Specify the standard optical alternative and the role of repeating preparations. No high-order classical contact law is inferred from the real-time argument.

## Queries

~~~text
1 chiral current dimension one positive energy theorem two point function implies Gaussian abelian Wightman Jost Schroer conformal current field charge
2 chiral fields scaling dimension 1 abelian currents Gaussian correlation functions commutator Wightman dilation covariance discrete scale invariance 2d
3 Jost Schroer theorem massless dimension two chiral conformal generalized free field scalar 1+1 hermitian current free theorem Pohlmeyer
4 chiral Wightman fields scale invariant ax+b group locality Möbius covariance absence stress tensor pointlike field dilation covariance self local
5 chiral fields commutator scaling dimensions Lie bracket Kukhtina Rehren structure commutators reduced bracket dimension one current algebra fields arxiv
6 Wightman chiral fields dilation scale covariance locality scaling dimensions positive energy quasiprimary currents "dimension 1" abelian free theory
7 operator product commutator infinitely divisible fields discrete scale invariance prohibits negative scaling dimensions current two dimensional Wightman Polchinski scale conformal
8 U(1) current n-point functions Wick theorem chiral bosons Kac-Moody Ward identity correlators Heisenberg vertex algebra generated by weight one vectors
9 site:arxiv.org "chiral" Wightman "Reeh-Schlieder" locality unitary vertex algebras Möbius
10 massless Jost Schroer theorem Pohlmeyer zero mass generalized free field assumptions scalar Wightman theorem two point functions Haag
11 "scaling dimension" chiral currents Lie fields positivity local commutator Luescher Mack discrete scale invariance dimension one unitary kernel lower bound
12 positive energy field c number commutator implies generalized free field Greenberg theorem vacuum truncated n-point function C-number Jost Schwartz
13 strong Szego theorem CUE linear statistics determinantal Haar unitary Gaussian trig polynomial trace linear statistics finite N Diaconis Shahshahani
14 chiral Dirac sea current Schwinger term free fermions bosonization current correlators connected loop cancellation Dzyaloshinskii Larkin Ward identity
15 fermion current algebra central extension restricted unitary loop group multiplication cocycle determinant vacuum expectation normal ordering U(1) Szego Pressley Segal bosonization
16 Szego theorem determinantal point processes CUE CLT Soshnikov Diaconis Fourier power variance theorem arxiv
17 operator valued distributions bounded scaling degree ultraviolet norm bound fields dimension zero commutator chiral theory short distance triviality pointlike observables no scale invariance Buchholz Fredenhagen
18 local fields bounded vacuum fluctuations point operators trivial Wightman quantum field no pointlike observables ultraviolet scaling limit no-go theorem Buchholz Fredenhagen Hertel
19 current commutator central term Gaussianity local fields one dimension short distance power counting equal time Schwinger terms no scaling Wightman unitary
~~~
