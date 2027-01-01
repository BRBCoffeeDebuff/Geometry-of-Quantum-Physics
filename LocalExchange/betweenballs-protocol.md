# 71H · What is the invariant spacing for unequal meters?

1 January 2027 UTC · [Source 70951c9c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70951c9c66c6804f9404449e8a645b6e604a18dc) · [Plan](../RESEARCH_PLAN.md)

## Screen

For equal-time double cones of radii r and s at spatial center distance $d>r+s$, seek a bound on the residual angle in [71G](meterdistance.md) from a wedge separating the cones. Try to optimize the position of the plane and identify when the bound is strict for fixed geometry. The sharp asymptotic coefficient is a separate problem.

[Brunetti, Guido and Longo, Theorems 2.3 and 2.5](https://arxiv.org/pdf/funct-an/9302008#page=15), [CMP](https://doi.org/10.1007/BF02096738), give conformal modular covariance, duality and reflection. [Longo et al., §3.3 and Corollary 4.3](https://arxiv.org/pdf/1806.04967#page=10), [published](https://doi.org/10.1007/s00023-019-00820-4), treat the wedge representation and helicity decomposition. [Buchholz, D'Antoni and Longo, Proposition 3.1, (3.2)](https://arxiv.org/pdf/math-ph/0603083#page=10), [published](https://doi.org/10.1007/s00220-006-0127-9), fix the nested operator including the unitary factor. The underlying geometry of inversive distance is established, see e.g. [arXiv:1703.09338](https://arxiv.org/abs/1703.09338) on circle geometry, preprint record. None of the geometric identities alone specifies the rank of a detector table.

Searched classical inversive distance, conformal comparisons of balls, modular and correlation estimates and subsequent applications. Some text available as abstracts only. No priority claim. Restrict the conformal action to the known free comparison spaces. Avoid assigning conformal transformations to laboratory instruments.

## Predeclared checks

Compare extremizing the sum of the two inverse hyperbolic cosines by direct one-dimensional optimization with the geometric formula from inversion, and verify the mapping of the half-space and smaller sphere by sampling their surfaces. Include near contact, a far pair, disparate sizes and a missing wedge allowance. Seed 71008. Require inverse radius ratios to agree to $10^{-8}$ and surface errors below $10^{-8}$ after normalization. Challenge the naive replacement by $(rs/d^2)^2$ near contact by comparing geometries, without assuming that a failed upper-bound calculation supplies a saturating field.

Use the same three-bin comparator, effect and 30,000 pairs as [71F](threebins-protocol.md). Ask which equal spacing or unequal configurations fit a .007 finite separation budget plus .003 other bias. Track both risk bounds using the certified error and the original .06 singular value threshold. This is a theoretical refinement of one design, without new hypothesis tests on the simulated samples.

## Search log

~~~text
site:arxiv.org conformal Rogers double cones relative distance two disjoint balls mutual information conformal invariant inverse radius radial quantization cross ratio concentric Maxwell
site:arxiv.org Haag duality compactified Minkowski double cone causal complement conformal inversion observable massless Maxwell conformal field modular covariance
site:arxiv.org conformal transformations spacelike double cone to causal complement concentric vacuum mutual information operator norm ball radius ratio clustering standard subspaces
site:arxiv.org conformal modular distance inclusion translated double cones radius cross ratio Buchholz operator norm inner distance singular values vacuum correlation bound 2025
site:arxiv.org "conformal cluster" sharp estimates maximal correlations operator angle chiral interval lowest weight conformal fixed
site:arxiv.org optimal correlation separated regions CFT angle standard subspaces operator maximal covariance conformal Hermitian operator bound exponent conformal Hamiltonian
site:arxiv.org "angle" real Hilbert standard subspaces entropy correlation modular projection angles Slepian conformal split bound Longo
site:arxiv.org "Haag duality" "Dirac-Weyl" conformal compactification Minkowski complement double cones Haag duality Brunetti Guido Longo conformal group representation
site:arxiv.org "concentric" conformal "mutual information" "balls" Casini Huerta two spheres transformation radius operator product dimensions leading term
"angle" "maximal correlation" "quantum field theory" free field separation operators normalized connected correlation modular operator bound real subspaces Longo 2026
"conformal" "inner distance" half space wedge double cones logarithmic radius Haag duality modular localization quarter product point Brunetti
site:arxiv.org "inversive distance" two disjoint spheres hyperbolic plane Coxeter log radius ratio Mobius balls
site:arxiv.org "wedge" "double cone" conformal group modular dilation wedge onto double cone lightcone conformal net Buchholz Hislop
site:arxiv.org "cluster" "wedge" "conformal" free field estimate inner distance estimate 2025 split property conformally invariant
site:arxiv.org "cross ratio" "mutual information" CFT disjoint spheres Casini Agon conformal blocks embedding distance radius ratio spin operator decay
site:arxiv.org standard subspace angle modular operator "sech" polariser norm projection ∆ correlation real subspace Longo
site:arxiv.org "polariser" "modular" Longo standard subspace $cosh$ operator bounded entropy projection
site:arxiv.org "maximal correlation" conformal field theory "sech" modular transfer singular values between double cones free bosons
site:arxiv.org "maximal" "correlation" sharp bound angles "modular operator" two algebras conformal gap modular nuclearity field isometric
site:arxiv.org "quarter" "modular" "real subspace" operator norm L2 nuclearity maximal correlation lowest weight
site:arxiv.org "Bisognano-Wichmann" free electromagnetic field modular conjugation wedge reflection integer helicity BGL antiunitary
"3/8" asymptotic free Maxwell correlation ball conformal clusters two disjoint balls canonical correlations electric magnetic field smeared fractional laplacian capacitance
~~~
