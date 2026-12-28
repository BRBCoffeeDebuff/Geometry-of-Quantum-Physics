# 29L · Can a two-bin wave require a whole clock?

28 December 2026 UTC · [Source 319a28e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/319a28e8764362ec6f2c464b718d5566ae059ab4) · [Known disjoint groups](reverse-proof.md)

**Claim to try to break.** A holographic boundary may receive light across any two adjacent arrival bins. The pair is unknown and no tag outside the two supplied systems identifies it. Is a one-use simulator of transposed operations on this family as cheap as if every allowed pair were marked ahead of time? Compare exact reversal and a nonzero tolerance for a wrong phase. Seek an observable using only the raw outcomes of a joint measurement.

## Closest results

* [Tiranov et al., PRA 2017](https://doi.org/10.1103/PhysRevA.96.040303), [Eqs. (4)–(6)](https://arxiv.org/abs/1609.05033), use successive positive minors to bound distant coherences. [Martin et al., PRL 2017](https://doi.org/10.1103/PhysRevLett.118.110501), [Table I and preceding paragraphs](https://arxiv.org/abs/1701.03269), perform positive completion using short-delay measurements. The implication of exact local equality for Gram vectors is standard. [Mayer and Knill, PRA 2018](https://doi.org/10.1103/PhysRevA.98.052326), [Theorem 1](https://arxiv.org/abs/1805.04491), characterize input sets identifying unitaries by span and connectedness of their overlap graph. Their vertices are input states, our vertices are bins.
* [Barizien et al., 2026 preprint](https://arxiv.org/abs/2610.08445), Witness 2 after Eq. (22), estimate memory fidelity with two full mutually unbiased bases. [Solař et al., December 2026 preprint](https://arxiv.org/abs/2612.20900), abstract and first section, consider the effect of interferometer delays on key rates. We ask for a success rate and a phase comparison in a laboratory wave experiment.
* [Brzić et al., preprint](https://arxiv.org/abs/2510.20530), Theorem 1, Eq. (1), give the exact optimum for transposition with a **known** pure bipartite input and a single unknown unitary. This is an important restriction on any reading of [29K](reverse.md). Check [its transposition references](reverse-protocol.md) for the unmarked, full-space problem. Our task retains the arbitrary instrument class with a replacement device and sets the weights to one.
* [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf#page=68), Theorem 3.4, the Holevo–Helstrom binary discrimination theorem, already solves the equal-prior decision once the density matrices are supplied. The trace optimization of a bounded effect is standard spectral theory. No priority claimed for those methods or for connectivity. Examine their combination, sharp finite accuracy and the actual size of the phase comparison.

Searched temporal interferometry, process identification, matrix completion, phase comparison, spectral constraints and recent channel transformations. Checked earlier references and later work via indexed citations and related papers. Open manuscripts and indexed excerpts only. The survey is incomplete.

## Frozen comparison

1. Set the transfer weights to one. Permit any pair in a graph on n arrival bins and every phase in that pair. Supply the state once. No timing label identifies its support unless explicitly supplied as a control. Require exact computational basis response. For approximate reversal compare the rescaled successful probability on every replacement channel with its ideal value, in absolute units relative to the maximal matched basis rate. Seek the best possible probability cost at bounded error on a periodic clock. Include a construction that propagates an output wave. Try broken links, disjoint pairs and a known edge. Check sizes 3, 4, 5, 6, 8, 12, 16 and 32. Use independent linear optimization and explicit state evolution to $10^{-9}$.
2. Primary readout uses n = 8 equally likely cyclic edges. Supply the balanced two-bin state and its complex conjugate with relative sign chosen by a hidden fair bit. Average uniformly over four quarter-turn phases. The instrument guesses the sign with a binary result. Test the ceiling for a single unmarked pair of states against calibrated access to the edge label alone. Compare the standard binary state calculation with the wave construction. A purely incoherent bin measurement is a negative control. Break phase averaging and give the edge explicitly. Check whether a single broken link suffices in the exact problem.
3. Use independent trials with size .01, power .95, systematic bias .002 on the guess probability under either model. Loss, side emissions and source correlations must be calibrated. No discarding attempts. No independent tests at the other dimensions. Report what a violation would actually challenge. Keep separate the information column of a hologram, a storage time, and a geometrical route through spacetime.

## Search ledger

~~~text
m4669  overlapping coherent superpositions adjacent time bins verify quantum memory fidelity long range coherence positive semidefinite matrix completion time bin entanglement Tiranov
m4670  nearest neighbor coherence full long time photonic state quantum memory positive semidefinite completion time bin entanglement distance lower bound Franson interferometer nearest time bin visibility
m4671  time bin entanglement certification nearest neighbor visibility eigenvalue largest dimension cycle graph semidefinite coherence Schmidt number
m4672  largest eigenvalue minimum positive semidefinite correlation matrix fixed adjacent correlations circulant optimal density operator coherence ring neighbor cycle Fourier eigenvalue constraint
m4673  quantum channel certification set of states connected graph nonorthogonal inputs implies identity fidelity process bounds Mayer Knill
m4674  semidefinite positive completion connected graph identical adjacent entries rigidity Gram vectors Lovasz theta correlation matrix operator norm minimum orthogonal rank
m4675  quantum optimal frame operator norm consecutive inner products unit vectors cyclic graph spectral concentration Fourier density max eigenvalue moment constrained flat top probability distribution
m4676  one query unknown channel transposition restricted inputs graph of coherence pure superposition cycles channel optimal success quantum networks overlap
m4677  minimum largest eigenvalue positive semidefinite Toeplitz covariance extension first lag correlation maximum min entropy moment problem cyclic nearest neighbor fermionic filling
m4678  minimum energy noninteracting fermions density matrix Pauli constraint cyclic tight binding nearest neighbors kinetic energy discrete Lieb Thirring Ky Fan band filling
m4679  quantum coherence time bins high dimensional entanglement witness recent 2025 2026 adjacent visibility coherence certification SDP Gram vectors
m4680  universal transpose of channel one-shot gate teleportation approximate on restricted ensemble entanglement fidelity coherence memory transposition overlap implementation
m4681  Tiranov certifying high dimensional entanglement quantum memory visibility adjacent matrix elements positive minors arxiv 2016
m4682  matrix completion positive semidefinite partial correlation graph cycle angular distance arccos Barrett Johnson Tarazaga theorem metric polytope
m4683  minimum largest eigenvalue discrete Fourier circulant graph correlation adjacent entries eigenvalue concentration Lovasz theta weighted adjacency spectral bound correlation matrix completion norm
m4684  tight binding ground state one dimensional spinless Fermi lattice nearest neighbor sin pi filling density hopping expectation Fermi sea
m4685  von Neumann trace inequality Ky Fan maximum principle trace positive contraction projection eigenvalues sum largest proof theorem arxiv fantope
m4686  coherence number detection using interferometric visibility cyclic clock states maximum population and phase sharp min entropy neighboring time bins normalized density Toeplitz 2026
m4687  quantum memory verification neighboring coherent probes certifying entanglement dimensionality sparsity graph semidefinite programming nearest neighbor density matrix quantitative eigenvalue Tiranov Martin 2026
m4688  higher order quantum computing with known input states phase restricted unknown ensemble exact approximate channel simulation input subspace transposition probability 2026
m4689  Helstrom distinguish random phase conjugate pulse pairs bright dark unknown neighboring time bins compare relative phases phase randomized shared optical time bins state discrimination
m4690  optimal discrimination two phases unknown adjacent time-bin pairs differential phase shift QKD coherent state single photon eavesdropping cyclic graph sine
m4691  quantum comparison of pure states equatorial qubits orthogonal identical unknown phase comparison optimal measurement single copy phase conjugate states
m4692  binary quantum state discrimination Helstrom Neyman Pearson lemma test positive part Tr optimal projector hypothesis testing operator upper bound exact Watrous theorem 3.4
m4693  testing quantum memory fidelity time-bin overlapping two superposition states partial tomography Barizien boundary average fidelity graph phase width cyclic
~~~

## Follow-up after the first solver run

The first numerical check failed for odd cycles when the sign analyzer filled half the spectrum by count. The corrected rule uses the positive part. Preserve the original variant as a negative control. The opposite-bin terms in the accuracy optimizer sometimes change sign. Screened a separate question before optimizing them. How much phase can be lost between bins on opposite sides of an even ring at fixed neighboring error, without insisting on the cheapest success scale? [Jolissaint and Valette, Bull. London Math. Soc.](https://doi.org/10.1112/blms/bdt096), [Corollary 4.2 and proof](https://arxiv.org/abs/1110.0909), attribute the sharp even-cycle distortion to Linial and Magen and display the spectral gap and regular polygon. Check the corresponding mean squared chord inequality with a separate Fourier linear program for the even sizes. This is a geometry application. No extra discovery test.
~~~text
m4694  discrete wirtinger inequality cycle graph antipodal chords average squared length polygon Hilbert space distance adjacent spectral gap inequality Wirtinger
m4695  distortion cycle Hilbert Euclidean embedding Enflo type antipodal chord distance regular polygon sharp inequality Linial Magen
m4696  sharp visibility bound nearest neighbor coherence opposite time bins cycle correlation distance positive matrix quantum memory Gram Fourier
m4697  positive matrix completion correlation cycle minimum antipodal correlation given adjacent unit vectors graph quantum temporal fidelity inequality
~~~
