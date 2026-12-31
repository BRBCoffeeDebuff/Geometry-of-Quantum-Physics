# 25E · How many settings can reveal exchange?

28 December 2026 UTC · Starting commit 23240549ea7a1c2f5152d05164c83fdd5a3b8086 · [Rotation result](spin.md)

**Question.** One particle enters each side of a lossless balanced mixer. Every internal state, even an entangled one shared between the inputs, is unknown but the same density matrix applies independently of the later setting. Given arbitrary unitaries on one complete $d$-dimensional internal space and just split-versus-together counts, how many fixed choices suffice to identify the exchange sign for every such state? Does one untouched extra label break identification? Restrict first to ideal number detection. Physical timing and imperfect photon counters require a separate design.

## Prior screen

* [Giovannetti, Laser Phys. (2006), Eqs. 11–13 and 16–18](https://arxiv.org/pdf/quant-ph/0605223). Coincidence depends on exchange times a signed internal overlap. Averaging **over input states** gives $1/2\mp1/(2d)$. Here a fixed unknown input faces randomized settings. [Garcia-Escartin and Chamorro-Posada, PRA 87 (2013), Fig. 16](https://arxiv.org/pdf/1303.6814) identify the optical destructive SWAP test.
* [Shchesnovich, preprint v4, Eqs. 16,19 and Table I](https://arxiv.org/pdf/1412.0279) demonstrates that antisymmetric hidden states reverse apparent statistics in passive interferometers. [Tschernig et al., Nat. Photonics (2021), Eq. 2 and Figs. 2–3](https://arxiv.org/pdf/2011.08777) measured a photon exchange phase in a different two-interferometer protocol with prepared indistinguishable photons. [Ehrhardt, Heinrich and Szameit, Nat. Photonics (2021 online)](https://doi.org/10.1038/s41566-021-00943-3) show why tailored loss matters.
* [Davidson, Marcoux and Radjavi, Thm. 1.2 and Ex. 1.5](https://arxiv.org/pdf/0706.2449) prove the minimum complex dimension of a transitive matrix space. [Bhat, Quantum Inf. Comput. (2006), Thm. 1](https://arxiv.org/pdf/quant-ph/0409032) gives the equivalent product-free dimension bound. They imply the lower count $2d-1$ already on product states. Spanning such a space is not sufficient for a strictly positive comparison on entangled states.
* [Johnston, PRA 87 (2013), Thm. 1](https://arxiv.org/pdf/1305.0257) constructs maximal negative-partial-transpose subspaces. [Li, Wang and Duan, PRA 95 (2017), §III C, Thm. 5 and Eqs. 7–9](https://arxiv.org/pdf/1702.00231) are the closest construction. A dimension $2d-1$ support admits an operator whose partial transpose is strictly positive. Their proof uses a sum over anti-diagonals with adjustable weights. Example 1 uses $d^2-d+1$ or more orthogonal maximally entangled vectors. The additional requirement here is exactly $2d-1$ equal-weight vectors each obtained by vectorizing a unitary. The available support theorem alone does not provide such a decomposition.
* [Girard et al., Commun. Math. Phys. (2022), Werner–Holevo discussion](https://doi.org/10.1007/s00220-022-04412-y), [Levick and Rahaman, QIP (2021), Cor. 3.12](https://arxiv.org/pdf/2105.00975) give related symmetric unitary bases. The full symmetric subspace uses $d(d+1)/2$ vectors. Minimize settings for sign recovery separately from maximizing the guaranteed separation.
* [Legero et al., Appl. Phys. B (2003), Fig. 2](https://arxiv.org/pdf/quant-ph/0308024) is the baseline for the later timestamp study. All-unresolved and time-tagged coincidences are different data.

Followed references on both sides of the optics and matrix-space questions, including forward title, author, theorem and equivalent keyword searches. Indexed abstracts and accessible versions only. No exhaustive citation graph or priority inference. The possible advance is attaining the minimum dimension with physically allowed one-arm settings. Exact uniform averaging and ordinary two-particle interference are established.

## Frozen tests

* Balanced number-preserving mixing, known one particle per path. Compare standard symmetrized and antisymmetrized propagation with a distinguishable baseline of 1/2 splits. Independent phase-random classical equal powers give normalized output intensity products and require a separate detector law for discrete counts. No use of a chosen winner to evolve the particles.
* Test whether $2d-1$ equally likely unitary choices suffice without identifying the state. Try a diagonal phase on either side of the same mixing matrix, with the same integer phases on each side. The mixer is the exponential of the real skew nearest-neighbor matrix (lower off-diagonal +1). Check the small-angle leading blocks and the full Hermitian spectrum. Use $d=2,\ldots,8$ and coupling times 0, 0.1, 0.25, 0.5, 0.8 and 1.2. Compute small gaps with a separate high-precision method. Retain zero and negative margins. Do not interpret a tiny signed double-precision eigenvalue as a proof.
* Analyze $I,X,Z$ in two dimensions, a five-setting three-mode rotation with cosine $3/5$ and angle parameter $\arccos(3/5)/\sqrt2$, and the full $d^2$ discrete shift and phase set as controls. Require margins $1/3$, $1/25$ and $1/d$ respectively or preserve the failure. Try deleting a setting. Compare a proposed setting-count versus margin bound.
* For $d=2,3,4$ propagate 32 random pure states per dimension, a state in the smallest-eigenvalue space, and random product and mixed controls by explicit two-label symmetric or antisymmetric wave functions. Compare full probabilities and normalization with the signed overlap. Seed 250005. Check the full coincidence ambiguity by appending an inaccessible antisymmetric two-level label and reversing the exchange sign. Hold out a common basis rotation and a splitter with power transmission 0.58. Absolute probability tolerance $10^{-10}$. Numerical eigenvalue accuracy target $10^{-10}$ absolute, reporting any sign ambiguity separately.
* Primary proposed comparison uses the three qubit settings with unconditioned split counts and 1% maximum absolute bias. Give a simultaneous or single 95% rejection rule as appropriate. Discuss the price of minimal settings against the full set. This assumes a certified number sector and complete access to internal modes. If either assumption fails, carry the result to a readout-specific follow-up.

## Searches

28 December 2026 UTC. Scholarly search m237, m246, m256, m278, m302. Others via web. Includes unsuccessful queries.

~~~text
m229  site:arxiv.org distinguish bosons fermions exchange statistics unknown internal states Hong Ou Mandel interferometry swap test random local unitaries Haar twirl distinguish particles entanglement unknown overlap coincidence hidden degrees of freedom independent statistics
m230  site:arxiv.org Hong Ou Mandel effect "exchange statistics" arbitrary internal states simulate fermions bosons entangled photons indistinguishability hidden entanglement polarization exchange phases interference
m231  site:arxiv.org "Hong-Ou-Mandel" random unitary one photon randomized polarization averaging swap test tomography unknown qudit two photons Haar average bunching entangled unknown exchange sign
m232  site:arxiv.org "Hong-Ou-Mandel" two photon singlet anti bunching exchange effects particles tests spin statistics distinguishing simulated bosons from fermions entanglement hidden antisymmetry bosonic statistics
m233  site:arxiv.org "Hong-Ou-Mandel" "twirling" hidden modes two photon unitary designs SWAP polarization entanglement averaging robustness particle statistics measurements
m234  site:arxiv.org two photons "bosonic statistics" HOM violation tested constraints degree exchange antisymmetric population entangled internal state exchange phase photons bosonic behavior experiment QFT 2026
m235  site:arxiv.org "Hong-Ou-Mandel" "exchange phase" measurement fermions bosons exchange sign arbitrary internal state coincidence semi device independent statistics test superselection 2025 2026
m236  site:arxiv.org "exchange statistics" hidden internal degrees of freedom entangled bosons fermions simulate all output statistics boson sampling Tichy Shchesnovich antisymmetric internal photons modes particles interferometers permutation
m237  Hong Ou Mandel twirl random unitaries internal degrees of freedom exchange statistics unknown two particles entanglement sign antisymmetric state switch measurement counterexample distinguish bosons fermions
m238  site:arxiv.org Legero time resolved two photon interference arbitrary entanglement pulse timing difference quantum beats detector efficiencies imperfect sources HOM coincidence noise jitter detector dark counts memory recovery 2026
m239  site:arxiv.org Hong Ou Mandel interferometry practical photon sources detection efficiency multiphoton contamination visibility dark counts non-number resolving joint click detection 2025 2026 formulas loss time jitter
m240  site:arxiv.org polarized photons "Hong-Ou-Mandel" reconstruct arbitrary mixed state symmetry unitary on one photon group average black box tomography fermions qudits one-sided polarization rotations Werner state swap
m241  site:arxiv.org Pauli twirl singlet / triplet random measurement single photons projection HOM interference universal lower bound swap overlap mixed state arbitrary hidden labels entangled noise dimension witness qudit unitary 1-design
m242  site:arxiv.org "anti-coalescence" entanglement photons photon exchange spectral amplitude hidden degrees of freedom Hong Ou Mandel experiment 2025 2026 coincidence probabilities fermions signs path encoding
m243  site:arxiv.org "time-resolved" two-photon interference HOM Legero antibunching photon exchange time of arrival orthogonal temporal modes frequencies time bins quantum beats 2026
m244  site:arxiv.org "particle statistics" two-particle indistinguishability measurement interferometer bounds arbitrary entangled internal states restricted measurements hidden modes spin statistics exchange sign 2026
m245  site:arxiv.org "Hong-Ou-Mandel" randomized measurements bosonic statistics interferometers statistical phase variable unitary on internal degree distinguish arbitrary fixed permutation symmetry entanglement
m246  Hong Ou Mandel effect verifying exchange statistics distinguish hidden internal antisymmetric particles single arm polarization randomization averaging SWAP operator unknown input tests
m247  site:arxiv.org minimum rank PPT entangled states full rank partial transpose 2d-1 maximal completely entangled subspace partial transpose positive definite kernel low rank separable Hankel
m248  site:arxiv.org PPT rank "partial transpose" full rank "2d-1" mixed unitary maximally entangled basis low rank quantum channel positive partial transpose unital minimum Choi rank
m249  site:arxiv.org PPT entanglement breaking mixed unitary channels minimum Choi rank strictly positive partial transpose maximally entangled states convex combinations maximally entangled vectors random unitary
m250  site:arxiv.org random unitaries twirling swap positive semidefinite floor rank quantum channel low rank "partial transpose" antisymmetric Werner Holevo mixed unitary rank maximally entangled basis
m251  site:arxiv.org subspace maximally entangled basis dimension minimal unextendible rank one free kernel product vector unitary transitive space 2d-1 quantum unextendible channel kraus rank product subspace
m252  site:arxiv.org random unitary channel minimum number positivity improving Kraus 2d−1 strict positivity maps transitive subspaces unitaries Toeplitz operator spaces quantum channels
m253  site:arxiv.org swap operator positive definite convex combination local unitary orbit entanglement witness expectation all density matrices minimax average partial transpose Choi matrices hidden sign particle statistics
m254  site:arxiv.org SU2 spin coherent states symmetric subspace 2d-1 partial transpose full rank maximally entangled vector Dicke basis Hankel PPT states symmetric separable subspace rank
m255  site:arxiv.org random unitary averaging SWAP operator positivity projection onto antisymmetric subspace unitary 1-design qudit twirl minimal unitary number strict lower bound Werner channel qubit reflections
m256  minimum rank mixed unitary strictly positive partial transpose Choi matrix PPT quantum channels operator transitive unitary span 2d-1 low rank qudit hidden fermion exchange
m257  site:arxiv.org "Hong-Ou-Mandel" "Bell states" four polarization basis measurements change local measurement rotate one photon bunching probabilities coincidence singlet arbitrary mixed measurement decomposition complete analysis
m258  site:arxiv.org "SWAP" unitary basis "Hong-Ou-Mandel" arbitrary input state probability entanglement rotated swap partial transpose optimal witness single photon multiport unknown entangled states statistics test
m259  site:arxiv.org measure exchange phase photons bosonic geometric phase Hong Ou Mandel Entangled states Shchesnovich 2015 simulate fermions entanglement internal state indistinguishable bosons statistics test Mach Zehnder interferometer Tschernig
m260  site:arxiv.org 2026 "simulating" exchange statistics entangled bosons fermionic "boson" Shchesnovich internal state permutations hidden degrees particles effective statistics linear interferometer
m261  site:arxiv.org "HOM" "exchange statistics" twirling Haar averaged unitary two internal entangled photon pairs hidden distinguishability interference spin sign interference controlled shape distinguish bosons fermions particle identity experiment
m262  site:arxiv.org "spin statistics" tests "Hong-Ou-Mandel" intrinsic exchange symmetry internal entanglement indistinguishable fermions independent arm distinguish unknown source randomized polarization
m263  site:arxiv.org "strictly positive" "transitive" completely entangled subspace "2d" Kraus rank PPT full rank partial transpose separable low birank d^2 dxd 2d−1 dimension bipartite
m264  site:arxiv.org "partial transpose" "maximally entangled" 2d-1 separable state birank PPT minimal rank random unitaries low rank "Choi"
m265  "strictly positive" "transitive" quantum channels minimum Kraus rank 2d - 1 mixed unitary transitivity Davidson Marsallah quantum Wielandt inequality low rank construction
m266  site:arxiv.org "transitive" subspaces matrix spaces minimal dimension Toeplitz Davidson MacLean 2n-1 rank one free operator spaces 2008
m267  site:arxiv.org minimal rank element positive partial transpose state full rank birank "2d-1" d by d quantum positivity improving channel unitary matrices
m268  site:arxiv.org birank separable state rank 2d-1 d^2 symmetric tensors full rank partial transpose existence bimatrix maximally entangled dimension
m269  site:arxiv.org low rank strictly positive partial transpose Choi matrix set of maximally entangled states PPT unextendible unitary bases "PPT-definite" mixed state
m270  site:arxiv.org "PPT-definite" operator minimum rank NPT subspace strongly unextendible dimension 2d-1 unitaries maximally entangled states
m271  "PPT-definite" "maximally entangled" rank 2d-1 undistillable strongly unextendible PPT maximal mixed unitary
m272  site:arxiv.org "NPT subspaces" orthogonal complement unitaries maximally entangled states 2d-1 minimal states
m273  site:arxiv.org "maximal" "NPT subspace" dimension Johnston explicit construction sum antisymmetric Hankel maximally entangled subspace
m274  site:arxiv.org minimal randomizing unitaries PPT partial transpose approximate random unitary channel Kraus lower bound random matrix number of Weyl rank
m275  site:arxiv.org quantum channels minimal mixed unitary rank antisymmetric subspace transposed channel qubit Werner-Holevo positive partial transpose Choi rank
m276  site:arxiv.org positive definite partial transpose of projection onto span maximally entangled unitaries minimum quantum zero error channel transposition gap unitary twirl subspace positive definite
m277  site:arxiv.org "swap" "partial transpose" unitary operator twirl local convex hull swap flip unitary conjugates average qudit positive entanglement witness positivity HOM qubits
m278  minimum number of random local unitaries making SWAP operator positive definite maximally entangled states PPT-definite transitive subspaces PSD Kraus transpose dimension
m279  site:arxiv.org "strictly positive" mixed unitary channel "Kraus rank" minimal unitaries rank transitive non-commutative graph qudit error correcting strictly positive rank-one quantum channel
m280  site:arxiv.org NPT subspace maximal dimension maximally entangled basis orthogonal complement PPT defining operator Chen Johnston Bhat Hankel Toeplitz
m281  site:arxiv.org "PPT" "Hankel" matrix mixed unitary channel rank partial transpose orthogonal complement NPT subspaces rank 2d−1
m282  site:arxiv.org Toeplitz binomial minors total positivity partial transposition quantum channels maximally entangled states operator rank low rank mixture unitaries
m283  site:arxiv.org "maximally entangled" "PPT-definite" 2025 2026 LOCC indistinguishable state NPT minimum rank d upper bound projection complement dimension
m284  site:arxiv.org "PPT-definite" "maximally entangled" Li Wang Duan Yinan Theorem 5 minimum dimension complement unextendible maximally entangled basis 2025 2026
m285  site:arxiv.org mixed unitary PPT channels maximally entangled PPT-definite unextendible minimal dimension PPT distinguishability bipartite subspaces 2d-1 2026 subspace complement distillability rank problem
m286  site:arxiv.org "symmetrIc Werner-Holevo" "mixed-unitary" rank unitary orthogonal basis symmetric dimension full even odd Girard 2026 2024 minimal members
m287  site:arxiv.org "NPT" "maximally entangled states" maximal subspace negative partial transpose theorem span complement rank positive definite 2025 2026
m288  site:arxiv.org "positive partial transpose" full rank 2d-1 maximally entangled orthonormal unitary construction symmetric subspace low rank birank PPT states rank minimal examples
m289  site:arxiv.org "Hong-Ou-Mandel" "swap" 2026 state independent exchange symmetry local operations fixed state detection bosons fermions exchange sign finite tests
m290  site:arxiv.org Haar ensemble unitary designs "Hong-Ou-Mandel" Giovannetti statistics distinguish particles bosons fermions swap partial transpose HOM state independent counts average random polarization channel
m291  site:arxiv.org "Entanglement and statistics in Hong-Ou-Mandel interferometry" 2026 exchange sign random unitary internal coherent degrees of freedom tomography coincidences
m292  site:arxiv.org unitary orbit transitive space U(d) twirl low rank mixed unitary partial transpose positive definite maximal "PPT" spin Wigner matrix tridiagonal matrix Toeplitz Hankel cross mode
m293  site:arxiv.org "Werner-Holevo" unitary orthogonal symmetric basis odd dimension Girard mixed unitary rank channel 2025 2026
m294  "mixed-unitary" "PPT-definite" quantum channels full rank partial transpose maximally entangled state random-unitary number unextendible
m295  site:arxiv.org maximal dimension product free "Hankel" partial transpose "Bhat" Johnston symmetric 2d-1 2026 support Choi matrix random unitaries maximal entangled
m296  site:arxiv.org unextendible maximally entangled bases subspace "PPT-unextendible" unitary states maximal completely entangled subspace few number orthogonality maximally entangled vectors
m297  site:arxiv.org "classical simulation" nonlocal partial distinguishability anti-symmetric internal states fermionic bosonic statistics Hong-Ou-Mandel design hidden polarization twirl robust known dimension
m298  site:arxiv.org 2026 HOM interference "indistinguishability" unknown internal density matrix robust source randomized designs tomography swap test antisymmetry witness entanglement comparison identical particles simple method
m299  site:arxiv.org "separable" "2d−1" birank partial transpose maximal entangled subspace transpose positive definite maximally entangled basis
m300  site:arxiv.org "Pauli" "swap" relaxed design mixed unitary optimal twirling second moment Choi PPT eigenvalue lower bound quantum encryption approximate randomizing channel minimum number unitaries 1-design
m301  site:arxiv.org "Fermions" "Hong-Ou-Mandel" "entanglement" Giovannetti direct measurement exchange indistinguishability coincidence counts arbitrary entanglement extended controlled superposition local rotation
m302  mixed unitary random unitary subspace dimension minimal rank PPT-definite orthonormal symmetric unitary basis maximal NPT subspace orthogonal complement
~~~
