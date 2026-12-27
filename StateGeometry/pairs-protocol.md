# Note 23B · Can complete pair measurements force a many-path state?

27 December 2026 · [Input e38bc4e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/e38bc4ebbb112d3895cf6ffd3a9bd5e399b43eec) · [Plan](../RESEARCH_PLAN.md)

**Question before computing.** Suppose all path populations and one real plane of fringes per pair are a complete list of state variables. Each two-path face is a full complex bit, every pair compression is valid, and a connected network can reversibly rotate a pair while preserving every outside population on every input. Does positivity force one consistent choice of complex frames and the ordinary quantum state space, without postulating how those rotations act on the other fringes?

## Literature checkpoint

Search by qubit subspaces, filters, higher-order interference, operational and Lie group reconstructions, Jordan algebras, matrix positivity and optical phase closure. I checked the subspace argument in Hardy, the later explicit triangle step in Chiribella et al., the equivalence with tomography under filters, subsequent Jordan characterizations and an optical test. Sources below use the public manuscript numbering. This targeted screen cannot certify priority or supply exhaustive forward citations.

| Prior work | Relevant step and distinction |
|---|---|
| [Hardy, Eqs. 88–92 and intervening text, p. 23](https://arxiv.org/pdf/quant-ph/0101012#page=23), preprint | Closest construction. Choose fiducial pairs, use two-level rotations and change the fiducial basis successively. It already targets quantum states and the trace formula. Here keep **one fixed set of coordinates** and find the action on the coherences touching an outside path. Do not assume a change of basis already acts by unitary conjugation. |
| [Chiribella, D'Ariano & Perinotti, Theorem 17, Lemma 75 through Lemma 76, Corollary 50](https://arxiv.org/pdf/1011.6451#page=38), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.84.012311) | Explicitly derives pure pair entries and proves their phases add on triangles. Uses the two-qubit system to establish positivity in dimension four, then lower dimensions and triples. The goal of coherent pair phases is prior work. Test a different route using only controls within a single system. |
| [Ududec, Barnum & Emerson, Proposition 1, pp. 4–5](https://arxiv.org/pdf/0909.4787#page=4), [Found. Phys.](https://doi.org/10.1007/s10701-010-9429-z) · [Kauten et al., Tables I–II](https://arxiv.org/pdf/1508.03253#page=4), [New J. Phys.](https://doi.org/10.1088/1367-2630/aa5d98) | Under their filter assumptions the absence of third-order interference is equivalent to an operational span statement. The experiment reports corrected higher interference terms for specified shutters and sources. Neither a single observed null nor our pair count alone establishes the required universal tomography premise. |
| [Niestegge, Theorem 5.3](https://arxiv.org/pdf/1905.04189), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2019.0604) · [Barnum, Ududec & van de Wetering, Theorem 25](https://arxiv.org/pdf/2306.00362), preprint consulted | Alternative derivations of Jordan structure via quantum logic, or homogeneity of the cone and pure transitivity. Here we assume explicit two-path geometry and mixing controls. We do not start by assuming a Jordan product, cone homogeneity or global purification. |
| [Blekherman et al., Theorem 2.1](https://arxiv.org/pdf/2012.04031), [SIAM J. Optim.](https://doi.org/10.1137/20M1387407) | Positivity on coordinate submatrices need not give global positivity. Use a familiar real example as an adverse control, with no novelty claim for the eigenvalue calculation. |
| [Krumm & Müller, Theorem 1](https://arxiv.org/pdf/1804.05736#page=5), [npj Quantum Information](https://doi.org/10.1038/s41534-018-0123-x) | Continuous group constraints from positive probabilities are established techniques. Their local balls belong to multiple systems. Here two-path faces overlap inside one finite system. |

**Remaining proof to audit.** Try to extract the rotations on a pair of cross terms from a population-preserving extension. Check sign choices on triangles, then arbitrary frame offsets. If the two-dimensional block proof needs a common complex structure or positivity of the whole matrix as input, it fails its main purpose. Reproducing known quantum predictions under different assumptions does not by itself reduce the number of physical principles.

## Frozen checks

* Conventional model for comparison is a normalized complex amplitude vector or a classical mixture, propagated by two-mode unitary beam splitters with measured input and output phases. Evaluate port weights with the squared norm. A coherent classical network has the same first-order correlation matrix. No claim about number-resolved detection.
* Start with three paths, then four and five. Use independent real frames in every pair plane including reflections. Construct full transformation matrices by probing a complex reference and changing to the raw real coordinates. Infer consistent coordinates **only** from the real generators, and compare held-out states and evolutions in the recovered coordinates. Require maximum error $<10^{-10}$ on real operators, all probability predictions and independent evolutions. Use seed 230024, keep the number of trials and all residual maxima. These tests assess the inference algorithm on a known model, not the logical converse.
* Try inconsistencies exhaustively for all signs on up to five paths. Check the signs against direct real matrix brackets, without putting consistent signs into the generators. Adversarial controls include missing rotations, disconnected paths, a reflected edge, an inconsistent triangle, a phase offset, independent rotations of different pair planes and a state valid on every pair that fails a subsequent recombination. Demand a concrete negative probability or an explicit failed invariant for invalid cases. A mere relabeling of a phase origin must pass.
* Compare a balanced three-mode interference test with a model in which local calibrations disagree by a residual phase of $\pi/3$ after alignment. Test arbitrary complex phases separately. Derive a finite error allowance before treating ideal destructive interference as evidence. Use a single primary contrast. No statistical significance for simulated matrices.
* Next check state/effect separation, the remaining choice of time generators and whether any step supplies a distinct prediction for identical apparatus. Keep composition of systems as a separate problem.

## Query log

Run t8 used scholarly search. Others used web search. Entries include dead ends and broader equivalents.


~~~text
t1  site:arxiv.org quantum reconstruction two-level subspaces qubit faces higher dimensional no third order interference two-level transformations density matrix Hardy Masanes
t1  site:arxiv.org reconstruction quantum theory two slit subspaces Gleason positivity complex density matrices positivity two dimensional subspaces phase consistency measurement interference Hardy operational axioms qubits
t2  site:arxiv.org reconstructing quantum theory qubit subspaces face quantum state space pairwise coherence N level higher order interference density cube no third order superposition tomography filter
t2  site:arxiv.org quantum mechanics reconstruction path interferometry pairwise tomography coherent transition phases loop consistency three path Sorkin matrix positivity density cube
t3  site:arxiv.org "two-dimensional faces" "density matrix" reconstruction quantum theory Chiribella Perinotti matrix representation qubit positive relative phases superposition theorem
t3  site:arxiv.org classification generalized probabilistic theories quantum theory multiport beam splitter two level subgroups qubit reconstruction strong symmetry phases Masanes Hardy filters interference
t4  site:arxiv.org state reconstruction coherence matrices optical coherence positivity phases third order closure phase three telescopes equal magnitudes correlation matrix triangle invariant phase
t4  site:arxiv.org any two by two submatrix positive globally positive matrix bounds quantum state compatibility PSD approximations 2-locally positive semidefinite matrix minimum eigenvalue normalized
t5  site:arxiv.org informational derivation quantum theory completeness reconstructing density matrices phases 2-dimensional faces two superposition Chiribella D'Ariano Perinotti Lemma positivity complex quantum systems
t5  site:arxiv.org two slit qubits "third-order interference" tomography three slit experiment Ududec Barnum Emerson purity preserving filters
t6  site:arxiv.org quantum theory reconstruction third-order interference qubits phase groups gbit reversible SO(3) two-level subspaces Hardy information postulates local tomography Lie algebra SU(N) operational
t6  site:arxiv.org quantum foundations two dimensional subspaces any two pure states qubit spectrality ball property Alfsen Shultz Hardy reconstruction operational axioms two level Lie groups pairwise tomography
t7  site:arxiv.org "locally positive semidefinite" matrix PSD cone approximation eigenvalues k principal submatrix trace normalized
t7  site:arxiv.org positive definite matrices three point correlation complex triangle phase bound Gram matrix Bargmann invariants phases visibilities determinant positivity coherence measurements
t8  site:arxiv.org quantum theory reconstruction no higher order interference two level transformations phase groups Lie algebras representation extending SU(2) into SU(d) pairwise tomography contextual control
t8  site:arxiv.org interferometry obtain quantum theory two-level transformations higher dimensions density matrix axioms model no third order interference derive phase rule 3 levels Coecke
t9  "two-level" "Lie algebra" quantum reconstruction Givens rotations Bloch subspaces two dimensional faces phase shifts path coherence minimal tomography phase clocks
t9  site:arxiv.org phase groups interferometer d-level quantum reconstruction pairwise coherence rotations linear Lie algebra no higher order interference locality composite path subspaces
t10  site:arxiv.org classifying reversible transformations Lie algebra hyperball continuous dynamics Gbit positivity first derivative zero boundary Muller quantum reconstruction interfering slit
t10  site:arxiv.org quantum theory derive from dichotomic subspaces Bloch balls two path continuous transformations phase coordinate U(d) generalized bit strong symmetry all states pure state Hardy reconstruction Lie generators entanglement
t11  site:arxiv.org universal quantum computing GPT phase gates localised interferometry phase groups multiport arbitrary estimation maximal number of degrees of freedom interferometry N-slit quaternionic no third-order interference Lee
t11  site:arxiv.org Jordan algebras via sharpness filters second-order interference characterization quantum information reconstruction Alfsen Shultz face Bloch ball two level state spaces
t12  "Hardy" "two-dimensional" "gap" reconstruction quantum theory phase choice rotations density matrix proof Hardy gap positivity two subspaces
t12  Hardy five reasonable axioms gap arbitrary phases derivation positivity density matrix Chiribella reconstruction qubit rotations two-dimensional subspaces Hardy critique
t13  site:arxiv.org quantum reconstruction symmetry interferometry Bloch faces d level phase subspaces pairwise coherence unitary Lie proof Georg Hofmann Jochen Rau Jordan spin factor homogeneity bits
t13  site:arxiv.org quantum theory "two-level" "reconstruction" two-level transformations qubit subsystem filter purity interference no composite Barnum Wilce Niestegge Sorkin
t14  site:arxiv.org Lie group generation density matrices by qubit rotations 2-level subspace transitive group quantum axiom alternative derivation probability matrix complex Rau pure states Hardy SU(2) fermionic
t14  site:arxiv.org reconstruct quantum theory sharp theories Euclidean Jordan algebra rank two face qubit non-composite spectrality complementarity SU(2) subspaces transitivity
t15  "quantum theory" "pairwise" "reconstruction" subspaces qubit rotations quantum states no composites no-restriction homogeneity generalized probabilistic theories Jordan reversible single systems axioms arxiv 2026
t15  "quantum theory" "two-dimensional subspaces" derivation coherence phase transformations derivation Lie Hardy positivity density matrices independent rotations qubits generalized probabilistic
t16  site:arxiv.org symmetry of state spaces root system relative phases quantum state reconstructions minimal operational Lie group nonclassical qubit rotations generalized probabilistic spaces Sorkin Barnum Wilce Niestegge
t16  site:arxiv.org transition probability triple product interferometry reconstruction quantum theory qutrit global phase consistency pairwise density matrices tomography interferometers
t17  "Hyperbolic relaxation of k-locally positive semidefinite matrices" DOI Blekherman
t17  site:arxiv.org unitary decomposition rotations Lie algebra controllability connected graph su(n) quantum systems Schirmer beamsplitters arbitrary unitary Reck decomposition
~~~
