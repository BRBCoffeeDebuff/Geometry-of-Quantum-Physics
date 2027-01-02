# 69M · Can a boundary count the charge levels of a single frequency?

31 December 2026 UTC · [Source fa7d7e67](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fa7d7e676b499c8842919bc47f1e8c3ce8a779b4) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

For [69L](finiteoctave.md), ask what a coherent boundary description of the high branch alone must retain. Compare a fixed isometry on the span of charge rotations, a description of visible labels alone and a description with an unobserved reference. Inspect finite kicks with and without a known alias-free band. For a uniform register of M controlled rotations, try bounding the high mass missed by the best D width-w intervals by the register rejection probability outside D dimensions times a factor independent of D. Combine with the binary sign comparison. Use ordinary quantum mechanics as the comparator. An ordinary random classical phase also produces the register correlations. No physical area law or coupling to gravity is assumed.

## Prior work

* [Marvian and Spekkens, Eq. (3)](https://arxiv.org/pdf/1105.1816#page=3), [PRA](https://doi.org/10.1103/PhysRevA.90.014102), identify orbit Gram matrices with characteristic functions. [Yang, Xie and Stoica, Theorem 1](https://arxiv.org/pdf/1505.02510#page=4), [IEEE TIT](https://doi.org/10.1109/TIT.2016.2553041), give the low-rank positive Toeplitz decomposition. Exact counts are standard. [Quantum stopwatch, frequency projection following Eq. (4)](https://arxiv.org/pdf/1703.05876#page=4), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2017.0773), compresses clock signals using a known concentration region. Here we need the reverse implication.
* [Harlow, Theorem 3.1](https://arxiv.org/pdf/1607.03901#page=12), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-017-2904-z), treats finite-dimensional reconstruction on a code. Reproducing one collection of effects is weaker than isometrically encoding all rotation superpositions. [Bartlett et al., §II on total photon number](https://arxiv.org/pdf/quant-ph/0610030#page=5), [RMP](https://doi.org/10.1103/RevModPhys.79.555), explain the reference dependence. [Dorner et al., Eqs. (3)–(4)](https://arxiv.org/pdf/1301.7021#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.110.230601), measure a conditional overlap with a quantum probe.
* [Aubel and Bölcskei §4.2, after Eq. (22)](https://arxiv.org/pdf/1701.02538#page=11), [Appl. Comput. Harmon. Anal.](https://doi.org/10.1016/j.acha.2017.07.006), trace the separated Fourier lower bound to Selberg and Moitra. [Chappell §1](https://arxiv.org/pdf/math/9807175#page=1), [Discrete Math.](https://www.sciencedirect.com/science/article/pii/S0012365X02004338), reviews Greene–Kleitman Theorem 3.11 on unions of antichains. Try combining these tools on subsets separated by more than w.
* [SODA 2023, Theorem 1](https://arxiv.org/pdf/2211.11328#page=3), [proceedings](https://doi.org/10.1137/1.9781611977554.ch159), treats Frobenius approximation with increased rank. See also [Theorem 1 of the subsequent fast approximation paper](https://arxiv.org/pdf/2404.13757#page=4) and [Theorem 3.4 on perturbed separated subspaces](https://arxiv.org/pdf/2511.17239#page=11), preprint versions consulted. Our target is mass of the original, potentially continuous spectrum in exactly D intervals from one measured rejection probability. No separation of all its support. Searches of accessible texts, citation leads and indexed abstracts do not settle priority.

## Before calculation

Set the kick step so one charge unit gives one cycle. The independently calibrated high band has length at most half a cycle. Compare the full conditional evolution with a reduced phase average, including off-grid charges. Optimize interval mass separately by exhaustive starts in small cases, dynamic programming for larger ones. Compare a projection bound with the exact orthogonal grid and a smooth law. Hold out repeated and nearly coincident charges, D larger than the true count, a phase reference with compensating charge, and a comb folded onto one pattern. Tolerance $10^{-9}$, seed 69013, sampling within five standard errors. Check tighter estimates on the known Fourier grid separately.

One primary test. Fix a rank-two register projection before evaluation. With equal probabilities run either the high register check (M=64, w=1/32 cycle per step) or the balanced 69L sign trial with two independent identical lows. No reference for reading the sign. Null — no width-w low interval exceeds .8. Reject for at most 28 failures in 20,000 independent shots, missing reports counted as failures. Budget .0003 absolute bias and use .00045 true failure as a near-ideal alternative. Require both directional binomial risks below .001 or log failure. Explore sensitivity to loss and bandwidth separately.

## Search log

~~~text
quantum resource theory asymmetry pure state cyclic span characteristic function orbit dimension energy eigenvalues Marvian Spekkens Theorem
quantum clock orbit span superposition energy states dimension time translations overlaps projective boundary representation rank characteristic function quantum metrology
quantum states orbit finite rank Gram matrix energy support Toeplitz Vandermonde theorem Caratheodory time spectral measure aliasing subspace identification
holography finite entropy boundary quantum dimensions time correlation function spectral form factor discreteness limited dimension AdS CFT unitarity code
approximate compression group covariant families quantum clock pure states energy spectral concentration effective dimension time average
measuring quantum state energy distribution characteristic function Ramsey kick phases conserved charge reference frames controlled unitary overlaps
site:arxiv.org 2026 holographic compressed time evolution finite dimensional boundary spectral count Krylov dimension time translations rank energy
site:arxiv.org "Vandermonde decomposition" "Toeplitz" rank theorem unique Yang Xie Caratheodory
site:arxiv.org "quantum stopwatch" frequency projection Yang Chiribella quantum storage
site:arxiv.org "Krylov dimension" number distinct eigenvalues energy states evolution proof time signal basis quantum grade
site:arxiv.org holographic dictionary AdS quantum error correction finite information time correlation Harlow theorem reconstruction relative entropy finite dimensions
site:arxiv.org "characteristic function" controlled work interferometry Ramsey quantum control Dorner Mazzola
site:arxiv.org synchronizing phase reference lifting superselection charged hidden reference characteristic function group orbit physical kick
site:arxiv.org dimension witnesses overlap pure states gram matrix Hilbert space states equality purity fidelity 2025
site:arxiv.org quantum finite time orbit dimension spectral concentration interval effective rank Gram matrices time signal width Slepian entropy energy distribution filtering approximate
site:arxiv.org time dephasing energy intervals concentration "effective dimension" finite time equilibration eigenvalues Short Farrelly Malabarba
approximate rank positive semidefinite Toeplitz matrix spectral measure concentration near k frequencies Fourier support separated clusters tail trace
"finite rank" stationary kernel spectral measure "atoms" theorem low rank approximations Bochner eigenvalue tail concentration Fourier
Fourier sparse frequencies spectral concentration from low rank effective rank time covariance approximate Toeplitz trace norm rank-k leverage score
Ingham inequality nonharmonic separated exponentials concentration frame lower bound Montogomery Vaughan continuous estimate
site:arxiv.org charge "holographic" boundary bulk time translates reconstruct energy uncertainty spectral resolution finite-dimensional clocks
site:arxiv.org dimension certify quantum clocks spectral support "Gram matrix" distinguishability phase oracle 2026
site:arxiv.org lower bound number frequencies Toeplitz rank measure support spectral estimation approximate cluster 2025 2026
"Vandermonde decomposition" Yang Xie theorem 1 doi IEEE 2016 positive semidefinite rank
"frequency" "tail" "rank" Toeplitz spectral measure union intervals Fourier large sieve eigenvalue bound approximate support low rank PSD
"low-rank approximation" spectral measure near k points Fourier modes continuous estimation "Toeplitz" leverage clusters eigenvalue tail bound 2026
"large sieve" "Ky Fan" eigenvalue concentration measures separated frequencies union intervals rank
"majorization" "eigenvalues" "Gram" ensemble weights Ky Fan orthogonal states projecting eigenvalues Schur Horn theorem entropy quantum
"coherent" "dimension witness" inaccessible environment Kraus rank ancilla control superposition unitaries interferometry which path Gram matrix quantum
site:arxiv.org quantum information relative phase "superselection rules" reference frames global phase hidden subsystem total charge Bartlett Spekkens
weighted k interval covering points line dynamic linear programming integrality disjoint chains Greene Kleitman poset Dilworth maximum weight k antichains theorem interval orders
site:arxiv.org "k-antichain" polytope integer decomposition Stanley Greene Kleitman chains k-families theorem
site:arxiv.org "quantum" orbit compression "spectrum" eigenvalue Schur-Horn ensemble probabilities Ky Fan inequality Nielsen
site:arxiv.org Toeplitz "large sieve" Moitra Theorem separated unit circle Vandermonde condition number
site:arxiv.org nodes on unit circle condition number Vandermonde singular value lower bound Aubel Bolcskei large sieve
"Vandermonde Matrices with Nodes in the Unit Disk and the Large Sieve" DOI Aubel
"Structured Approximation of Toeplitz Matrices and Subspaces" 2026 DOI theorem
"Polyunsaturated Posets and Graphs" DOI West Greene Kleitman
"Approximate" rank "leverage" low spectral concentration atomic support bound D intervals signal subspace MUSIC low rank blanket tail eigenvalues frequency measure separated
"Quantum Stopwatch" "frequency projection" citation 2026 quantum clock compression typical subspace general states
~~~
