# 40X · Does a lattice of charges allow an adjustable splitter?

29 December 2026 UTC · [Source 94ebaac](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/94ebaac52b7ed900c6e57b0be5ffbf25b0097d29) · [Plan](../RESEARCH_PLAN.md)

## Screen the smaller claim

In [40T](lightline.md) the two free vacuum currents can be rotated continuously. Add **all** charges of a positive even rank-two lattice in a unitary chiral lattice vertex operator algebra. Require a unitary automorphism of this whole algebra at a given setting. This is an explicit extra hypothesis. Prepare the two normalized neutral current directions with an independent reference. How well can the operation simulate a chosen orientation-preserving rotation **in both amplitudes**, with no postselection on the outgoing plane? Check root enhancement, extra modes, incomplete transmission of charge sectors and the dependence on the chosen axes. This is a test of a particular proposed explanation of discreteness.

* [Dong and Nagatomo, Lemma 2.3, Remark 2.4 and proof of Theorem 2.1, pp. 7–9](https://arxiv.org/pdf/math/9808088#page=7) already identify the lattice action of a Heisenberg-preserving automorphism. Their theorem factors general automorphisms using weight one and lifted lattice symmetries. [Later group scheme treatment, Propositions 4.3.5–6 and Theorem 4.4.1](https://arxiv.org/pdf/2502.06121#page=16). [Dong and Lin, §4.4, Theorem 4.12](https://arxiv.org/pdf/1308.2361#page=24) give unitarity. [Carpi et al., Examples 8.6–8.8](https://arxiv.org/pdf/1503.01260#page=63) compare the unextended current and rank-one charges including the enhanced case. A change of algebra requires checking the hypotheses again. The [40T net proof](lightline-proof.md) alone concerns only the unextended case.
* The two-dimensional crystallographic restriction is elementary. For projections compare [Kostant's convexity theorem as stated by Lewis, Theorem 5.1](https://people.orie.cornell.edu/aslewis/publications/03-mathematics.pdf#page=7) and the standard diagonal of a conjugated Hermitian matrix in [these notes, p. 28](https://people.math.wisc.edu/~jwrobbin/moment.pdf#page=28). The first controls an individual orbit. Check simultaneous compression in rank two without assuming a general joint convexity result. Use the standard Birkhoff theorem or prove the needed case. [Schumacher, §4.1](https://arxiv.org/pdf/quant-ph/9604023#page=13) gives the reference-state fidelity.
* [Bachas and Brunner, free boson interfaces](https://arxiv.org/pdf/0712.0076#page=5) and [Bachas, Brunner and Roggenkamp, discussion at Eq. (5) and of index following Eq. (140)](https://arxiv.org/pdf/1205.4647#page=5) warn of a weaker rational, generally noninvertible option involving sublattices. Their torus interface includes momentum and winding. Do not identify it with a symmetry of a purely chiral lattice. [Baake, Theorem 3.1 and square lattice after it](https://arxiv.org/pdf/math/0605222#page=7) already characterize coincidence rotations by rational sines and cosines. Treat these ingredients as prior work.
* Reviewed public manuscript versions, including later citations on the normalizer, and selected summaries of junctions and enhanced symmetry. No systematic database access or priority inference. The question left for this project is a sharp common two-current fidelity limit including leakage and its physical scope.

## Design fixed before calculation

1. Primary target $R$ is the real positive-angle rotation through $30^\circ$, in fixed orthonormal current axes. Use one normalized current excitation entangled equally with two orthogonal neutral reference labels. Project on the ideal target after one use, failures scored zero. Seek an upper bound of .80 or less over **all** these lattices and unitary automorphisms. Compare a passive unconstrained two-current rotation giving one, ordinary quantum predictions for both algebras and classical field amplitudes. Set mean bias .02 under each, use a single midpoint cut with one-sided size and miss below .01 by Hoeffding if there is a gap.
2. Hold out the 70/30 rotation with positive sine and cosine, and $45^\circ$. Try to fake a rotation by a reflection seen in powers alone, a continuous symmetry leaving the neutral plane, a conjugate choice of axes and an enlarged space with a cyclic permutation. Check if a finite-index sublattice condition alters the prediction. On the square lattice seek the least index for a first-port power within .01, .001 and .0001 of .70 using a proper rotation. Keep the distinction between a condition on charges and an actual channel.
3. Enumerate integral lattice isometries independently from the trace argument. Check compact group actions with explicit matrix conjugation, comparing the actual projected reference probability to a calculation from a matrix of squared moduli. Include extrema, vary samples and integer ranges, retain any discrepancy larger than $10^{-10}$. No sampling result proves an upper bound. Give exact counterexamples where possible. Document the origin of the action unit separately.

## Queries

~~~text
1 site:arxiv.org local net chiral U(1) current compact charge lattice vertex operators rank one Heisenberg torus loop group extension lattice symmetries automorphisms boson
1 site:arxiv.org lattice conformal net gauge group automorphism current algebra torus compact boson integral lattice charge quantization unitary rotation currents automorphism automorphisms lattice VOA orthogonal group
2 site:arxiv.org orthogonal gluing matrix compact bosons junction of quantum wires zero mode compactification charge quantization lattice rational rotation scale invariant interface D1 defect reflection transmission
2 site:arxiv.org conformal boundary interfaces between two compact bosons transmission continuous rational winding orthogonal rotation momentum and winding lattice zero modes perfectly transmitting symmetry
3 site:arxiv.org lattice vertex operator algebra normalizer Cartan subalgebra automorphism group surjectivity O(L) weight one Lie algebra rootless lattice automorphisms
3 site:arxiv.org lattice VOA automorphism unitary current subalgebra preserving Heisenberg automorphism lattice lifts rootless Dong Nagatomo conformal nets local
4 site:arxiv.org quantum optics beamsplitter mixing fermions bosonic currents quantum hall edge matrix quantized charges bosonization unitary junction rotation compactification continuous group current enhancement SU(2)
4 site:arxiv.org one photon states Schwinger SU(2) algebra rotation electronic beam splitter current noise fractionalization chiral currents Fermi sea energy partition
5 site:arxiv.org loop group torus level integrality central extension even lattice winding unitarity local cocycle quantization charge scale action phases torus chiral Boson
5 site:arxiv.org chiral compact free bosons action slope quantization Kac Moody level rational radius local extension current charge lattice winding zero mode symmetry
6 site:arxiv.org automorphism group V_L lattice vertex algebra normalizer Cartan Theorem Dong Nagatomo 1998 lattice isometry Torus
7 site:arxiv.org SU(3) projection Cartan subalgebra orthogonal matrix unistochastic projection Cartan Weyl convex hull bistochastic compact Lie group Kostant simultaneous Schur Horn
8 site:arxiv.org compact bosons interfaces D1 branes rational slope integer lattice fusion rational rotations topological torus conformal Bachas
9 site:arxiv.org two compactified bosons symmetry automorphism group lattice Lie algebra root system SU(2) SU(3) enhanced global symmetries vertex operator unitary group weight one
10 site:arxiv.org SU(2) gauge symmetry quantum Hall junction point tunneling electron chiral bosons coherent rotation currents splitter SU(2) bosonization currents scattering
11 Birkhoff Schur Horn unistochastic squared moduli Weyl orbit unitary matrix doubly stochastic Kostant theorem Cartan projection compact Lie groups convex hull
12 site:arxiv.org weight one lattice VOA Lie algebra Cartan subalgebra norm two vectors group weight one reductive roots root lattice
13 crystallographic restriction theorem dimension two automorphism lattice simple proof trace integer rotations
13 site:arxiv.org beam splitter compact boson charge quantization conformal junction lattice orthogonal wire transmission boundary condition
14 site:arxiv.org SU(2) SU(3) at level 1 A2 lattices conformal net unitary lattice vertex operator algebra automorphism real compact form
15 compact Lie algebra orthogonal projection Cartan subalgebra Birkhoff theorem Weyl group convex hull projection adjoint representation Kostant counterexample simultaneous doubly stochastic
15 convex hull Weyl group doubly stochastic maps Cartan subalgebra orthogonal projection Birkhoff orbit compact Lie group arxiv
16 site:arxiv.org torus conformal defects transmission quantized rotation interface compact charges quantum wires current splitting matrix lattice boundary conformal field theory conductance
17 site:arxiv.org rank two lattice VOA invariant bilinear form compact real form weight one unitary Weyl Cartan lattice unitary automorphisms Carpi
18 site:arxiv.org coincidence site lattice square lattice rational rotations denominator primitive Pythagorean coincidence index Z2 Baake
19 site:arxiv.org Weyl group polytopes Birkhoff theorem projections KAK compact Lie Cartan doubly stochastic density diagonal representation convex hull
20 site:arxiv.org entanglement fidelity trace formula Schumacher entangled reference process fidelity unitary trace leakage subspace projection
21 site:arxiv.org lattice vertex algebra weight one compact unitary VOA lattice vertex operators Dong Lin unitary positive even lattice theorem
~~~
