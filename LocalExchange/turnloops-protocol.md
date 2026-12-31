# 70A · Can rotational symmetry of pair intensities alone force a law for loop phases?

31 December 2026 UTC · [Source f987f048](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f987f0485a12e1aa973db1e301e2da45886a1edd) · [Plan](../RESEARCH_PLAN.md)

## Premise to remove

[69Y](fivesky.md) identified a spin-two record under a fixed tensor law. [69Z](twoshots.md) can test dimension. Suppose the complete normalized reversal response is a continuous line in a finite-dimensional complex space, nonzero at every direction. Require only that its pairwise squared overlaps depend on angular separation. Do rotations then act by unitaries on its span? Does the phase winding imply a minimum dimension and an upper purity? Try using the finite real span of projectors, simultaneous rotation of a loop, and finite Fourier series of constant modulus. Separate representation weights from a measured mechanical generator. Screen the infinite-dimensional case separately.

## Screen

* [Chien and Waldron, Theorems 2.2, 3.2 and 4.3](https://arxiv.org/pdf/1312.5393), [SIAM J. Discrete Math.](https://doi.org/10.1137/15M1042140), relate projective equivalence to cyclic products of overlaps. In general pairs alone do not determine triple phases. Wigner's theorem on the full projective space does not directly apply to an embedded sphere. [2026 preprint, Theorem 1](https://arxiv.org/pdf/2601.01936#page=5) discusses two-point homogeneity of the atomic space of a simple Euclidean Jordan algebra. Our parameter sphere need not be the full state space or have injective transition probabilities as a function of angle.
* [Schoenberg result recalled on pp. 1–2](https://arxiv.org/pdf/1904.02538), arXiv version, characterizes real spherical positive kernels by nonnegative expansions. The step at issue is lifting an orthogonal action on projectors to a unitary action on vectors, while restricting the domain. [Direction indicators, Eqs. (2)–(6)](https://arxiv.org/pdf/quant-ph/0010085#page=1), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.86.4160), give the conventional fixed magnetic number states, their averaging rule and the role of multiplicities once the rotation action is given. [69Q](skyturn-protocol.md) covers Chern numbers. [69S](slowbend.md) had a different minimization premise.
* Screened earlier, later and adjacent literature on coherent orbits, helical or isotropic immersions, Wigner extensions, group frames, finite Fourier phase retrieval, homogeneous probabilities, projective kernels, direction references and angular momentum conservation. Indexed abstracts, accessible full papers and limited excerpts. No priority claim. Take the compact group, Fourier, spin and frame results as prior.

## Tests before computation

Compare spin-two, weight-two spin-three, higher spins and coherent mixtures using matrix exponentials, explicit rotation polynomials, local phases, arbitrary output isometries and numerical uniform direction integration. Try zeros of overlaps, conjugation, a smooth distortion, the two-coordinate non-dipole map and a finite sample spoof. Check small-loop curvature, phases and purity with independent numerical resolutions. Seed 70001, tolerance $10^{-9}$ for exact relations, five standard errors for simulated means.

Primary test conditional on exact isotropy, finite span and the reversal winding. In a programmable analogue with fully accessible outputs, draw two uniform directions independently. Launch one and apply the matched filter for the other. Overall efficiency .8, constant gain. Null — at most .95 of squared norm in spin two. Aim to reject at 6,100 matches in 40,000 independent launches. Alternative pure spin two. Include absences, total absolute bias .002, require both risks below .001. Other tests diagnostic. A finite scan cannot itself prove exact isotropy.

## Amendment after the primary risk calculation

The planned alternative has binomial miss probability .00120019, above .001. Withdraw that design. Preserve it as the first variant. For a fresh experiment keep the same threshold fraction .1525 and use 150,000 launches with 22,875 matches, based on the tail bound $\exp(-2N\cdot.0055^2)$. Allocate .0005 per direction of error to this revised design. No reuse of earlier data and no joint rejection rule. This is a revision after calculation, not a successful initial registration.

## Search log

~~~text
site:arxiv.org covariant encoding direction spin coherent fixed magnetic number superposition total spin unknown direction Bagan Peres optimal states direction transmission
site:arxiv.org spherical orbit spin angular momentum covariant pure state encoding direction arbitrary spin mixed multiplicities Holevo Peres m same
site:arxiv.org helicity polarization flip scattering spin angular momentum transfer to detector Chern number environment representation photon spin 2 angular momentum recoil cross section
site:arxiv.org helicity difference photon scattering amplitude Wigner d fixed helicity difference minimum J Jacob Wick spin spherical harmonic
site:arxiv.org purity asymmetry of twirled state SU(2) dimension resource direction reference Schur Lemma pure orbit covariance mode
site:arxiv.org "spin weighted" monopole harmonics Chern line bundle dimension lowest Landau level isotropic kernel sphere spin 2
site:arxiv.org angular momentum light matter conversion circular reversal transfer photon recoil orbital matter helicity scattering Beth photon torque wave plate
site:arxiv.org SU(2) rotationally covariant spin quantum channel complementary helicity directional quantum reference disturbance angular momentum
site:arxiv.org quantum reference frame covariance purity dimension encoding anti parallel direction spin fixed m 2026 multipoles
site:arxiv.org spin 2 degree four coherent states minimum purity asymmetry covariant direction spherical coherent dimension Landau level quantum optical
"Wigner's theorem" "coherent states" symmetry transition probabilities homogeneous orbit projective sphere unitary representation generalized coherent states rotational invariance kernel
"transition probabilities" "coherent states" "Wigner" isometry preserves transition probabilities unitary group coherent states restricted subgroup symmetry homogeneous spaces Wigner rigidity
"two point" "projective space" isometric embedding spheres real complex projective Euclidean harmonic maps helical immersions rotation invariant Calabi rigidity sphere transition probability amplitude
"helical immersions" sphere complex projective space equivariant CP homogeneous finite type sphere classification
site:arxiv.org "complex projective space" helical sphere isometric immersion equivariant rigidity two point homogeneous sphere finite maps transition probabilities
"projective" "isotropic" sphere complex projective space preserving distances embedding harmonic kernel two-point homogeneous rigidity unitary representation
"distance preserving" homogeneous spheres projective space Veronese preserving inner products group unitary representation finite dimensional spin coherent
"positive definite" isotropic kernel sphere "phase" complex vector line bundle rotations Schoenberg absolute value of inner product symmetry projective Wigner
"transition probabilities" "two-point homogeneous" Wigner theorem rigid group covariance nonorthogonal pure state projective embedding sphere quantum
site:arxiv.org "Wigner's theorem" restricted sets Bargmann invariants Gram matrices transition probabilities even phase varieties quantum states homogeneous spaces
site:arxiv.org rank one projectors polynomial factorization unit sphere Laurent algebraic spinor coherent states classification maps CP1 to CPN polynomial finite type maps
"restriction" Wigner theorem preserving transition probabilities coherent states "rigidity" group representation projective symmetry finite spin states Gram arxiv
"homogeneous" "quantum transition probability" unitary rotations symmetry transition probabilities sphere reconstruction quantum geometry
"rigidity of isotropic maps" projective space equivariant helical immersions harmonic polynomial
"polynomial maps" "sphere" complex projective space algebraic projectors maps two spheres factorization rigidity harmonic polynomial maps
site:arxiv.org finite rank invariant kernels sphere Schoenberg Legendre harmonic eigenfunctions rotation invariant dot product kernels finite rank zonal harmonics
site:arxiv.org Gram matrices equivalent frames projective unitary equivalence Bargmann invariants pairwise overlaps cyclic Wigner finite frames unitary tomography
site:arxiv.org spin coherent kernels projective states "transition probabilities" recovering phases rigid geometric phases Gram unitary homogeneous orbit S2
site:arxiv.org mappings complex unit sphere sphere bi-homogeneous polynomial Hermitian maps factorization norm maps unitary irreducible polynomial invariant sphere
"Clebsch-Gordan" superposition inequivalent irreducible "covariant" direction states transition probabilities isotropy unitary state estimation direction n fixed m
"quantum" "transition probability" sphere two point homogeneous rank one projectors Wigner theorem rotation groups reconstruction of quantum mechanics coherent orbit
"Bargmann invariants" "symmetry" transition probabilities unitary loops phase Wigner coherent states rotation invariant 2026 kernel
"finite dimensional" transition probabilities rotations circle trigonometric polynomials quantum states translation invariant Wigner theorem coherent line unitary
site:arxiv.org projective configuration symmetry group unitaries Gram phases continuous Wigner transition probabilities homogeneous compact group representations circle triple invariants
"one parameter" "quantum states" Wigner theorem automorphism unitary orbit homogeneous curve stationary transition probabilities Bargmann phase quantum geometric
site:arxiv.org rotationally symmetric transition probability sphere "Bargmann" covariant embedding overlap classification symmetry projective representations phase
"constant modulus" "trigonometric polynomial" monomial phase retrieval Fourier finite dimensional circle unit modulus all pass
"projective unitary equivalence of finite frames" journal Chien Waldron DOI
"Generalizations of Schoenberg's theorem on positive definite kernels" DOI theorem 1
~~~
