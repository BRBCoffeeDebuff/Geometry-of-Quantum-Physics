# 58C · Can the time surface forbid a linear onset?

31 December 2026 UTC · [Source cf2dc18](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cf2dc1868fc1d7732e9833b291819135ed3cfa56) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

[58B](fouronly-proof.md) requires the averaged probability of a double to grow at least linearly near the perfect setting if the aligned variance is nonzero. Compare the harmonic surface cost for a curve of detector probabilities with the cost for a pulse that physically sets the angle by time translation. Decide whether either alone rules out such behavior. State exactly which control and readout constraints are extra. A sweep angle is dimensionless and a delay is a time. A probability amplitude is not automatically a calibrated electric field.

## Screen

* [33G sources](../ActionScale/boundary-protocol.md) cover the harmonic extension equality, [Caffarelli and Silvestre, Eq. 3.7](https://arxiv.org/pdf/math/0608640) and the fractional difference integral. [33U §1](../ActionScale/height-proof.md) already identifies field energy with the first spectral moment of the action label and uses speed assumptions. [58B](fouronly-protocol.md) covers statistical speed at support changes.
* [Facchi and Ligabò, J. Math. Phys. 51 (2010), Theorems 1–2, Eqs. 7–8](https://arxiv.org/pdf/0911.2201#page=3) relate short-time survival to spectral tails, with a sufficient square-root-generator domain condition and a weaker sharp tail requirement. [Exner and Ichinose, updated product formula, Theorems 1.1–1.2](https://arxiv.org/pdf/2012.15061) study time evolution under projections. These are prior spectral arguments. We are not modeling repeated measurements or deriving unitary evolution here.
* [Kimura, Nuida and Imai, Rep. Math. Phys. 66 (2010), Eqs. 4–5, Prop. 4](https://arxiv.org/pdf/0910.0994#page=4) give operational fidelity and monotonicity. [Marvian, Spekkens and Zanardi, Phys. Rev. A 93 (2016), §III](https://arxiv.org/pdf/1510.06474) connect speed limits with distinguishability under time translations. [Seveso et al., J. Phys. A 53 (2020), Props. 3–4](https://arxiv.org/pdf/1906.06185#page=5) address changes of support in statistical models. The target here is the specific lower cost imposed by the tetrahedral double event on a delayed control signal.
* December 31 UTC. Search of articles, indexed manuscripts, preceding and subsequent citations and earlier repository work. Not exhaustive. Neither a new extension identity nor a new general short-time law is claimed.

## Comparison and tests

A finite-dimensional unitary with smooth angle control gives a differentiable expectation. A coherent pulse measured by a fixed quantum apparatus has the standard overlap bound. A thresholded classical instrument may react arbitrarily sharply. Keep the source, reader, latency conversion and control path fixed. Test the restricted response family from 58B and a two-outcome cusp, finite-energy and heavy-tailed pulses, and the effect of reducing the angle range. Check independent spectral and delay integrals, Fourier refinement, a deliberately invalid readout and a held-out pulse scale. Tolerance $10^{-7}$ for analytic integral identities and 1% for converged surface costs. Use deterministic quadrature without event sampling. Give a finite-angle experimental comparison. Retain the narrower theorem even if a universal claim fails.

## Queries

~~~text
1 site:arxiv.org half Sobolev seminorm H^{1/2} harmonic extension Dirichlet energy boundary lifting absolute power cusp square root criterion
2 site:arxiv.org quantum evolution finite mean energy survival probability short time o(t) finite energy quantum Zeno differentiability Hambly Facchi Simon
3 site:arxiv.org information geometry Fisher Rao square root probability finite kinetic energy path speed Hellinger cusp support change quantum measurement
4 site:arxiv.org Zeno dynamics finite mean energy weak quantum Zeno product formula sufficient condition vanishing tail linear short time probability survival rate
5 site:arxiv.org time translation state finite energy action Hellinger distance detector event quantum speed limit derivative survival orthogonal subspace leakage
6 site:arxiv.org Zeno tail probability finite mean energy quantum Zeno effect Facchi Ligabo theorem decay spectral measure o(1/Lambda)
7 site:arxiv.org Quantum Zeno product formula domain H1/2 Exner Ichinose finite rank survival probability generator square root sufficient condition
8 site:arxiv.org Dirichlet space H 1/2 Fourier norm Douglas formula circle group invariant increments Hellinger integral
9 site:arxiv.org nonregular Fisher information translation family square root singularity cusp support triangular density Hellinger quantum diffusion parameter non differentiable
10 site:arxiv.org statistical speed limits measurements Hellinger distance group covariant clock asymmetry average energy finite quantum speed limits small time
11 operational distinguishability maximum Hellinger distance over measurements group invariant state metric Wootters generalized probabilistic theories fidelity reversible transformation
12 site:arxiv.org operational fidelity generalized probabilistic theories infimum measurements Bhattacharyya coefficient invariant reversible transformations
13 site:arxiv.org Hellinger distance speed limit symmetry dynamics distinguishability resource theory asymmetry general measurement clock group covariant unitary generator
14 site:arxiv.org fractional Sobolev energy metric valued maps circle H1/2 Gagliardo embedding local increments metric Besov fractional energy
15 site:arxiv.org Kimura Nuida Imai distinguishability measures entropies general probability fidelity measurement Bhattacharyya
16 site:arxiv.org coherent pulses time delay quantum overlap spectrum energy time-shift fidelity mean photon number discrimination delay Hellinger distance
17 site:arxiv.org finite energy photon coherent states Hilbert norm frequency representation electromagnetic scalar product translation-invariant photon number temporal shift spectrum energy
18 site:arxiv.org quantum time delay estimation arbitrary pulse coherent waveform spectral width shift shot noise Fisher information optical signal frequency moments
~~~
