# 26U · What does perfect verification identify?

28 December 2026 UTC · [Source 5717fe2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5717fe24f66b89d872c89c5a8c78b6a6e8b99471) · [Assumption under test](steering-proof.md#a-converse-without-assuming-the-tag-probabilities)

**Small claim.** Could the conditional preparation assumption of 26T be replaced by passing a single matching binary test with certainty? Require both marginal laws to be independent of the other setting and allow all common rotations. Keep the source size, test and reference frame fixed. Compare the right response on a directly prepared input and a tagged subensemble with the same direction. Include an opposite and an oblique analyzer. The tagged subset is a diagnostic. Check the full unconditional tables before interpreting it.

## Priority screen

* [Wilce, *A Royal Road to Quantum Theory*, QPL 2016 manuscript, p. 3, “Sharp models”](https://www.mathstat.dal.ca/~selinger/qpl/qpl2016/pdfs/QPL_2016_paper_34.pdf#page=3) calls uniqueness of the state giving probability one **sharpness**. This is exactly the needed condition if operational states are defined by their future statistics. After the direct proceedings link returned a lookup error, I checked the passage in the conference manuscript. [Barnum, Lee, Scandolo and Selby, Entropy 19, 253 (2017), Theorem 4.6](https://arxiv.org/pdf/1704.05106#page=8) derive state–effect duality for normalized **pure** effects in sharp theories with purification. See also [Chiribella and Scandolo, EPTCS 195 (2015), §4](https://arxiv.org/pdf/1506.00380). There is no argument here that an arbitrary two-output instrument is pure.
* [Zhu and Hayashi, Phys. Rev. A 100, 062335 (2019), Eq. 1](https://arxiv.org/pdf/1909.01943#page=3) make the second largest eigenvalue of the verification operator decisive for a fidelity bound. A pass space of dimension greater than one has zero verification gap. [Šupić and Hoban, New J. Phys. 18, 075006 (2016), Theorem 1](https://arxiv.org/pdf/1601.01552#page=9) assume a trusted quantum side and closeness of an assemblage for one-sided self-testing. Those are stronger data than the binary checks at issue. Nenashev's [Assumption P](https://arxiv.org/pdf/1601.08205#page=4) is precisely a state identification premise.
* [Fortunato et al., Phys. Rev. A 67, 062303 (2003), pp. 6 and 10, paragraph following Eq. 32](https://arxiv.org/pdf/quant-ph/0210057#page=10) explicitly use the spin decomposition of three qubits and describe a singlet paired with a logical qubit. [Higgins et al., Phys. Rev. A 83, 052314 (2011), Eq. 6](https://arxiv.org/pdf/1012.3525#page=3) give the binomial fixed-measurement vote for odd numbers of copies. Both constructions and the underlying verification failure are established. The task is to combine these controls with the very same tagged source and square tests of 26T, quantifying the failure without extra lost events.
* [Müller and Masanes, New J. Phys. 15, 053040 (2013), Eq. 2 and Appendix A](https://arxiv.org/pdf/1206.0630#page=6), [Galley and Masanes, Quantum 1, 15 (2017), Results 1–3](https://arxiv.org/pdf/1610.04859) and [*Spin-bounded correlations*, Commun. Math. Phys. (2024), Theorem 1](https://arxiv.org/pdf/2312.09278#page=8) distinguish symmetry of direction tests from dimension and response restrictions. See [23A](../StateGeometry/dial.md). A dependence just on relative angle deserves a separate test if the identification fails.
* Searched state verification, exposed faces, pure effects, steering, rotation representations, multiple-copy readout and collective spin. Looked backward and forward from the closest results. Some sources were accessible only by abstracts or indexed extracts. There is no priority claim for the comparison. Related questions about distinct angular response functions are screened separately before they are developed.

## Comparisons frozen before testing

1. A trusted two-dimensional receiver with a rank-one pass projector should identify the state. Give the shortest proof and accuracy limit. Remove only the restriction on the pass space by using the same three distinguishable qubits on the right in both preparations and a **fixed** binary majority measurement. Use a singlet pair and the steered qubit on one side of the comparison and three parallel preparations on the other. Keep the total number of systems, clock and control settings fixed. This is an ordinary quantum control. Its classical simulation must be specified. Do not copy an unknown state.
2. Require exact matching, reversal symmetry, invariance under rotations about the claimed direction and no possible dependence of either unconditional marginal on the other setting. Check the full eight-pattern receiver readout where that refinement is monitored. A failure of any constraint above $10^{-10}$ defeats the proposed counterexample. Derive the maximum discrepancy, then check the full tensor amplitudes against independent symmetry and counting arguments. Resolve a grid of directions and use 512 held-out Haar rotations with seed 262100 at the 26T height, and check the maximally entangled and product limits.
3. Primary test at calibrated single-system share 0.8, with 0, 0.5 and 1 as controls. Compare the joint + and A rate against tag mass times the direct A rate. Keep all launches. Use 20,000 trials per preparation and setting, seed 262101, simultaneous 99% coverage for all rates entering these four contrasts, and an illustrative 0.001 absolute bias per rate. Specify a test for leakage out of the intended mode, a sufficient sample size and the narrow scope of rejection. Keep simulations separate from laboratory evidence.

## Search record

Web and scholarly queries on 28 December 2026 UTC. The wider search also covers the possible next question.

~~~text
m2080  operational probabilistic theories pure effect unique normalized state with unit probability pure sharpness effects state duality Chiribella theorem
m2081  "certainty" "pure state" unique face verification operational theory GPT sharp measurement pure sharpness pure state identification effects convex geometry
m2082  "qubit" "verification" certainty state verification spectral gap degeneracy ancillary degrees of freedom device imperfections pure states robust
m2083  perfect verification no-signalling EPR steering assemblages self testing trusted local qubit one sided device independent no postquantum
m2084  "pure steered state" EPR steering two pure conditional states local hidden state perfect predictability no-signalling unknown receiver
m2085  "Born rule" "spin" polarizer qubit verification matching certainty postulates steering probabilities Nenashev pure self testing
m2086  qubit preparation "side channel" extra dimensions hidden degrees freedom Bloch sphere post selection unambiguous quantum source flaws verification leakage
m2087  "pure state" GPT "unique" sharp effect dually exposed operational probabilistic derivation quantum theory sharpness Hardy bistochastic
m2088  "post-quantum steering" no signaling conditional system with untrusted measurement prepare and measure verification tomography single trusted operational equivalence
m2089  "Born rule" rotation symmetry qubit higher spherical harmonics frame non quantum general probability Galley Masanes alternatives effects
m2090  "sharp theories with purification" "unique" normalized state probability 1 effect pure proposition diagonalization Chiribella
m2091  one bit systems SO(3) covariant probabilities spin direction bits generalized probabilistic theories higher harmonics Mueller Masanes
m2092  quantum verification one sided device-independent self testing trusted Hilbert space pure qubits robust steering fidelity effects
m2093  single-qubit state verification rank one projective measurements mixed preparations fidelity lower bound quantum hypothesis testing
m2094  "sharpness" "pure effects" unique state probability 1 Chiribella Wilce sharp model GPT counterexample disk polytopes
m2095  "rigidity" steering pure state verification no signalling perfect correlations unknown Hilbert space remote state preparation certified
m2096  "Bloch sphere" "steering" conditional responses zonal functions Legendre unique no signaling rotations tests Born derivation
m2097  "no-signaling" "Born rule" conditional probability axisymmetry rotation group spin higher harmonics Bell pair singlet Gleason symmetric rotations
m2098  "Born" "Spherical harmonics" "no-signaling" probability postulates pure states alternatives qubit observable rotations no signalling entangled steering
m2099  rotationally invariant probabilistic theories spin directional reference frames conditional qubit higher spherical harmonic steering postulates
m2100  "steering" phase covariant rotational single verification ensemble no signalling spherical harmonics axisymmetric correlators conditional state
m2101  "addition theorem" "spherical harmonics" linear independence point evaluations sphere finite set zonal spherical functions fixed degree positive definite
m2102  "linear independence" "zonal harmonics" Legendre finite sphere fixed degree fundamental system reproducing kernel gram matrices
m2103  "frame functions" "qubit" Caves spherical harmonics tetrahedron antipodal probabilities preparation mixtures
m2104  spin coherent state majority vote probability spin 3/2 polarization qubit detector multiphoton squashing model covariant SU(2) basis single photon
m2105  "universal squashing" arbitrary basis threshold detectors qubit polarization statistics majority voting spin 3 photon
m2106  single qubit squashing model all bases polarization threshold detectors arbitrary number states proof no universal exact model
m2107  spin transformations generalized probabilistic theories higher spin rotation response probability covariant bit ensembles Masanes Galley direction bit
m2108  "operational equivalence" "state verification" generalized probabilistic theories pure state exposed face singleton sharpness distinguishability GPT
m2109  single source nonmaximally entangled "Born rule" rotation no-signalling importance post-measurement state conditional perfect correlations ensemble
m2110  "no-signalling" "higher-spin" rotation correlations "Legendre" qubit spin probability quantum theory generalized GPT
m2111  "sharp" "one state" verification theorem pure effect normalized state Chiribella Scandolo Wilce
m2112  "maximal steering" probability relationships frame functions Born rule unique conditional spin measurements HJW assemblages no-signaling
m2113  "single qubit" spin verification probability directional bit angular response SO(3) sharpness higher angular frequencies universal quantum rotations GPT
m2114  "majority vote" cloned photons qubit estimation polarization rotation spin copies optimal qubit discrimination collective measurement 3 copies
m2115  "majority voting" polarisation measurements multiple copies qubit probability path detector collective spins spin coherent states
m2116  "three" "singlet" noiseless subsystem collective rotation one qubit plus singlet spin decoherence free subsystem encoding spins qubits proof
m2117  singlet state collective spin rotation spin sectors distinguishable three qubits angular momentum polarimetry total Stokes invariant multiplicity
m2118  "spin-bounded correlations" rotational symmetry qubit Born rule unrestricted SO(3) representation directional boxes no signaling
m2119  "direction bits" three-dimensionality information-theoretic noisy directional reference frames spin alternative Born rule probabilities group SO(3)
m2120  "conditional" "spherical harmonics" qubit spin polarization prepare measure no-signalling derivation quantum probabilities legendre
m2121  "no signaling" steering probability conditional ensemble arbitrary probabilities affine Born Nenashev qubit angle Malus law generalized
m2122  "conservation" Malus law steering no signaling entropy derivation ordinary quantum probability rotating axes qubit angle transition probability
m2123  "Legendre" singular "spherical harmonics" rotated qubit probability uniqueness no signaling single angle conditional measurements spherical designs frame functions
m2124  "verification" "sharp" pure state faces distinguishable probabilistic theory pure effect exposed orthogonality quantum axioms Wilce sharp
m2125  site:arxiv.org no signalling principles quantum "spin" bounded sharpness directional bit Müller Galley orthogonal rotation probabilities harmonic postulates
m2126  "no-signaling" spin polarization alternative Born law "conditional" higher harmonics Malus Leggett locality
m2127  "3 qubit" "collective" singlet spin 1/2 3/2 decoherence free Schur transform distinguishable
m2128  "classification" GPT Bloch ball direction bit Laplace harmonics "No signalling" qubit postulates angular measurements verification nonideal
m2129  "generalized Malus law" "no signaling" steering qubits nonlocal hidden polarization models Leggett inequalities probabilities
m2130  "quantum state verification" "pure states" uniqueness matching basis errors pure effect tomography information theoretical
m2131  probability linearity conditional no signalling directional covariance "Malus" alternative qubit probability postulates steering isotropic
m2132  "partial tomography" single qubit orientation axioms Born rule no signaling Werner steering envariance rotations Gleason finite tomography
m2133  Wilce sharp models maximally informative unique state QPL 2016 pure outcome title sharp state uncertainty
~~~

## Additional comparison before simulation

How far apart could *any* two perfect passers of the three-qubit test be when the apparatus turns, with and without invariance of the preparation around its axis? This is a subspace angle problem. [Björck and Golub, Math. Comp. 27 (1973), Theorem 1](https://rainbow.ldeo.columbia.edu/~alexeyk/BjoerckGolub1973.pdf#page=2) already identify the relevant singular values. Only excerpts were accessible from the scanned paper. See also [Definition 2.6 and following formula](https://optimization-online.org/wp-content/uploads/2016/06/5478.pdf#page=6). Related rotation experiments include [*Certifying the quantumness of a nuclear spin qudit through its uniform precession*, Newton (2025)](https://doi.org/10.1016/j.newton.2025.100017). I could verify its abstract, not the full text. Our objective is the diameter of pass probabilities for one new orientation, with a promise of certainty in the old orientation. No priority claim. Compare any formula to a direct eight-dimensional compression and remove cross-weight coherences independently. Use the same tolerance and report extreme orientations separately from the primary count test.

~~~text
m2134  principal angles between positive spin subspaces rotated half-integer Wigner d matrix spectrum spin projection sign projectors
m2135  "spin 3/2" sign spin observable majority qubit rotation probabilities Wigner small d coarse grained dichotomic spin measurements
m2136  "spin-3/2" "Wigner" spin angular distribution projections probability positive spin measurement coarse graining
m2137  "spin" "principal angles" prolate spin projectors Slepian spin systems angular momentum position polar cap Wigner rotation
m2138  dichotomic observables high spin Bell correlations sign spin operator nonlinear spin 3/2 identification classical limits
m2139  "subspace verification" quantum leakage angular momentum sign qubit transition Wigner d first two eigenvalues
m2140  "majority vote" in quantum mechanics three spin-1/2 qubits collective measurement angular rotation dependence positive magnetization rotation
m2141  "principal angles" between eigenspaces of angular momentum positive negative spin operators angle between two subspaces Wigner sign j
m2142  "Wigner" sign spin sequential SG measurement positive spin 3/2 dichotomic projection non-Luders degeneracy measurement
m2143  spin systems Bell sign measurements hemisphere projection quantization spin half integer edge spectra Wigner d functions
m2144  joint numerical range projection product two Hermitian principal angles possible measurement probabilities theorem
m2145  quantum effects sharp two projectors principal angles rotated projection matrix spectral gap degeneracy quantum verification diagnostic
m2146  "spin 3/2" "sign" "noncommutativity" angular momentum projectors overlaps highest weight collective rotations symmetric powers
m2147  "principal angles" theorem 1 Golub Bjorck 1973 singular values cos theta DOI subspace
~~~
