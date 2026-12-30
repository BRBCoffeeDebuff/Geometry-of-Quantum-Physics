# 43A · Can one short-pulse variance replace the four-point premise?

30 December 2026 UTC · [Source e4746af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e4746af0baf2bc1476c05a91398ebb29a906831b) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Keep [42Z §1](shortcomm-proof.md). Ask if a two-point condition, for instance $r^2\operatorname{Var} J(D_r f)\to0$ for one smooth nonzero compact real $f$, suffices. Separate commutation on a polynomial domain from compatibility of the field with local **bounded** operations. If the first proof requires an extra algebra assumption, make it explicit and try to confine it to one cut.

* [Nikolov and Todorov, Remark 3.2 and Theorem 4.1](https://arxiv.org/pdf/hep-th/0009004#page=9) explain how spectral support and strong distributional locality control rationality and pole orders. A uniform pole limit need not be the two-point order just by this argument. [Mund, Theorem 1](https://arxiv.org/pdf/1012.1454#page=5) is an algebraic Jost–Schroer result with massive particle hypotheses. The [42Z screen](shortcomm-protocol.md) covers conformal currents and the older scalar criterion. Do not borrow a massive particle shell.
* [Dybalski and Morinelli, Lemmas 3.7–3.9](https://arxiv.org/pdf/1909.12809#page=9) split standard real subspaces with a compatible projection. [Morinelli et al., §3.5](https://arxiv.org/pdf/1806.04967#page=12) give chiral one-particle spaces. [Garbarz and Palau, Eqs. (28)–(37)](https://arxiv.org/pdf/2209.00035#page=9), [Camassa et al., Theorem 4.3](https://arxiv.org/pdf/1109.2064#page=17) and [Borchers' relation, Theorem 2.2 here](https://arxiv.org/pdf/1807.04707#page=6) cover known current and thermal modular data. Use standard Tomita–Takesaki theory. Give a direct log-coordinate check of half-line duality with all constants.
* [Carpi and Tanimoto, introduction](https://arxiv.org/pdf/2103.16475#page=1) and [Carpi et al.](https://arxiv.org/pdf/1503.01260) explain the difficulty of strong locality for unbounded fields. [Bostelmann et al., Theorem 3.7](https://arxiv.org/pdf/0711.4237#page=22) impose further phase space assumptions on scaling limits. Search included older and newer treatments of localization, affiliation, one-particle modular restrictions and short distance control. Limited open coverage. The proposed step is carrying geometric scaling from the span of one field on the vacuum to **products of two** by testing against the opposite bounded algebra, without assuming such covariance of the entire theory. No priority claim.

## Frozen comparison

1. Derive the possible two-point function first. Try half-line modular theory to establish precisely what is needed in 42Z. Check the support, modular sign, domains, completeness, one-field projection and the role of the opposite ray. Do not silently assume a product is essentially self-adjoint or that polynomial locality implies strong commutation. Document the status under weaker conditions.
2. For independent numerical checks use weights $h_\pm(t)=\exp[-(\log|t|)^2/(2s^2)]$ on the two opposite rays, continued by zero. Compare direct signed-time integrals, logarithmic spectral integration and the modular ratio for widths .25, .5, 1 and held out 2. Absolute tolerance $10^{-7}$ under refinement. Check finite windows, wrong sign, a wrong factor of two in the argument and a pair of independent thermal marginals.
3. At $s=1$ measure equal signs after local attenuation with power transmission .8 and independent unit vacuum contributions in calibrated normalized quadratures. Compare the two-ray vacuum to independent marginals. Allow .005 probability bias, .01 directional error, independent triggers and midpoint. Verify by sampling seed 4301. Distinguish a Gaussian realization of the same numbers from tests of the algebraic premises.

## Queries

~~~text
1 rationality Wightman functions Huygens locality without conformal invariance bounded pole order two point current chiral fields dimensional pole bound Nikolov Todorov
2 chiral field locality translation positive energy rational correlation functions poles conformal invariance without Möbius symmetry Wightman one-dimensional fields pole bounds energy bounds unitarity
3 Jost Schroer theorem chiral Wightman field abelian U(1) current rationality 2 point instead of scaling dimension two dimensional CFT Driessler
4 chiral field Lie conformal algebra positive definite invariant Hermitian form without conformal vector vertex algebra unitarity weight one generators dimension uniqueness
5 modular unitaries chiral nets dilation covariant reconstructed from two point functions field invariant modular covariance Borchers subspace Fredenhagen Jörss
6 Buchholz Verch scaling limit identity localized field bounded expectation energy commutant UV operator product bounds short distance identity OPE convergence
7 scaling degree energy bound pointlike fields two point distributions vacuum scaling bound commutant bounded operators Fredenhagen Hertel Jost Schroer
8 site:arxiv.org current positive energy Huygens field local rationality pole order Wightman positivity Cauchy Schwarz Reeh Schlieder unitary
9 "modular" "one-particle" real subspaces cyclicity projection half-line chiral extension Tomita reconstruction Bisognano Wichmann local fields second quantization
10 one-particle projection preserving wedge standard subspace elementary particle modular group Haag duality proof Bisognano Wichmann Mund Brunetti Guido Longo
11 one-particle Haag duality U(1) current standard real subspace symplectic complement half line modular operator dilations explicit translations positive energy arxiv
12 conformal field theory scaling from modular group one particle standard subspaces Möbius covariance chiral Fredenhagen Jörss affiliated fields half sided inclusions Borchers
13 chiral quantum field theory current Wightman affiliation strong locality fields Jost Schroer criterion polarization free generator modular localization subnets standard subspaces Longo Witten
14 U(1) current standard subspace Haag duality half-line H(R_+) modular operators logarithmic Longo Morinelli net distributions circle derivatives massless scalar
15 site:arxiv.org chiral current standard subspace half line modular operator H(R+) dilations symplectic complement current relative entropy derivative duality
16 Mund algebraic Jost Schroer theorem temperate polarization free generators affiliated operator free subspaces Wightman wedge fields theorem
17 chiral Wightman fields unitary vertex algebra strongly local affiliated closable linear fields on common core conformal nets arxiv energy bounds Carpi
18 Tomita modular operator Weyl algebra chiral current Rindler vacuum logarithmic coordinates coth Unruh modes halfline KMS Bisognano Wichmann
~~~
