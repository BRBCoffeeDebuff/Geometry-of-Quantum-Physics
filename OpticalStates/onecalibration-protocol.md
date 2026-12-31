# 57U · Can one nonsplitting calibration fix a whole family of receipts?

31 December 2026 UTC · [Source f9b9eb2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f9b9eb22735f9520bae108397d2cf5f888df267d) · [Plan](../RESEARCH_PLAN.md)

## Before calculation

For a single finite complex input space of dimension $n$, fix a subspace $S$ of rank $d$ with $0<d<n$. Each output basis has its own probability law of nonnegative real amounts with fixed sum $d$. Assume aligned rays in $S$ receive one and rays perpendicular to $S$ receive zero. Require that the joint law on any specified subset of orthogonal rays is unchanged by the completion. No simultaneous hidden assignment across incompatible settings. This uses hypothetical access to all bases, including mixing any temporal modes being counted. It is much stronger than checking one physical two-port network.

Seek the smallest extra calibration forcing whole amounts. First try none. Then try one mixed ray with output supported on zero and one, leaving its probability unspecified. Test whether conditional moments on orthogonal complements constrain fractional readings at every other ray. Ask whether the complete law must then agree with projection determinants without assuming a pre-existing particle interpretation. Examine dimensions two, three, four and larger, including rank one and one empty mode. A counterexample must realize actual joint probabilities in every context. No assumption that a physical action unit follows from dimensionless input calibration.

## Prior work

* [Gleason, 1957](https://doi.org/10.1512/iumj.1957.6.56050), as stated in [Wallach, Theorem 1](https://arxiv.org/pdf/quant-ph/0002058), fixes positive ray functions of constant frame sum in dimension at least three. Wallach's extension concerns tensor-product rays. Our [54-series and later isolated-port comparison](isolatedport-proof.md) already uses ordinary Gleason for one outcome label. Treat it as prior.
* [Lyons, Publ. Math. IHÉS (2003)](https://doi.org/10.1007/s10240-003-0016-0), [Eq. 1.1 and §3](https://arxiv.org/pdf/math/0204325), gives the determinantal inclusion law. Projection sampling by orthogonalization and conditioning are established. The issue here is deriving it from a different input of real-valued receipts with a single calibration. See [57R](oneturnmatrix-proof.md) and [57S](twoturnmatrix-proof.md) for the filled-level interpretation.
* [Karczewski et al., PRL (2018)](https://doi.org/10.1103/PhysRevLett.120.080401), [manuscript](https://arxiv.org/abs/1706.02137) study consistency in multiparticle multiports, reporting superquantum bunching in a different model. [Aravinda, PRA (2019)](https://arxiv.org/abs/1808.01820) imposes an evolution condition on two-particle transitions. Their occupancy/process assumptions differ. [Goyal, preprint](https://arxiv.org/abs/1309.0478) considers indistinguishability starting with quantum amplitudes. Selected abstracts and public texts only. Followed the determinant, frame-function and multiport references and searched for later variants. No exact equivalent identified in this limited screen. No priority inference.

## Independent tests specified in advance

Compare the conventional real-valued powers from an incoherent illumination of $S$ with unit power per aligned mode, unitary free-fermion transformation of a filled $S$, and positive continuous alternatives. Use a 70/30 calibration. Test projection minors against direct alternating amplitude sums and marginal consistency when the unused modes are remixed, including complex phases, rank greater than two, and relabeling. Check all second moments against any predicted common coefficient, test a deliberately fractional calibration, and try to build a dimension-three failure using physical amounts in halves. Seed 55721, deterministic probability table tolerance $10^{-9}$. No sample size inferred from bases. Provide a finite-accuracy prediction for at least one held-out marginal or pair if possible. State whether standard bosonic splitters meet the premises and identify the first unit assumption.

## Queries

~~~text
1 site:arxiv.org Gleason theorem fermionic transition probabilities Slater determinant Grassmannian wedge product frame function projective measurements noncontextuality
2 site:arxiv.org determinants projection determinantal process characterization quantum probability fermion number measurements consistency uniqueness rotation invariant Grassmannian bases Gleason
3 site:arxiv.org derivation Born rule many particles fermions linear optics operational axioms consistency marginalization eigenstate determinism transition probabilities beam splitters generalized probabilistic theory
4 site:arxiv.org distinguishability exchange statistics generalized probabilistic theory non interacting identical particles probability rules consistency linear optical networks transition matrices boson fermion Aravinda
5 site:arxiv.org characterization determinantal point processes uniqueness dependence joint probability negative associated projection determinantal process sampling orbitals
6 site:arxiv.org quantum measures frame functions unentangled orthonormal bases Gleason theorem Slater determinants exterior algebra fermion Fock
7 site:arxiv.org deriving Born rule from no signalling no disturbance complementary subspaces continuity interferometer modes local conservation quanta occupied subspace
8 site:arxiv.org fermion particle-number measurement detector consistency orthogonal subspaces quantum counting without Born rule derivation counting fermions Grassmann manifold 2026
9 "Gleason" "Slater determinants" fermions frame functions on Grassmannians probabilities unentangled measurements occupation probability Gleason Born
10 "Gleason" projection "determinantal" measures fermions Grassmannian Born rule transition probabilities subspaces wedge projections
11 site:arxiv.org determinantal point process characterization eigenvalues projections probability distribution subspace marginalization consistency uniqueness exterior algebra Lyons determinantal probability measures
12 site:arxiv.org 'generalized probabilistic' identical particles Hong Ou Mandel no interaction consistency marginal beam splitter Aravinda evolution particle distribution 2026
13 site:arxiv.org Born rule continuous energy splitting equal splitter calibration intensity conservation conditional detection coarse graining subspace additivity no signalling
14 site:arxiv.org Gleason Grassmannian quantum probability measure rank k subspace frame theorem positivity quantum marginal fermion bases global contextuality
15 Russell Lyons Determinantal probability measures annals projection theorem probability DOI 2003 projection measure section 3
16 site:arxiv.org projection determinantal point processes conditioning kernel orthogonal projections gram schmidt HKPV theorem conditioning sampling orthonormal basis elementary proof
17 site:arxiv.org fermionic occupation probability general measurements restricted contextuality inclusion probability fermionic linear optics orthogonal detector counts number covariance Gleason operational postulates probability
18 site:arxiv.org axioms identical particles probability necessary independent particle experiments derivation antisymmetry particle statistics amplitudes Goyal operational indistinguishability Pauli
19 site:arxiv.org Gleason theorem quadratic variation commuting pairs projections quantum covariance probability moments orthogonal basis conserved random variable transition model variance Born boson fermion exclusion
20 site:arxiv.org noncontextual detector independent vacuum modes continuous intensity fractions energy quantization Born probabilities exclusion transition statistics linear optical networks conditional Gleason variance
21 site:arxiv.org 'Gleason' 'determinantal' fermionic occupation probability transition law projection-valued functions covariance mutually orthogonal conditional frame function probability distribution
22 site:arxiv.org 'Gleason' projectors commuting conditional probability Lüders orthogonality frame conditional events quantum measure noncontextual Busch
~~~
