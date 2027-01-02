# 73L · How tightly do separate local counts determine the recoverability of a spread-out signal?

1 January 2027 UTC · [Source 745acf3b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/745acf3ba986fc8a04d3072a92d9153abf3ceda9) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest prior theorem

Take an isometry from one qubit to n two-state output regions that exhaust the system. For uniform input suppose we know only the probabilities of a specified empty versus occupied reading at each site, not eigenbases or the joint law. Bound the best deterministic Bell return from a single chosen region. Characterize the possible range for that region given all those fixed-basis numbers and analyze the minimum total departure from the more common label. What fails without isometry, an exhaustive boundary, or a two-state output per site?

* **Equality structure is prior work.** [Higuchi, Sudbery and Szulc](https://doi.org/10.1103/PhysRevLett.90.107902) give the polygon constraints on the smaller marginal eigenvalues of pure qubit states. [Maciążek et al. §3.1.1, Eqs. (75–76) and the following configurations](https://arxiv.org/pdf/1908.11669#page=17), [NJP](https://doi.org/10.1088/1367-2630/ab64b1), give the selection rule under saturation. Add an untouched reference with maximally mixed marginal to see the correspondence. Compare [three-qubit boundary structure §2.3](https://arxiv.org/pdf/1207.3849#page=13), [J. Phys. A](https://doi.org/10.1088/1751-8113/46/5/055304), and [entanglement polytopes](https://arxiv.org/abs/1208.0365). The elementary count argument can use [Ky Fan's minimum principle, Eq. (10)](https://arxiv.org/pdf/2106.03918#page=4), [JCTC](https://doi.org/10.1021/acs.jctc.1c00561).
* [Phase-covariant cloning, Eq. (1)](https://arxiv.org/pdf/quant-ph/0612119#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.99.120505), already implements the two-port split of vacuum and one excitation. Distinguish the reported equatorial fidelities from a Bell return after decoding. Compare [single excitation transfer](https://doi.org/10.1103/PhysRevLett.102.110501) and [W-state verification](https://doi.org/10.1088/1367-2630/11/6/063029), including multiple excitations and deviations from ideal vacuum.
* Use [73K's polar lower bound and references](oneexit-protocol.md), especially the qubit [unitary recovery theorem](https://arxiv.org/pdf/1909.06118#page=2). [61P](after-click.md) already counts silent dimensions. The residual question concerns both endpoints and all intermediate scores for one chosen site **with identical specified basis probabilities**, including off the minimum. A measurement proposal must handle unknown decoder alignment. Searches also covered nonunitality and singlet fraction, noisy transfer, cloning, local inference and subsequent work. Some material was available through excerpts or abstracts only. No priority claim.

## Register before calculation

Test a zero excitation and one shared excitation in two through six binary sites, plus arbitrary complex isometries, local basis changes, additional excitations, degeneracy, coherent and incoherent routing with identical counts, and a missed system. Evaluate local optimal returns by both the quaternion search and the orthogonal correlation matrix optimization. Compare a numerical construction throughout the predicted interval at fixed local readings. Verify exact cases, phase independence under optimal readout, and continuity around equality to $10^{-9}$. Compare a larger local system if the upper argument needs binary dimension.

Primary setup uses three sites with weights .50, .30 and .20 for the excited input. Specify a reference for relative phase and 12 independent settings, three occupancies and nine reference versus first-site Pauli correlations. No assumption that a preselected decoder is optimal. Count all trials, including assigning a registered binary outcome to misses under a calibrated bias bound. Compare with an inaccessible tag copying the physical output string. For 5,000 and 100,000 trials per setting, seed 73012, check sampling within five standard errors plus .0001. Split .001 sampling error across all 12 two-sided intervals using Hoeffding, guard .002 per occupation probability and .004 per signed correlation. Reject the isometric two-state exhaustive model on a strict separation between compatible population and correlation ranges or incompatible populations. Account for the cost of testing several regions. No physical outcome or action scale is assumed to follow from the word excitation.

## Search log

~~~text
single excitation W state characterization marginal spectra n qubits polygon inequality saturating general W lower bound vacuum probability one particle extremal states
site:arxiv.org single excitation vacuum W state local marginals equality smallest eigenvalues polygon inequality saturated states quantum marginal problem Higuchi
site:arxiv.org W class entanglement polytope sum minimum eigenvalues saturation vacuum single excitation generalized W states entanglement polytopes
site:arxiv.org quantum marginal problem "pinning" selection rule qubits W state stability sum local eigenvalues one particle number
site:arxiv.org encoding minimal average energy subspace orthogonal states Hamiltonian Ky Fan ground space vacuum energy passive quantum code average photon number
site:arxiv.org single photon entanglement W state distributed qubit vacuum excitation number one transfer recovery local amplitude damping coherence certification
site:arxiv.org qubit isometry single excitation split phase covariant cloning economical cloner optimal amplitude damping vacuum two qubits phase cloning
site:arxiv.org holographic quantum error correcting codes minimal total energy charged qubit W states one excitation covariant code U(1) local recovery
site:arxiv.org "polygon inequalities" "saturat" qubits W class quantum marginal problem pure state local unitary facets structure
site:arxiv.org "Higuchi" "polygon" equality one qubit reduced states entanglement marginal compatibility boundary constraints unique W-type
site:arxiv.org selection rules "distinguishable particles" saturation marginal inequalities pinned generalized Pauli occupation numbers W state local spectra boundary
site:arxiv.org "polygon" "W-type" local spectra qubits local unitary equivalent states boundary entanglement polytope pure states unique
site:arxiv.org verify single photon W state populations vacuum phase interference entanglement multinodes local reduced state certification fidelities
site:arxiv.org "generalized W" amplitude damping channel remote distribution entanglement one qubit excitation best singlet fraction partial trace
site:arxiv.org monogamy N qubit W states singlet fraction transmission amplitude damping universal quantum cloning partial swap optimal 1 to 2 phase covariant cloning
site:arxiv.org lower bound on energy of quantum code vacuum minimal excited states orthogonal codewords communication few photon minimal expected number quantum message compression
"polygon inequalities" "saturation" qubits Higuchi local spectra marginal problem pure states generalized Pauli constraints stability arxiv
"quantum marginal problem" selection rules "distinguishable" extremal pinned hyperplane facets quantum marginals saturation qubits Schilling
"polygon inequality" "W states" local spectra qubits equality multipartite one-qubit marginal constraints quantum marginal Kirwan boundary
"local spectra" "W" qubits entanglement polygon one marginal maximally mixed unique up to local unitaries boundaries W polytope
"single-photon" "W state" fidelity certification population and visibility interference single excitation ensemble atoms Nature mode entanglement
"Verifying multi-partite mode entanglement of W states" arxiv vacuum single photon probabilities
"phase covariant" "cloning" vacuum one excitation asymmetric amplitudes optimum mapping Niu Griffiths cloner single photon arxiv
"entanglement polytopes" "single excitation" qubits marginal spectral inequalities W states Schilling generalized Pauli saturation selection rule extremal
site:arxiv.org implications pinned occupation numbers extensions non fermionic systems qubits polygon inequalities saturation selection rule
site:arxiv.org "When is a pure state of three qubits" determined by single particle reduced density matrices marginal unique
site:arxiv.org near extremal quantum marginal inequality stability saturating marginals polygon qubits pinning universal inequality spin qubit
site:arxiv.org minimizing energy of subspace Ky fan trace variational principle variational sum of eigenvalues low energy subspace passive error
site:arxiv.org distributed quantum error-correcting "W-state" code 1 excitation erasure threshold vacuum entanglement fidelity
"single excitation" "amplitude damping" quantum information flow qubit transfer fidelity state distribution unmodulated spin chain Bose PRL
"single excitation" "amplitude damping" qubit transfer efficiency arbitrary subset quantum channel normalized singular value communication passive spin chain transfer
qubit channels fixed displacement Bloch vector maximum average fidelity nonunital largest trace "amplitude damping" optimality fixed non-unitality bounds
"fully entangled fraction" qubit "marginals" upper bound local purity maximally mixed other amplitude damping tight qubit fidelity
"fixed marginals" maximal singlet fraction qubit channels amplitude damping upper bound singlet fraction quantum channel translation
site:arxiv.org qubit channel singlet fraction bound "amplitude damping" non-unitality average fidelity channel constraints maximal nonunital channels correction
"polygon" single qubit marginal constraints one-qubit local measurement W states saturation single excitation recovery fidelity lower probability amplitude damping
site:arxiv.org Ky Fan active subspace weight ground occupation near saturation robust single excitation W state verification subspace
site:arxiv.org local marginal probabilities minimum maximal achievable one sided singlet fraction pure state boundary reconstruction fidelity given one-site expectations noisy qubit channel
~~~
