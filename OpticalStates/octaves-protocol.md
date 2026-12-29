# 40U · What can a ladder of equal ratios hide?

29 December 2026 UTC · [Source 15d874f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/15d874fcf5967f69a7d16a0b2278152b4d1a4c51) · [Plan](../RESEARCH_PLAN.md)

## Screen

[40T](lightline.md) used all continuous dilations. Try to break it using a device covariant only under frequency doubling. Use a known current model with particle production. Compare the surviving **one-current-excitation probability** for two narrow bands an octave apart and one in between. Determine which response a finite experiment could actually measure. Check a second independent exact ratio.

* [Bischoff and Tanimoto, §4.2, Lemma 4.2, Theorem 4.3 and Remark 4.4](https://arxiv.org/pdf/1111.1671#page=24) already supply the decisive mechanism. In the neutral free complex fermion representation an incident current excitation is a particle-hole packet constant at fixed positive sum. A bounded upper-half-plane inner multiplier on fermions induces a unitary endomorphism of the current right half-line. Except for translations and a gauge factor it can change current excitation number. [Longo and Witten, §3](https://arxiv.org/pdf/1004.0616#page=9) and the [40T sources](lightline-protocol.md) give the background. Treat particle production and the embedding as prior.
* [Goldstein et al., Figs. 2–3](https://arxiv.org/pdf/1208.0319#page=4) discuss probabilities and spectra of inelastic microwave scattering from a specific quantum impurity. The device considered here is an exact mathematical construction on a current net without that microscopic model. [Cyclic scattering, discussion of log periodicity](https://arxiv.org/pdf/hep-th/0312141#page=6) and [character-automorphic functions, §2.3](https://msp.org/apde/2024/17-7/apde-v17-n7-p10-s.pdf#page=7) are neighboring ideas. Treat geometric sequences of Blaschke zeros, inner multipliers with phase characters and the density of incommensurate dilation subgroups as prior mathematics. The [earlier affine argument](fraction-proof.md) allows arbitrary periodic energy responses in an isometry, with no half-line locality.
* Remaining comparison is exact doubling covariance on the **whole neutral net representation**, quantitative weight outside its one-excitation sector, and how the conclusion changes with a second ratio. Public manuscripts, some abstracts and snippets, incomplete forward citations. No priority claim.

## Fix the comparison

Use zeros $2^k\exp(i\theta)$ at integer $k$ on the upper half-plane, with frequency in units of a fixed positive reference. Normalize convergent tails. Set $\theta=\pi/12$. Hold out $\pi/2$, the identity and a pure translation. Test phase cancellation in the full neutral sector, retain the complex conjugation on the hole, and compare to a deliberately finite set of resonances. Use total frequency probabilities uniform in relative offset ±0.001 with centers $1,\sqrt2,2$ and a log-spaced scan. Evaluate projections by direct complex integration and a distinct summation or contour method. Change tail truncation, quadrature, endpoint handling and bandwidth separately. Require numerical agreement $10^{-6}$ at the specified bands and bound errors for the primary test if feasible.

Use a single ideal one-excitation input per trial and score a resolved multi-excitation output by one, including all launches in the denominator. Compare with the zero score of any 40T junction. Use the center 1 as the primary band regardless of result, a 0.01 absolute bias budget on probability, a midpoint threshold and a Hoeffding 1% size and miss target. Other bands are diagnostic. Consider missed soft modes, losses, splitting to other ports and apparent multiphoton background. An ideal global number measurement here is a spectral question about asymptotic states. It does not represent a turnkey local detector.

## Queries

~~~text
1 site:arxiv.org infinite particle production Longo Witten U(1) current endomorphism example particle number scattering operator Tanimoto Bischoff pair spectrum projection single particle form factor
1 site:arxiv.org scattering Longo Witten endomorphism u(1) current fermion second quantization preserves one particle space boson fermion correspondence inelastic spectrum bosonic
2 site:arxiv.org bosonization single plasmon single photon scattering frequency dependent fermionic phase Fermi sea single boson probability excitation splitting electron hole amplitude Leviton edge magnetoplasmon noninteracting scattering resonant level
2 site:arxiv.org single photon inelastic scattering Kondo model Toulouse point phase shift elastic amplitude inelastic Anderson impurity photon distribution Ohmic circuit
3 site:arxiv.org current net Longo Witten endomorphism blaschke product discrete scale invariance dilation logarithm periodic inner functions scattering amplitude renormalization group quantum field theory massless
3 site:arxiv.org classification translations inner function massless scattering strictly local Poincare covariant U(1) chiral standard pairs periodic dilation symmetric Blaschke product discrete scale invariance
4 site:arxiv.org massless current net U(1)-current particle creation inner functions fermion Longo Witten Bischoff Tanimoto inelastic scattering explicit formula one particle projection
4 site:arxiv.org "Longo-Witten" "particle number" U(1) current fermion dilation canonical inner function endomorphisms characterization all
5 site:arxiv.org resonant level photon inelastic scattering elastic amplitude exact Toulouse frequency probability plasmon logarithm Josephson impurity 2025 integrability photon splitting
5 site:arxiv.org inelastic photon probability Kondo Toulouse point photon scattering probability amplitude formula exact universal energy redistribution quantum impurity
6 Blaschke product automorphic function discrete dilation upper half plane multiplicative periodic inner functions zeros geometric sequence periodic under hyperbolic automorphism
6 site:arxiv.org Automorphic inner functions hyperbolic cyclic group Blaschke product geometric zeros dilation invariance annulus
7 site:arxiv.org 'Longo-Witten' 'dilation' inner function commuting with one dilation discrete group log periodic Blaschke product discrete scale symmetry
7 site:arxiv.org periodic inner functions log periodic scattering multiplicative cyclic conformal field theory Longo Witten S matrices Blaschke zeros discrete scale invariance particle production
8 site:arxiv.org cyclic S matrices discrete scale invariance exact scattering periodic rapidity production RG limit cycles causality two dimensional integrable log periodic scattering amplitude
8 site:arxiv.org energy loss probability photon decay bose fermion correspondence pair current projection non Gaussian one particle probability massless Bischoff Tanimoto quantum optics current U(1)
9 site:arxiv.org Blaschke products interpolating separated zeros hyperbolic automorphism fixed point dilation upper half plane automorphic inner functions character infinite product H infinity
9 site:arxiv.org scale invariant photon impurity logarithmic periodic phases geometric hierarchy resonances inelastic microwave scattering Bose fermion scattering inelastic probability Toulouse point logarithm
~~~
