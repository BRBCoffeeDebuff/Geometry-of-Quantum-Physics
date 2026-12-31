# 26W · Can one fixed quantum device hide an extra direction?

28 December 2026 UTC · [Source 978ebd0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/978ebd0dbab209993b66e998ae5fc5659d8836e7) · [Counterexample with two preparations](verify.md) · [Arbitrary tables](axes.md)

**Claim to screen.** Give the right half of 26T's source to one fixed quantum channel. It outputs an odd finite number of spin halves. Apply the same chosen rotation to every spin and take the sign of total magnetization. Can the same channel give a certain correct majority for each of the four matched tags and still carry a preferred azimuth? First try three spins. Then allow arbitrary odd size, nonsymmetric states, arbitrary ancillary systems and correlations, requiring a trace-preserving channel independent of both controls. This is a consistency problem *within* quantum theory. It cannot establish the Born rule from a theory without probabilities.

## Prior and neighboring work

* [Chefles, Jozsa and Winter, Int. J. Quantum Inf. 2 (2004), Theorems 2–3](https://arxiv.org/pdf/quant-ph/0307227#page=6), [DOI](https://doi.org/10.1142/S0219749904000031), characterize deterministic and heralded transformations between families of pure states via Gram matrices. The targets here are entire subspaces and may be mixed. [D'Ariano and Macchiavello, Phys. Rev. A 67, 042306 (2003), Eqs. 23–25](https://arxiv.org/pdf/quant-ph/0301175#page=3) decompose phase-covariant cloning maps by input–output weight shift. [Fiurášek, Phys. Rev. A 70, 032308 (2004), Eq. 7](https://arxiv.org/pdf/quant-ph/0403165#page=2) retains the average success probability in probabilistic transformations. Here the score is exact support, only four phases are required and covariance of the channel is **not** a premise.
* [Mohseni et al., npj Quantum Inf. (2021), Eq. 6](https://arxiv.org/pdf/1909.09947#page=3), [DOI](https://doi.org/10.1038/s41534-021-00405-2), use a sign of magnetization for majority encoding. [Fortunato et al., Eq. 32 and nearby text](https://arxiv.org/pdf/quant-ph/0210057#page=10) give the sector and singlet constructions used in [26U](verify-proof.md). [Aulbach's 2011 thesis, Eq. 1.25](https://arxiv.org/pdf/1110.5200#page=36) gives the symmetric spin polynomial representation. These standard facts motivate testing ranks within each total spin sector. We can prove the polynomial support formula by multiplying spinors.
* [*On the edge of the set of no-signaling assemblages*, Phys. Rev. A 103, 052434 (2021), Lemmas 5 and 7](https://arxiv.org/pdf/2008.12325#page=3) use supports of positive operators to study when a local hidden-state component can be subtracted. Our question fixes a two-dimensional source and varies its output channel. [26T](steering-protocol.md) and [26U](verify-protocol.md) record the distinct assumptions of self-testing, steering and ordinary state verification.
* Searched steering supports, phase-covariant and probabilistic maps, collective-spin majority codes, symmetric powers, angular response and source calibration. I checked backward and later references in these families. Some abstracts and indexed extracts only. I did not find the exact support problem for four tagged latitudes with odd sign readout in the sources checked. No priority claim.

## Freeze before proof and computation

1. Use the 26S height $h_*=0.485635\ldots$ first. Identify the entire zero-error channel class if possible. Compare against one delivered spin and singlet pairs. The ordinary quantum rule determines the source tags and joint measurement law. Match all four with zero error, no auxiliary outcome selection, common exact rotations, any fixed trace-preserving channel. Check both marginals including all failures. This is a stronger model than the arbitrary no-signalling tables. Do not assume the answer for an individual tag.
2. Use the cyclic phase symmetry of the four input constraints on **linear maps**, then test trace preservation separately. Screen other sectors even if three spins work. Check $h=0$ and the product endpoint $h=1$ and display a broken control by relaxing one premise. Distinguish finite size from uniformity in size. For three spins seek an explicit error bound from a spectral gap and compare a small coherent calibration error. If higher-spin zero-error linear maps fail normalization, try changing the source or retaining the failure flag of a filter.
3. Compute support kernels independently by raw matrices. Check the full eight-dimensional three-spin output and direct symmetric Dicke rotations at small sizes, then spin matrices in irreducible sectors of sizes 1, 3, 5, 7, 9, 11 and 13. Hold out height 0.71 and the equal-input height zero. Keep roundoff, singular-value thresholds and verification leakage separate. Compare explicit residuals to $10^{-10}$ and retain near-rank failures. Verify the effect of a trace condition independently of a support calculation. No simulation establishes all sizes.
4. For a surviving alternative at height zero or with altered source, compare two analyzers at a fixed 60° Bloch angle from the first positive tag, one in the equator and one tilted toward the polar direction. Use an unconditional joint event first, retaining both tag signs, checking each marginal. Use 20,000 independent launches per setting, seed 262300, a 99% familywise interval and 0.001 absolute bias per cell. Report the effect even if zero. Controls and exploratory angles do not constitute additional detection claims. Explicitly compare to the ordinary quantum calculation for the same device.

## Search log

Web and scholarly queries on 28 December 2026 UTC.

~~~text
m2181  "quantum steering" "positive" spin 3/2 sign coarse grained spin measurements higher spin conditional support subspaces maximizing EPR steering
m2182  "subspace" "EPR steering" pure entangled states two assemblages intersection projective verification assemblages support constraints no signaling
m2183  "quantum steering" perfect correlations dichotomic higher spin outcomes self testing spin sign operator 3/2 qubit
m2184  "majority" "quantum cloning" three copies qubit state majority voting orthogonal encoded subspace universal phase covariant cloning
m2185  "quantum error correction" V maps pass subspace spin coherent projective states 3 qubits majority vote rotation covariant codes Eastin Knill
m2186  "SU(2)" spin 3/2 spin coherent representation Majorana qubit subspace plane four double roots pencils binary cubics
m2187  "Wronski map" degree 3 rational functions prescribed critical points four complex circle square binary cubics
m2188  binary cubic pencil four singular members double roots Wronskian degree 3 equianharmonic cross ratio Schubert
m2189  "spin-3/2" qubit subspaces Majorana stellar representation anticoherent subspaces spin algebra symmetry
m2190  rotation covariant measurements majority sign qubit squashing symmetry spin coherent triple copies violation qubit encoding states
m2191  "perfect" "steering" "higher spin" assemblages conditional pure states joint projectors sign ensemble two quantum measurements
m2192  "quantum state transformation" pure states specified subspaces isometry Gram matrix criteria semidefinite quantum channels state transformation Chefles
m2193  quantum channel maps four qubit states to states supported in subspaces phase covariant interpolation isometry Bloch sphere constraints pure states
m2194  "source" "azimuthal" rotation symmetry analyzer misalignment angular calibration errors quantum measurement tomography Bloch sphere state-dependent statistics
m2195  unitary control unknown wave plate settings nonlinearity angle calibration misalignment qubit tomography SPAM errors rotation estimation axis-dependent response
m2196  "Majorana" spin "quantum channels" "subspaces" coherent state polynomial discriminant rotational covariance qubit 3/2 embedding code
m2197  collective majority decoding N qubit spin coherent "majority" symmetric subspace sign spin encoding latitude quantum operations perfect match
m2198  covariant isometric encoding four qubit states prescribed positive spin projection sign majority subspace rotation angle twirling phase covariant cloning odd symmetric
m2199  "phase covariant cloning" "majority" qubit phase-covariant quantum cloning states latitude mirror output correct majority fidelity global
m2200  probabilistic state transformation subset of qubit states phase covariant exact prescribed supports "linear" completely positive constraint
m2201  "quantum state transformation" target subspaces Kraus operators pure input states interpolation support noncommutative bipartite graphs quantum channels allowed support
m2202  Kraus operator subspaces existence of quantum channel completely positive trace preserving supported Choi subspace operator space rank noncommutative bipartite graphs
m2203  quantum operation existence with restricted Kraus space channel extends subspace quantum bipartite graph operator system Duan
m2204  "Majorana representation" "Dicke" projection onto m sign coherent polynomial zeros multiplicity rotated symmetric qubits positive spin half
m2205  "symmetric states" "Krawtchouk" rotation matrix coefficients Wigner d spin coherent orthogonal polynomial recurrence su2 matrix
m2206  "spin" "minority" encoding error correcting codes symmetric states Krawtchouk phase covariant quantum majority POVM
m2207  "majority vote" "Dicke" collective quantum spin sign threshold receivers odd N spin multiplicity coherent rank states
m2208  "spin" sign J_z isotropic constraints rotated "positive eigenspace" discrete rotational group code subspace quantum error correction
m2209  "phase covariant" "probabilistic transformation" latitude equatorial qubits qudit nonlinear cloner multiple approximate copies fidelity collective test
m2210  covariant quantum encoding phase-covariant qubit to symmetric states odd copies qubit clock deterministic versus probabilistic D'Ariano Macchiavello
m2211  discrete "four states" phase covariant cloning optimal fidelity cyclic covariance quantum qubit equator four group coherent
m2212  quantum channel semidefinite program uncertainty self testing code subspace score spectral gap robust self-testing isometry
m2213  "spin" probabilities sign operator "phase covariant" arbitrary collective spin measure angular momentum positive projectors
m2214  "covariant" approximate coding no-go finite discrete symmetry angular momentum charge conservation quantum reference frames
m2215  SU(2) Wigner d matrix transform Krawtchouk polynomials spin-j probabilities formula rotation elements discrete orthogonal polynomials
~~~

## Size control before numerical work

Can an input-independent polarized ensemble defeat a size-independent approximate claim? Check the matched error and compare opposite analyzer directions that have the same cosine with a selected tag. This control exploits coarse collective spin readout as in [Kofler and Brukner, PRL 101, 090403 (2008), p. 2, coherent states and grouped eigenvalues](https://arxiv.org/pdf/0706.0668#page=2). Use [Hoeffding (1963), Theorem 2](https://doi.org/10.1080/01621459.1963.10500830) as a conservative comparator to exact binomial tails. Check odd sizes 1 to 201, reveal the raw vote frequencies and keep the cost in spins visible. The concentration mechanism is standard. The question concerns its consequences for the four-tag calibration. This is an analytic and numerical negative control without an additional sampled detection claim.

~~~text
m2216  spin coherent majority probability binomial tail halfspace angular momentum hemisphere spin sign large j classical probability upper bound
m2217  classical limit sign of spin coherent state coarse grained measurements Kofler Brukner majority spin positive probability binomial
m2218  "spin coherent" "majority vote" qubit measurements law of large numbers sign of collective magnetization binomial transition sharp threshold rotation
m2219  verification with coarse-graining collective spin measurement large spin state discrimination same hemisphere no information angular momentum
m2220  "spin coherent state" binomial distribution sign spin probability hemisphere angular rotations binomial tail formula
m2221  "qubit" "sign" coarse graining spin Wigner function classical limit binomial spin coherent state probability measurements
m2222  Hoeffding 1963 Theorem 2 sums of bounded random variables pdf bound binomial tails Chernoff
m2223  quantum state transfer channel certification output constant high success all tests robust self testing dimension dependent coarse measurements spin majority
m2224  coherent spin states sign of spin threshold classical limit Tsirelson precession score polarization sign expectation tail
m2225  "polarization" "collective spins" "binomial" pointer measurement directions qubit large N sharp threshold
~~~
