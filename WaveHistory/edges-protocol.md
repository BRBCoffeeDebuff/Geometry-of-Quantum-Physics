# 27X · Which parts of a timing message survive one missing output?

28 December 2026 UTC · [Start 9701c93](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9701c9321104580b275a48f390e76bc6b6df5786) · [Holography plan](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question)

## Screen and claim

Fix a small graph with one logical leg and three accessible edges. Compare tensors on the **same array of basis strings**. Every pair must read a classical label perfectly. For a uniform logical input every single edge must have exactly the same maximally mixed state. Does this certify preservation of a coherent superposition by every pair? Try to classify which weights can change under these constraints and quantify phase recovery. Only the stated marginal checks are fixed. The result would concern an encoding, with no hypothesis of motion along graph edges.

* [Cleve, Gottesman and Lo (1999), Eq. (1)](https://arxiv.org/pdf/quant-ph/9901025#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.83.648) give the exact three-qutrit scheme. [Goyeneche et al. (2015), Eq. (11)](https://arxiv.org/pdf/1506.08857#page=5), [PRA](https://doi.org/10.1103/PhysRevA.92.032316) give the four-leg state with a reference and discuss minimal support and Latin squares. See also [Goyeneche and Życzkowski (2014)](https://doi.org/10.1103/PhysRevA.90.022316) for the orthogonal array construction. Equal weights, the qutrit encoding and the dimension count for orthogonal column contrasts are standard ingredients. [Recent structure results, three-qutrit example on p. 13](https://arxiv.org/pdf/2505.06659#page=13), [JMP](https://doi.org/10.1063/5.0280149), concern exactly correctable codes.
* [Pastawski et al. (2015), Definition 2](https://arxiv.org/pdf/1503.06237#page=7), [JHEP](https://doi.org/10.1007/JHEP06%282015%29149) require isometries across *every* balanced split for a perfect tensor. This is much stronger than uniform single edges. [Cao and Lackey (2021), Eq. (4.5)](https://arxiv.org/pdf/2010.05960#page=31) skew the encoding. [Hyperinvariant codes (2024), discussion below Fig. 4](https://arxiv.org/pdf/2304.02732#page=4), [Nature Communications](https://doi.org/10.1038/s41467-023-42743-z), already distinguish the reconstruction region with imperfect tensors. [Far from Perfect (2025), pp. 5–6, Fig. 3](https://arxiv.org/pdf/2407.11926#page=5), [Quantum](https://doi.org/10.22331/q-2025-08-08-1826), uses GHZ tensors that are uniform on single edges. These precedents already preclude attributing recovery solely to connectivity. [Bao, Furuya and March, 2026 preprint, Theorems 3.1 and 4.1](https://arxiv.org/abs/2607.16110) study combinatorial recovery in holographic geometries. We do not assume a gravitational dual.
* **Exact recovery optimization already available.** [Gregoratti and Werner, JMP (2004), Proposition 4, Eqs. (18)–(20)](https://arxiv.org/pdf/quant-ph/0403092#page=8), [DOI](https://doi.org/10.1063/1.1758320) maximize entanglement fidelity for a given Kraus decomposition with the result available. Check whether the surviving legs themselves supply the flag, with no access to the lost leg. Do not claim the bound as new.
* [Optical erasure correction, Nature Photonics (2010), Figs. 1–2](https://arxiv.org/pdf/1006.3941#page=2), [DOI](https://doi.org/10.1038/nphoton.2010.168), and [qutrit scrambling, PRX (2021), Fig. 1](https://arxiv.org/pdf/2003.03307#page=2) are different experimental platforms and protocols. No hardware claim here.

Searched backward to the qutrit example and equal-weight tensor construction, forward to imperfect tensors, erasure codes and newer preprints, and sideways to arrays, marginal data, corrected fidelity and interference. Used open versions and indexed abstracts. No guarantee of priority, comprehensive citation counts or access to all journal versions. The remaining comparison is fixed support, identical single-leg data on balanced inputs, all classical labels preserved by every pair, and the range of coherent recovery as the dimension changes.

## Before calculation

Use the four-column index-one strength-two array of order three and the analogous array of order four built with the four binary pairs and a cycle of their three nonzero elements. Require single-edge balance for the maximally mixed input. Try the unused fifth column at order four as a direction for changing weights. Try arbitrary known phases separately. Compare a prediction based on identical cuts and label readout with direct unitary encoding, partial trace and decoding. A classical mixture has no relative phase. Its propagation of basis labels must agree with both. Never treat the entropy of a single edge as the entropy of the pair with the reference.

* Determine the real dimension of allowed weights before positivity, then test the boundaries. Primary example at order four with one weight $3/4$ and three at $1/12$ versus uniform. Erase the third edge and illuminate the first two timing labels coherently with relative phase zero. Compare a balanced plus and minus analyzer after undoing known phases. Check other pairs of labels and erasures, quadrature, asymmetric weights, deterministic phases and a limiting single weight. Compare all label readouts, marginal density matrices, fidelity against a reference and loss of phase. Break the decoder by omitting the phase correction.
* Enumerate exactly where possible. Compare matrix evolution on the entire reference and outputs to scalar predictions. Reject any discrepancy above $10^{-10}$ in probabilities, spectra or fidelities. No grid point is a trial. A null on the predicted primary contrast challenges only the specified apparatus. Use a single simulated circuit comparison, nominal registered fraction 0.9, symmetric sign error 0.02 and neutral score for failed runs. Allow independent calibration uncertainty of 0.01 in each mean. One-sided Hoeffding size 0.01 and power target 0.95 with two independent groups. No postselection and no fitted parameters.
* If a graph alone fails, ask which observable of the missing output would certify the result. Count the operations and quantum assumptions. Do not interpret a classical slot address as an actual light path, an entanglement cut as a transit time or fidelity as a mechanism for selecting an individual outcome.

## Queries

28 December 2026 UTC. Local identifiers.

~~~text
m3607  holographic code three qutrit example imperfect tensor reconstruction classical versus quantum recovery erasure same network geometry perfect tensor Pastawski Almheiri
m3608  holographic codes imperfect tensors same entanglement spectra exact recovery quantum error correction deformed three qutrit noisy approximate invariant subsystem access
m3609  "quantum secret sharing" three qutrit weighted non-maximally entangled amplitudes shares recovery fidelity information leaked classical secret distinguish phase
m3610  "three qutrit" code erasure approximate secret sharing perturb weights non uniform exact fidelity holographic entanglement recovery
m3611  "quantum erasure" channel optimum entanglement fidelity generalized dephasing Kraus diagonal positive recovery measurement reversal optimal instrument available outcome
m3612  "optimal entanglement fidelity" diagonal positive Kraus environment assisted quantum correction Gregoratti Werner feedback
m3613  "quantum secret sharing" imperfect code fidelity partial recoverability same single share maximally mixed orthogonal array
m3614  "orthogonal arrays" minimal support AME(4,d) k uniform states nonuniform weights maximally mixed one party orthogonal Latin squares holographic codes
m3615  "orthogonal arrays" "non-uniform" weights quantum error correcting code k uniform marginal minimal support 4 qudits 1-uniform
m3616  orthogonal arrays subsquare weights strength 2 margins 1-dimensional orthogonal latin squares design main effects saturated linear orthogonal arrays q=3 strength 2
m3617  "secret sharing" "orthogonal Latin squares" classical quantum correspondence recovery amplitudes one time pad shares 3
m3618  arxiv approximate holographic error correction tensor networks perturbation same graph distillation recoverability quantum geometry logical information operator algebra
m3619  "three qutrit code" holography imperfect tensor deformed imperfect tensors approximate quantum error correction erasure noise
m3620  "entanglement fidelity" "optimal" recover channel conditional Kraus operators positive diagonal polar decomposition Gregoratti Werner Reimpell Werner
m3621  "quantum eraser" classical path distinguishability visibility tradeoff guessing probability optimal recover coherent multidimensional erasure Hellinger
m3622  "orthogonal arrays" "three qutrit" code weighted secret sharers local indistinguishable distribution coherent phase 2026
m3623  "approximate quantum secret sharing" leaky quantum secret sharing weighted share encoded partial information qutrit imperfect
m3624  "quantum ramp" code entanglement fidelity same subsystem entropy vs reconstructability information dealer reference quantum secret sharing threshold
m3625  "holographic" code complementary recovery minimum cut condition local entropy perfect tensor perturb no perfect recovery isometry Flammia
m3626  "holographic" recovery distinguish classical quantum information imperfect holographic tensor network minimal cut changed bond weights holographic QECC gauge
m3627  "one-uniform" "Latin squares" states A(4,3) AME weighted nonuniform amplitudes one uniform support
m3628  "secret sharing" quantum error correction approximate quantum codes dephasing phases share entropy maximally mixed basis classical code deterministic pair weighted coding
m3629  "Singleton bound" quantum orthogonal arrays exact probabilities linear MDS code strength one uniform projection nonuniform classic
m3630  "multipath" "coherence" entanglement fidelity wave particle duality conditional environment assisted correction coherence l1 distinguishability states optimal multi slit
m3631  "holographic" quantum code "three-qutrit" "classical" logical sector center erasure algebra recoverable distinguishability timing phase
m3632  "three qutrit" weights deformed tensor recoverability code approximate quantum error correction entanglement wedge perturbation Pauli error
m3633  "holographic" approximate QEC skewed code Cao Lackey three qutrit state dependent recovery examples
m3634  quantum secret sharing same entropies impossible reconstruct classical label versus coherent copy two of three qutrit threshold erased secret fidelity nonperfect quantum masking
m3635  "parallelogram" "secret sharing" Aharonov reconstruction phase superposition classical random code private quantum channel correct erasures mixed secret perfect encoding
m3636  "approximate" quantum secret sharing optimal entanglement fidelity overlap coefficients Hellinger classical coherent channel erasures orthogonal array MDS d 4
m3637  "approximate" "erasure" "3-qutrit" same geometry measured area perturb quantum code secret sharing tensor operator reconstruction tensor deformation skewed
m3638  "inexact" "three qutrit" holographic code reconstruction approximate quantum error erasure imperfect fidelity entanglement
m3639  "weighted" "orthogonal array" 1-uniform two uniform strength irredundant quantum local maxima entanglement four qudits code maximal cut erasure channel
m3640  "absolutely maximally entangled" "one-uniform" weighted orthogonal arrays four ququarts nonuniform weights deformations reduced density matrix local marginals
m3641  "perfect tensor" deformation "1-uniform" approximate tensor weighted four qutrits maximally mixed one-site same entropy complementary recovery holographic
m3642  AME minimal support deformations "local" marginals 1-uniform perturbation Latin square "4-qudit" ranks erasure distribution
m3643  "least squares" orthogonal array "saturated" contrasts strength 2 Plackett Burman Rao bound strength 2 theorem contrast basis orthogonal
m3644  "orthogonal arrays" "Rao bound" strength two Delsarte contrasts columns span rank strength 2 inequalities proof chi square distributions non-uniform
m3645  "quantum error correction" "non-uniform" weights minimal support classical code orthogonal array imperfect AME quantum secret sharing exact recovery erasure fidelity
m3646  "tensor networks" "perfect tensors" perturbation correctability factorization single site maximally mixed exact recovery erasure reduced density matrices qutrit deformation
m3647  "entanglement fidelity" erasure ququart holographic error correction deformed tensor greedy reconstruction single site entropy geometry versus tensor code subspace classical
m3648  "environment-assisted" "optimal" square root measurement channel entanglement fidelity trace norm weak measurement recover phase diagonal Kraus Schur channel perfect correction
m3649  "orthogonal arrays" "1-uniform" "2-uniform" four qutrits irredundant equal probability constraints complex phases quantum states 4 ququarts
m3650  "multipath" interferometer observed which path environment "fringe visibility" fidelity "Bhattacharyya" coherence correctability loss of single share
m3651  ququart quantum photonic erasure correction four dimensions path entangled photon experiment code qutrit erasures Gao photonic implementation
m3652  "Far from Perfect" holographic quantum error correction 1826 arxiv GHZ code reduced matrices
m3653  "correction" "ququart" "orthogonal arrays" AME 4,4 tensor networks phase deformations isometric tensor partial trace 4,3 4,4
m3654  "1-uniform" "four ququarts" state orthogonal Latin squares probability weights 4x4 entanglement MDS quantum
m3655  "saturated" orthogonal array strength two basis orthogonal projections factors indicator matrix full rank theorem linear algebra complex Hadamard proof Plackett Burman
m3656  "three" "qutrits" quantum erasure correction experiment photon time-bin quantum secret sharing erasure noise optics qutrit 2026
m3657  "1712" holographic codes "minimum cut" weighted perfect tensors deformation erasure witnesses 2026 "GHZ" classical copy
m3658  "approximate quantum error correction" transition between perfect tensor GHZ tensor restoring coherence visibility recovery quantitative deformation maximal single legs discrete holography
m3659  "ququart" "Latin squares" mutually orthogonal "4" secret sharing imperfect four-party one uniform equal phase marginals weighted tensor coefficients
~~~

## Additional diagnostic fixed before simulation

Ask about every reduced spectrum of the four-leg pure state formed with a maximally entangled reference. Test two reorderings of $(.4,.4,.1,.1)$ at fixed physical labels. Compare the correctable pair of timing labels as well as the best full-space fidelity. Permuting a local coordinate is already a reason for such spectra to agree. This test concerns a **named** pair whose clock assignment is independently fixed. No claim of inequivalence under unconstrained relabeling, no change to the primary contrast and no new statistical test.

[Bény, Kempf and Kribs, PRL (2007), Theorem 2, Eq. (5)](https://arxiv.org/pdf/quant-ph/0608071#page=2) give the commutant test for the recoverable algebra. Compare [Harlow, Theorems 3.1 and 5.1](https://arxiv.org/pdf/1607.03901#page=22) on operator reconstruction and entropy relations across code states. The spectra here are for *one* input with its reference. The full text of [this 2026 work on state-dependent geometries](https://doi.org/10.1007/JHEP11%282026%29102) was unavailable through the PDF reader. No priority inference from that search.

Supplementary search, 28 December 2026 UTC.

~~~text
m3660  "entropy vector" holographic codes "same" entropies "recoverable" subalgebra operator reconstruction which model classical observables distinguish erasure identical cut spectra
m3661  "entanglement spectra" "same" holographic codes erasure protection logical operators distinguished fixed algebra isospectral subregions
m3662  "entropy vector" quantum code "same" subsystem entropies entanglement spectra inequivalent stabilizer code distinguish operators basis marginal recovery
m3663  "same entanglement spectra" "all" quantum multipartite subsystems does not determine state locally unitary equivalent marginal problem qutrit
m3664  "entanglement spectra" reconstruction holographic codes same local transformations logical operators entropies fixed basis recovery algebra state dependent
m3665  "orthogonal arrays" "entanglement spectra" full reductions same all states pair phase recovery distinguish exact quantum error classical information mixed input
m3666  "operator algebra" correctable code commutant complementary fixed point recovery diagonal distinguishable classical logical observables Koashi Imoto erasure Theorem Bény Kempf Kribs
~~~
