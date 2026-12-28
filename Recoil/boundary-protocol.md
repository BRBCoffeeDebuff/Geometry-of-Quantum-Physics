# 28H · Which temporal interference records determine the joint reading?

28 December 2026 UTC · [Source 9a855c7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a855c74015c60c40143e7fa56a64b5378f3c41a) · [Three-party measurement](robust.md) · [Earlier boundary question](../WaveHistory/hologram.md)

**Small claim.** A boundary can retain three successive source-column registers from the common receiver. Suppose it stores just the occupation statistics on each pair and the complex exchange fringe for moving one active label to the other register, with no information about the spectator. Do these numbers fix the 28G mean? Test at the chosen pulses and on altered inputs. If unresolved internal ports spoil the inference, try adding the weight of antisymmetric labels when both sites are active. Identify which phase or record remains inaccessible. Do not equate this boundary with a spacetime duality.

## Closest earlier results

* [Parashar and Rana](https://doi.org/10.1103/PhysRevA.80.012319), PRA 2009, [Eq. (4) and proof following it](https://arxiv.org/abs/0809.4394), recover a pure W state from bipartite marginals. Their [generalization](https://doi.org/10.1088/1751-8113/42/46/462003), J. Phys. A 2009, [Theorem 1](https://arxiv.org/abs/0910.1422) covers generalized qudit W states. Here single- and double-transfer coherences enter the same interference measurement, and their signs matter separately.
* [Qiu et al.](https://doi.org/10.1109/TIT.2026.3699321), IEEE publication record 2026, [mixed-state results](https://arxiv.org/abs/2512.20133), and [Qiu et al.](https://arxiv.org/abs/2608.24061), 2026 preprint, Theorem 16, Proposition 18 and Theorem 19 address uniqueness from complete local marginals and rank obstructions. An operator connecting 000 and 111 is invisible here even with all pairs. We seek one number and specific relative coherences, allowing many compatible global states.
* [Baldwin, Deutsch and Kalev](https://doi.org/10.1103/PhysRevA.93.052105), PRA 2016, [Corollaries 1–2](https://arxiv.org/abs/1605.02109) treat bounded-rank tomography and robustness with positive reconstructions. A positivity argument confined to a saturated measurement needs its own error bound. [Mićuda et al.](https://doi.org/10.1364/OPTICA.6.000896), [Eq. (6)](https://arxiv.org/abs/2008.01599), Optica 2019, already certify genuine tripartite entanglement from separable pair data in another state. Pair-only certification as such is prior work.
* [Menssen et al.](https://doi.org/10.1103/PhysRevLett.118.153603), PRL 2017, [Eqs. (1)–(4)](https://arxiv.org/abs/1609.09804), show a collective phase missing from two-photon distinguishabilities. [Englbrecht et al.](https://doi.org/10.1103/PhysRevLett.132.050201), PRL 2024, [Eqs. (1)–(3)](https://arxiv.org/abs/2307.06626), distinguish internal and external information by permutation symmetry. [Novo et al.](https://arxiv.org/abs/2601.14204), preprint 2026, Sec. II, discusses optical permutation measurements. The present registers can each be empty or contain one of multiple active labels. The joint analyzer preserves their time order.
* [Fuenzalida et al.](https://doi.org/10.1103/PhysRevA.109.022413), PRA 2024, [abstract and scheme](https://arxiv.org/abs/2211.10304) use path identity and a reference qubit for tomography. Here each measured coherence is specified explicitly. No additional physical reference state carrying the unknown amplitudes is allowed.
* Checked prior and subsequent work on W marginals, phase retrieval, mixed states, internal distinguishability and optical holography. Locations refer to openly available manuscripts. Search and citation coverage are incomplete. No priority claim.

## Frozen comparison

* Compare a positive-state reconstruction against direct three-register traces, starting with the nominal 28G output. Data levels are (i) pair occupancy probabilities, (ii) those plus both quadratures of pair hopping, (iii) those plus antisymmetric-pair checks. Preserve all labels internally. Contrast a scalar ideal train with unrestricted compatible states. Seek two positive states matching even the complete occupation-string probabilities and pair fringes to $10^{-9}$, with different signs of the score. Search for a singular case with the additional checks too. Keep changes of the relative phase, a calibration error and spectator-label permutation as controls.
* Probe stability of a proposed inverse using a measured first-pair alignment error and directly measured label symmetry defects. Hold out the 28E equal areas, the 28G chirp, nonidentical links and mixed states with internal labels. Bound the discrepancy of the inferred score against the true one. Require a deterministic bound valid on all positive states in the declared domain. Numerical agreement on its exact subset within $10^{-8}$. Compare a conventional semidefinite range calculation if useful. Identify which exchange readings can be made by separate pair operations.
* Test the cost for the original target. Preassign the early ratio from independently known controls. One lower confidence bound on the fixed 28G score, family-wise size .01 and target power .95. Analyze ideal records and the earlier .92 registration, .02 sign flip and .010 mean bias where applicable. Use independent groups with no conditioning on successful transfers. A required precision below the calibration floor is a negative result. No laboratory data.

## Search ledger

~~~text
m4101  reconstruct one excitation W state and two-excitation state "two-body marginals" mixed state U(1) 3-qubit rank-one blocks wavefunction determination
m4102  "two-body reduced" "W" and anti-W uniquely determined among mixed states excitation sectors marginal problem phases number conservation 3 qubits
m4103  Dicke states reconstruction W states by bipartite marginals uniqueness quantum marginal problem generalized Dicke state reconstruction correlations
m4104  "phase retrieval" quantum state reconstruction full counting statistics single-particle density matrix reduced three modes coherences Dicke states
m4105  holography multiphoton wavefunction reconstruction higher order coherence first order indistinguishable entangled states photon counting indistinguishability three bins
m4106  "quantum holography" reconstruction two photon state off-diagonal joint phase first-order coherence density matrices without postselection two-photon tomography stimulated emission
m4107  recover quantum state single-particle density matrix basis populations photon correlations phase retrieval rank-one block thermal states coherence holography
m4108  "two-body" "W state" "Dicke" irreducible correlations support reconstruction marginal W uniquely determined generalized Dicke states 3 qubits
m4109  "anti-W" "marginals" mixture three qubits reconstruction state entanglement two-body rank two quantum tomography coefficients
m4110  tomography partial pure three-qubit states given moduli and first order coherence correlations spin exchange photon numbers one-body marginals
m4111  "Gram matrix" phase retrieval rank two diagonal entries reconstruct two vectors from sum of outer products known moduli Bloch sphere source localization phase mixing polarization
m4112  "phaseless" polarization coherency matrix decomposition given magnitudes Gram factorization two sources matrix recovery known intensities independent states Jones
m4113  conditional interference first-order visibility photon number correlation quantum coherence in three temporal bins density-matrix reconstruction phase counting
m4114  "boundary" holographic reconstruct low rank three-site number conserving state two point functions occupation probabilities coherent photons
m4115  "quantum marginal" fermionic three modes restricted correlators coherences number preserving tomography W states noisy
m4116  3 modes multiple photon state "coherence" density tomography photon-number resolved records fixed excitation phases interference Hong Ou Mandel single particle reduced 2026
m4117  "U(1)" "quantum marginal problem" rank-deficient state rigid completion tree graph coherence three qubits unique determination among all states
m4118  "saturating" Cauchy Schwarz positivity "quantum tomography" density matrix completion rank deficient robust uncertainty propagation
m4119  "low rank" symmetric mixed states two reduced density matrices uniqueness stability reconstruction absolute errors marginal standard form
m4120  "quantum state tomography" "strictly complete" PSD completion mixed states bounded rank measurements saturation inequalities errors positivity
m4121  holographic reconstruction of n-photon wavefunctions coincidences coherent state reference term induced coherence phase optical tomography 2026
m4122  two point correlators determine n qubit Dicke generalized W states low rank UDA 2026 local measurements reconstruction of mixed quantum states rank one excitation sectors
m4123  "two-particle" photon "swap" symmetry measurement internal distinguishability reduced density matrix identical modes HOM many-particle reconstruction tomography qubit statistics
m4124  "bosons" "internal" multiphoton indistinguishability collective swap symmetric subspace photon temporal modes reconstruction partial permutation expectation value swap test HOM pairwise triad phase
m4125  "three photons" "pairwise" "triad phase" distinguishability multiphoton partial internal labels witness interference tomography eigenstates exchange counterexample
m4126  "pairwise" "indistinguishability" more than two photons symmetric subspace lower bound from pairwise Hong Ou Mandel sparse linear optics 2026
m4127  "single-particle" coherence "saturation" Cauchy-Schwarz inequality degree of coherence proportionality optical quantum fields two beams maximal visibility paths which-way
m4128  "one particle density matrix" "pairwise coherences" rank one saturation Cauchy Schwarz inequality determinant of marginal state unique reconstruction W states anti-W
m4129  "quantum marginal problem" mixtures W anti-W two marginals positive semidefinite saturation cauchy schwartz rank defect
m4130  "genuine multipartite" pairwise source spectroscopy coherence excitation manifolds first-order coherence indistinguishable photons 3 modes W states partial phase
m4131  "first-order coherence" "triad phase" partial distinguishability reduced internal states S3 density reconstruct photon coherence negative odd swap
m4132  "uniquely determined" incomplete two marginals rank deficient "three-qubit" mixed states generalized W excitations anti W measurements 2026
m4133  "strictly complete" bounded rank tomography ill conditioned near positivity saturation stability Gram completion small perturbation pure-state boundary error square-root quantum tomography
m4134  "partial trace" Cauchy equality complementary slackness positive semidefinite matrix completion unique low rank Gram covariance incoherent mixtures "phase retrieval"
m4135  "coherence" "gap" "fringe visibility" phases vacuum coincidence multiparticle detector interferometer state recovery distinguishability measurement total excitation coherent history
~~~
