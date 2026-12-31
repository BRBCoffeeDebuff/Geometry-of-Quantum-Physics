# 43R · Can a joint minimum fix the port and its weight?

30 December 2026 UTC · [Source f7bb187](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f7bb1872ffc1d0664155b3d9861cef4d4684e4db) · [Plan](../RESEARCH_PLAN.md)

## Minimal comparison

Prepare a coherent state vector $F(g)$ for each norm-one complex control vector $g$ with $m\ge2$ entries. Fix the physical phase convention across all preparations. Apply independently controlled phase turns in a basis $U$ of the **input** vector, before $F$, and read their joint Fourier shifts as in [43P](phasebill-proof.md). Assume no linearity, locality or probability calibration of $F$. Try a common phase with unit character, then remove it. Can minimum total harmonic cost force exactly one unit shift? Does testing only one basis leave arbitrary probabilities? Can changes of basis force linearity with a quantitative bound?

## Screen

* [Humphreys et al., Eq. (1)](https://arxiv.org/pdf/1307.7653#page=2), [PRL 111](https://doi.org/10.1103/PhysRevLett.111.070403), start with occupation numbers summing to $N$ in a multiphase interferometer. [Marvian and Spekkens, modes of asymmetry](https://doi.org/10.1103/PhysRevA.90.062110), [harmonic decomposition](https://arxiv.org/pdf/1312.0680), and [43P](phasebill-protocol.md) cover Fourier weights. Nonnegative occupations, fixed total and a linear preparation already give the elementary one-photon result. Here the Fourier labels can start with either sign. [26L](../Fields/ladder-proof.md) treats instead a splitter on tensor products of independent input preparations.
* [Hokamp, Theorem 2.6(b,d)](https://arxiv.org/pdf/2011.05272#page=3), manuscript quoting Nagel and Rudin Theorem 4.6, gives irreducibility and orthogonal decomposition by harmonic bidegree. [Roy and Suda, complex spherical designs and codes](https://arxiv.org/abs/1104.4692), manuscript, treat tests via these spaces. [Agranovsky, Theorem 2](https://arxiv.org/pdf/1003.6125), manuscript, considers holomorphic extension on families of complex lines. The remaining question is how much of a nonlinear component is detected by joint phase readings, averaged over bases, and which hypotheses buy the gain law.
* [23A](../StateGeometry/screen.md) reviews phase group results. The conventional derivation uses linear optics and squared lengths. The distinction here would be an operational test for the **assumed preparation map**, not a derivation of probability from no probability rule. Public texts, abstracts and selected citation trails. Exact priority unestablished.

## Frozen comparison

1. Derive the least total cost under a common phase response of one step. Test mean-only, arbitrary integer winding, a phase hidden from ray measurements and a nonlinear map sending squared weights $p_i$ to normalized $p_i^2$. Seek a sharp inequality on the average probability of missing the desired joint labels versus the distance to a complex linear map. Check whether a unitary change of inputs before the device can be replaced by a change of output labels.
2. Test two and three ports, including 70/30 and 60/30/10. For two controls with $x=|g_1|^2$ use the cubic pair $((4x-3)g_1,(4x-1)g_2)$ and verify normalization. Try an independent higher harmonic and hold out a third dimension. Compare direct controlled path recombination with an independent harmonic decomposition or exact angular integrals. Refine phase grid and basis sampling separately, record seeds and sampling uncertainty. Require $10^{-8}$ for resolved polynomial comparisons and four standard errors for a specified random-basis average.
3. Primary comparison is a balanced two-component input to a real Hadamard basis followed by the cubic pair versus identity. Use five equally spaced phase values per control. Read the event outside the two allowed residues, including all rejected or missed readings in the bias budget. One test, bias at most .1 of contrast, size and miss .01. Note how aliasing can fake success and what happens with a general programmable classical wave device.

## Queries

~~~text
1 site:arxiv.org quantum measurement joint phase estimation photon number multiple optical phases U(1)^d simultaneous rotations Fourier amplitudes total photon fixed
2 site:arxiv.org modes of asymmetry Abelian characteristic functions U1 Fourier irrep charge decomposition Marvian Spekkens pure states equivalence
3 site:arxiv.org toric geometry complex projective space moment map probabilities Born rule phase torus action Fubini Study simplex holonomy
4 site:arxiv.org geometric derivation Born rule symplectic action angle coordinates momentum map quantum measurements phases
5 site:arxiv.org equivariant holomorphic map degree one projective space phase coordinates Hardy ball homogeneous holomorphic degree total one torus
6 site:arxiv.org full counting statistics charge transfer multi terminal minimal excitation single particle probability winding number multiple contacts pump
7 site:arxiv.org multiphase estimation fixed number photons grid integer Fourier phase array quantum interferometer covariant measurements total energy simplex
8 site:arxiv.org counting statistics noninteracting fermions joint multiple terminal probabilities generalized binomial Abanov bounds
9 site:arxiv.org geometric phase single photon paths interferometer phase shift occupation probability Aharonov Anandan Berry phase expectation photon number
10 Born rule quantitative derivation additivity splitting independent phase torus moment mapping amplitudes geometric probability quantum physics
11 site:arxiv.org noncontextual quantum probabilities fine graining split modes Born rule Gleason partition weights 2026
12 site:arxiv.org minimal noise quantum pump charge one multichannel topological winding geometric phases Fourier energy
13 site:arxiv.org multiparameter estimation photons fixed total number d+1 arms phases unitary |n1 optimal photonic Humphreys
14 site:arxiv.org probabilities moment map diagonal torus Fubini study complex projective space components squared expectation value quantum states
15 site:arxiv.org zeros distribution phase multi terminal charge transfer noninteracting Kambly Ivanov joint restrictions
16 site:arxiv.org derivation Born rule phase invariance fine graining unitary splitting Gleason quantum measurement stable approximate
17 site:arxiv.org first eigenvalue rigidity energy sphere to sphere degree one identity minimizer spherical harmonics stability Poincare
18 site:arxiv.org complex sphere Hopf equivariant maps first harmonics lower bound degree Hopf fields energy horizontal sublaplacian CR spherical harmonics
19 site:arxiv.org holomorphic polynomial maps unit sphere to sphere homogeneous circle equivariant Veronese rigidity linear
20 site:arxiv.org harmonic maps complex projective space energy degree one minimum Kaehler CPn characterizes linear unitary isometries
21 site:arxiv.org Hopf fibration isometry rigidity equivariant connection preserving Dirichlet energy U(1) projective maps
22 site:arxiv.org Fourier analysis sphere bihomogeneous harmonic sublaplacian spectrum S2n-1 Kohn laplacian eigenvalues
23 site:arxiv.org U(n) complex spherical harmonics H(p,q) irreducible subspaces Folland Rudin unit ball multiplicity
24 site:arxiv.org H(p,q) dimension harmonic polynomials sphere complex variables Folland decomposition harmonics polynomial action of U(n) invariant space
25 site:arxiv.org Hardy space complex unit sphere restrictions complex lines holomorphy hyperplanes Forelli theorem characterisation torus analyticity
26 site:arxiv.org property testing linearity over complex sphere irreducible representations quantum states group testing linear isometry Fourier
27 site:arxiv.org random bases irreducible representations complex unit sphere Welch design U(d) symmetric sector harmonics moment test for linear maps
28 site:arxiv.org Schur lemma frame property projective 2 design all bases Gleason stability approximate complex sphere 2026
29 site:arxiv.org 'Rudin' 'irreducible' unit sphere 'H(p' 12.2.2 Moebius invariant subspaces unitary invariant subspaces complex sphere
30 site:arxiv.org Rudin invariant spaces complex unit sphere H(p,q) theorem Nagel Folland unitary irreducible complex sphere
31 site:arxiv.org complex spherical designs Roy Suda harmonic polynomials bidegree dimension irreducible U(d) Harm
~~~
