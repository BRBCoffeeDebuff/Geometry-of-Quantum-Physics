# 57K · Does a fourth lamp restore some of the sphere’s extra information?

31 December 2026 UTC · [Source 7ba83e5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7ba83e55842cbfcfd1b8ad603c83a70fd7040727) · [Plan](../RESEARCH_PLAN.md)

## Comparison and screened overlap

Keep the [57H cosine record](spherepair.md). Compare arbitrary reading with randomized quantum binary measurements for a noisy regular tetrahedral qubit analyzer. Test the rule that reports a random one of the two largest projections. Seek a finite upper bound without assuming affine classical responses. Check the ideal quantum table independently.

* [Oszmaniec et al., PRL 119 (2017), text after Eq. (5) and supplement](https://arxiv.org/pdf/1609.06139#page=3) and [preprint Theorem IV.2, construction after (32)](https://arxiv.org/pdf/2611.33559#page=8) already give the projective-mixture threshold $\sqrt{2/3}$. [57J](threecircles-proof.md) gives agreement of the two comparison classes at three outputs. It uses the median identity for three numbers.
* [Zhang & Chitambar, PRL 132 (2024), Theorem 2](https://arxiv.org/pdf/2309.09960) simulates noisy four-output qubit measurements at visibility one half from a continuous parent POVM. [Renner, PRL 132 (2024)](https://doi.org/10.1103/PhysRevLett.132.250202) proves noisy compatibility. Those input densities are affine in the state. The present hemisphere density vanishes on a whole half sphere and carries a different resource.
* [Finch, Mean Width of a Regular Cross-Polytope, preprint p. 1](https://arxiv.org/pdf/1112.0499) states the known mean width $3\arccos(1/3)/\pi$ at edge one. The support of the top two tetrahedral projections suggests this shape. [Breiding et al., Advances in Mathematics, Theorem 2.26](https://arxiv.org/pdf/2109.14996) gives injectivity of the cosine transform on projective measures. Prefer a finite comparison if possible.
* Searched measurements, classical simulation, steering and convex geometry including subsequent literature. Several returned papers concern different tasks. No comprehensive index access or claim of originality.

## Disproof and checks fixed before computing

Prepare the 12 ordered edge directions of a unit Bloch tetrahedron, uniformly. Score label $i$ at zero, label $j$ at −2, and either other label at +1 on ordered input $ij$. Require the exact best classical score over all readers, an attaining single family for every pure input and an analytic comparison to the projective threshold. Test the claim that three-output equivalence extends to four. Use angular integration, constructive sampling, independent spinor probabilities and the known octahedral width. Include a nearest-vertex control and a projective mixture. Require deterministic agreement to $10^{-7}$ on resolved integrals and six standard errors plus five counts on random tests. Seed 55711.

Use a single exploratory design with one million launches and .005 total error budget. Include all invalid gates at −2. Use a .002 systematic score allowance with .001 failure probability, and .004 one-sided sampling probability. Contrast 99%, 99.9% and perfect valid reporting at unit visibility. The costs and sensitivities are mathematical design inputs. The optical realization needs separately verified preparation isolation and calibration.

## Queries

~~~text
1 tetrahedral POVM Kochen Specker hemisphere classical simulation qubit uniform sphere direction SIC optimal contrast threshold visibility 0.9598
2 site:arxiv.org tetrahedral qubit POVM 'projective-simulable' classical simulation noisy SIC visibility cube sin Werner hidden variable Kochen Specker
3 site:arxiv.org qubit POVM 'tetrahedron' uniform distribution sphere hidden variable projection positive response cosine density model qubit projective simulator local hidden state joint measurability
4 site:arxiv.org qubit all POVMs compatible half visibility Renner Zhang Chitambar Bloch sphere antipodal outcomes tetrahedron projective simulable 2025
5 site:arxiv.org quarter sphere integral absolute maximum coordinate uniform sphere mean width cube octahedron support function expectation absolute coordinate maximum arctan
6 site:arxiv.org zonoid equivalence cosine transform uniqueness symmetric measures sphere integral |x dot y| inversion Funk Hecke even density
7 site:arxiv.org semi-device independent qubit SIC POVM detector visibility 0.9598 hemisphere simulation classical measurements hidden variables qubit models 2026
8 "octahedron" "mean width" arctan regular octahedron mean support sphere 3d integral mean width Finch 3 sqrt2/pi
9 site:arxiv.org exact mean width regular octahedron Mean width regular polytopes Finch formula crosspolytope
10 site:arxiv.org simulation Werner tetrahedral symmetric informationally complete 'POVM' projective measurements hemisphere classical simulation response top two outcomes
11 site:arxiv.org POVM qubit postprocessing random spin measurement 'antipodal' response functions symmetric tetrahedron steering visibility classical ontological model Werner Renner Zhang 2026
12 site:arxiv.org "cosine transform" sphere signed even measures inverse injective nonzero spherical harmonics Gegenbauer Legendre coefficients zonoids
13 site:arxiv.org spherical cosine transform injective inverse even finite harmonics sign bounds cubature Funk Hecke
14 site:arxiv.org tetrahedral SIC qubit visibility simulation 95.97% generalised measurements orthogonal projective qubit classical hidden variables 2025 2026
~~~
