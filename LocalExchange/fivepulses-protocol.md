# 79D · Can a small set of reference pulses replace a continuous wait?

1 January 2027 UTC · [Source ca7ee8a9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ca7ee8a9974ac40b4c4f8adedb04b4dae02baf15) · [Plan](../RESEARCH_PLAN.md)

## Question and prior work

Use [79C's two-color clock](onewait.md) at fixed action. Average the **unnormalized** identity of the direct phase test over a private relative delay, then try one conjugated quarter cycle to fix the height dependence. Does this give a stable comparison for an individual target? Try replacing the angular reference by four equally spaced phases and then just three. Check exactly which equalities survive on a discrete set. Do not assume arbitrary event responses are determined by finitely many phase samples.

* [Scott, Eq. 40 and §VI](https://arxiv.org/pdf/quant-ph/0604049#page=8), [J. Phys. A 2006](https://doi.org/10.1088/0305-4470/39/43/009), gives dual reconstruction for informationally complete measurements. [Preparation noncontextuality, Eq. 2 and discussion](https://arxiv.org/pdf/1506.04178#page=1), [PRA](https://doi.org/10.1103/PhysRevA.98.022112), distinguishes equality of mixture statistics and equality at the hidden level. [Caves et al., IV B 1](https://arxiv.org/pdf/quant-ph/0306179#page=7) use rotated trines for a different frame condition. Treat recovery of a first harmonic from a trine as elementary prior work.
* [Projection constants on real spheres, Theorem 4.10](https://arxiv.org/pdf/2405.12123#page=30), [JLMS DOI](https://doi.org/10.1112/jlms.70429), concerns optimal norm over unrestricted linear projections. [Nevskii, Theorem 2](https://arxiv.org/pdf/2305.00687), [journal DOI](https://doi.org/10.4213/mzm14044), addresses simplex interpolation on the ball. [Overcomplete quasiprobability representations](https://doi.org/10.1103/PhysRevA.109.012219) are related to pricing negative coefficients. No novelty is claimed for linear reconstruction or its elementary conversion to two ordinary lotteries.
* [26R](../Fields/chords-proof.md) controls whole records under many fair-coin comparisons. [79A](closepulse.md) uses minimum private admixture with variable auxiliaries. Here only the chosen target may vary, the reference pulses occupy specified heights and a single pair of randomized lists is compared **per target**. How small can the worst auxiliary fraction be with this hardware, and can precise rates at the two poles alone convert approximate equality into the projection formula? The search covered interpolation, measurement equivalence, tomography, phase sampling and cited and subsequent literature. Access to publisher versions was partial. No priority inference.

## Registered tests

Use the sphere, secret recipe and fixed event of [79B](turnthepair.md). Keep the classical alternative an arbitrary bounded probability, including the fast and discontinuous examples. Quantum calculation uses a common two-mode effect. Compare continuous and discrete reconstruction on both a linear law and a nonlinear law with a third harmonic. Separate the geometric mean identity from averaging arbitrary probabilities. Test one real equatorial axis, a trine, four phases, reference height $1/\sqrt2$, the poles and an unplanned height. Try to bound the worst amplification of comparison errors by an unavoidable cost at a pole. Check whether small errors in the two pole calibrations alone can give linear stability of the squared projection law.

Require direct rotations, coherence matrices and signed reconstruction to agree below $10^{-10}$ on 20,000 random targets, including both polar limits and a held-out height, seed 79004. Independently sample actual pulse choices and binary outcomes 100,000 times per list on selected targets. Tolerance .01 on probability differences. Include a test that is exactly blind to a large error on an untested input. Give a prospective precision calculation for one target with a chosen systematic allowance, no new data decision.

## Search log

~~~text
site:arxiv.org random phase qubit Gleason proof first harmonic reconstruction averaging equilibrium response POVM group orbit compressed calibration frame function
site:arxiv.org uniform approximation to Born rule qubit measurement probability projection onto first spherical harmonics cosine kernel constant robust calibration
site:arxiv.org L infinity projection constant degree one trigonometric polynomials circle first harmonics minimal projection 4/pi
site:arxiv.org linear optical tomography dual frame qubit phase states equatorial signed decomposition tomography negativity minimal L1 projective simulability
site:arxiv.org qubit equatorial phase random state decomposition difference classical simulation cosine distribution hidden variables measurement Spekkens preparation equivalence
site:arxiv.org Kellerer projection constant linear functions on sphere absolute projection constant Euclidean two space rotational invariance
site:arxiv.org robust Gleason qubit bounded deviation projections equatorial great circle harmonic tests POVMs uniform stability 2026
site:arxiv.org statistical robustness finite pulse phase measurement invariance ensemble average equal coherence Born reconstruction mixers fixed distribution
site:arxiv.org covariant phase POVM qubit continuous equator first harmonic tomography minimal reconstruction norm measurement randomization
site:arxiv.org spherical designs equivalent operators frame functions Born rules Haar twirling finite qubit rotations proof normalized measurements
site:arxiv.org spin tomography frame dual nonunique canonical dual qubit reconstruction sphere projective uniform mixture
site:arxiv.org equal state mixtures hidden variable simulation quantum bits classical one bit communication qubit Kochen Specker cos distribution equatorial rays 2/pi
site:arxiv.org quantum probability octahedron decomposition robustness of magic single qubit l1 norm Pauli coordinates optimal stabilizer negative weights absolute Bloch vector Howard Campbell decomposition
site:arxiv.org operational preparation tomography four states procedure generalized noncontextuality secondary preparations octahedron qubit pair convex combinations equal mixtures signed weights affine test fixed effect
site:arxiv.org simple proof of Born rule Bloch components sign flips three axes qubit preparation mixture equivalence tomography finite experimental protocol Born probability law
site:arxiv.org quantum foundations trace rule convex polytope mutually unbiased basis Pauli eigenstates tomographic reconstruction mixtures joint finite sets normalized effect
site:arxiv.org qubit probability rules measurement statistical distinguishability tomography projective octahedron clipping Pauli eigenstates stabilizer robustness affine frame rotations
site:arxiv.org "robustness of magic" single qubit explicit l1 norm linear program recent 2025 2026
site:arxiv.org dual projection qubit Born rule normalized signed frame Haar uniform reconstruction covariant spherical design minimal negativity continuous qubit frame
site:arxiv.org preparation equivalence positivity mixture single test known probability six axis qubit response tomography uncertainty calibration errors loss
site:arxiv.org quantum process tomography mixture allocation negativity stabilizer lower bounds shot complexity decomposition sampling overhead qubit Pauli optimal variance
site:arxiv.org generalized tomography minimal assumptions Gleason theorem finite convex affine quantum qubit Born geometry mixtures convex operational equivalence 2026
site:arxiv.org experimentally noncontextuality theory finite preparation equivalence Bloch octahedron tomography noncontextuality contextuality logical possible finite accuracy
site:arxiv.org direct fidelity estimation probabilistic error cancellation qubit target eigenstate Pauli signed decompositions sample complexity minimum error Pauli vectors
site:arxiv.org Lebesgue constants Fourier sums on sphere projection constant polynomials orthogonally invariant spaces sphere first degree Dirichlet kernel minimal Rudin
site:arxiv.org minimal projection Fourier projection circle trigonometric polynomials Dirichlet first harmonic Rudin projection constant translation invariant L infinity canonical
site:arxiv.org absolute projection constants spaces spherical polynomials degree at most one euclidean sphere integral harmonic 5/3
site:arxiv.org minimal projections invariant finite dimensional spaces polynomial sphere projective space Ryll Nardzewski group trigonometric Fourier Daugavet
site:arxiv.org tight informationally complete continuous frame reconstruction dual tomography qubit sphere phase space P function spin one half negativity Bloch vector
site:arxiv.org exact operational equivalences barycenters qubits preparation contextuality depolarizing projection qubit effects frame linear reconstruction law measure
site:arxiv.org optimal dual frames quantum tomography negativity norm representation maximal quasiprobability negativity minimization linear frame decomposition Born states 2026
site:arxiv.org general probabilistic frames three circles qubit tomography probes dual minimization L1 reconstruction qubit states projectors Bloch angular
site:arxiv.org qubit three phase steps interferometry random phase discrete equator 4 tomography reconstruction identity tight frames equatorial loss dual weights negative part
site:arxiv.org qubit noncontextuality operational equivalences finite calibration extend complete tomography every input reference preparation errors any response invariance bounded
site:arxiv.org orthogonal equatorial phase designs cosines weighted operations fixed height Bloch sphere interpolation stable detector probability tomography regular polygon
site:arxiv.org affine barycentric projection finite nodes L1 operator norm linear interpolation Euclidean ball sphere target points minimax norm degree one projectors
site:arxiv.org weighted spherical designs reconstruction exact degree two paired axial symmetry equatorial rings minimal projection constants dual frame qubits quantum
site:arxiv.org quantum tomography equatorial and polar Pauli basis dual variance canonical qubit linear inversion 2026
~~~
