# 27Y · Can independent boundary clocks advance a protected relative phase?

28 December 2026 UTC · [Start d864714](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d8647147552fe4ebe4bcff0e563e32d688c418cc) · [Fixed array, labels and erasure metric](edges-proof.md) · [Research plan](../RESEARCH_PLAN.md)

## Originality screen

Small claim to test. For the four-level, three-output family of 27X, optimize the infinitesimal error of a prescribed nonconstant logical phase over *all* independent one-output Hamiltonians. At fixed optimal one-erasure entanglement fidelity can we give the exact lower envelope of this error, realize the optimizer, and distinguish a periodically correct gate from a running clock? Compare a joint two-output interaction. Keep the clock rates and erasure metric explicit.

* [Eastin and Knill, PRL (2009), Theorem 1 and the proof on p. 3](https://arxiv.org/pdf/0811.4262#page=3), [DOI](https://doi.org/10.1103/PhysRevLett.102.110502), already prove that the connected component of logical product gates acts trivially for finite local-error-detecting codes. [Ehara and Haruna, December 2026 preprint, Theorems 1–3 and Corollary 1](https://arxiv.org/pdf/2612.16341#page=3) give the necessary and sufficient condition in terms of detectable code-preserving sums and a total-angle bound for a diagonal gate. [Tan, 2026 preprint, Theorem 5.1](https://arxiv.org/pdf/2601.19677#page=14) classifies the exact three-qutrit case. Existence of a continuous symmetry and performance of a particular discrete gate are already well studied.
* [Hayden et al., PRX Quantum (2021)](https://doi.org/10.1103/PRXQuantum.2.010326) and [Faist et al., PRX (2020), Theorems 1–2, Eqs. (26)–(27), (34)–(35)](https://arxiv.org/pdf/1902.07714#page=8), [DOI](https://doi.org/10.1103/PhysRevX.10.041018), include the loss of subsystems, approximate charge conservation and the three-rotor extension of the qutrit scheme. Their general bounds involve charge range and error metrics. Unbounded rotor labels and normalizability matter. [Woods and Alhambra, Quantum (2020), Theorems 1–2](https://arxiv.org/pdf/1902.07725#page=5), [DOI](https://doi.org/10.22331/q-2020-03-23-245), supply clock systems. We give no additional register to the generator. A reference can be used to *test* it.
* **Closest quantitative comparator.** [Liu and Zhou, npj Quantum Information (2023), Eqs. (11)–(13), Theorems 3–4, Eqs. (23)–(24)](https://arxiv.org/pdf/2111.06355#page=7), [DOI](https://doi.org/10.1038/s41534-023-00788-4), distinguish local covariance violation by channel quantum Fisher information from charge error of a compression and bound the joint cost with error correction. See [long version, Proposition 1](https://arxiv.org/pdf/2111.06360#page=8) and [Dai, PRA (2023)](https://doi.org/10.1103/PhysRevA.108.012427). The proposed optimization uses the reference-state curvature and checks the corresponding worst-input quantity separately. Keep squared overlaps distinct from their square roots. This is a fixed-array optimization over physical generators and encodings. The broad conflict of requirements is known.
* [Elovenkova et al., 2026 preprint, Theorem 2](https://arxiv.org/pdf/2607.07607#page=11) give a flagged erasure estimate with a spin representation and cyclic symmetry. [Sheng, 2026 preprint, Theorems 1–2](https://arxiv.org/pdf/2608.04953#page=2) addresses diffusive dynamics. Compare [bounded reference frames (2022)](https://doi.org/10.1103/PhysRevResearch.4.023107) and [near-optimal covariant codes (2022)](https://doi.org/10.1103/PRXQuantum.3.020314). No scaling or universal optimality claim here.
* For the scalar optimizations count projection, characters, bounds on deviations at fixed variance and Hermite interpolation as standard. Compare [Wolkowicz and Styan, Bounds for Eigenvalues Using Traces](https://www.math.uwaterloo.ca/~hwolkowi/henry/reports/bndseigstrcs.pdf) and [Sakai and Iwata, preprint, Theorems 1–2](https://arxiv.org/abs/1605.00019). A reciprocal moment at zeros needs special treatment. The [erasure overlap](edges-proof.md#exact-reduced-channel) comes from an established recovery theorem.

Followed the exact theorem to approximate versions, recent classifications and clock implementations. Searched the model by physical name, representation, optimal tangent, erasures, weighted arrays and extremal moments. Primary open versions for central theorems, metadata or excerpts for some neighboring work. The search did not establish priority for any formula here.

## Frozen comparisons

Use the exact encoder of 27X. Choose logical $G(s)=(-1)^{s\bmod 2}$ in its encoded basis. This is a relative phase clock, with time read by superpositions. Include a separate control for a genuine four-slot translation in the original labels. Use dimensionless angle $\theta=\Omega t$ with $\Omega>0$ independently calibrated. Standard quantum prediction is matrix exponentiation followed by projection on the intended encoded state with a reference. Classical coherent amplitudes in the same basis followed by matched filtering give the same squared overlap. With a common global phase removed, score the quadratic coefficient of one minus the overlap probability at zero. Allow every finite Hermitian one-output generator in the sum. Compare exact compression, exact vector evolution, and a two-output coupling. Record spectral widths. No instrument takes part in generating the phase.

* Try a weighted projection formula for the optimal squared error $16/\sum_f(1/r_f)$ on positive weights and zero if a weight vanishes. Check its sharp relation to the one-erasure fidelity from 27X. If it fails for general Hermitian fields or known row phases retain the counterexample. Compare projected charge with leakage. Test symmetry, near-zero and equal weights, deformations with repeated coordinates, permutations and dimensions three and four.
* Independently solve the real least-squares problem with an entire Hermitian basis. Check the reference calculation, matrix exponentials and a direct row sum. Absolute tolerance $10^{-9}$ for ordinary weights, $10^{-7}$ for ill-conditioned checks. Include a deterministic simplex grid and separately check reduced angular steps. A candidate frontier must survive every point. Check a deliberately broken sign, varied phases and off-diagonal timing generators. No grid is an experimental sample.
* One primary comparison on uniform weights. Test a product rotation matching the logical phase at $\theta=\pi/2$ against a joint implementation of the same logical phase, at $\theta=\pi/4$. Also inspect the interval and the perturbed case $r=(1,5,5,5)/16$. A perfect terminal reading provides no evidence of continuous tracking by itself. Register return as one bit with independently calibrated efficiency 0.92 and symmetric flip probability 0.02 on registered trials. Count failures as zero. Allow systematic mean error 0.01 per arm. Use a one-sided Hoeffding test for joint minus product at size 0.01 and power 0.95. Other comparisons are diagnostics. A null at verified sensitivity concerns this controlled implementation. No new predictions of fundamental physics are assumed.

## Search queries

28 December 2026 UTC. Local identifiers.

~~~text
m3667  Eastin Knill additive generator bounded covariant quantum error correction erasure holography time translation clock physical generator exact
m3668  transversal gate covariant quantum code nonzero charge erasure bound finite group metrology quantum clocks reference frames holographic time evolution Faist Woods Alhambra Preskill
m3669  approximate Eastin Knill tradeoff tight continuous time noncovariance infinitesimal local covariance generator code leakage erasure coherent inaccuracy 2026 arxiv
m3670  "Eastin" "Knill" "clock" holography quantum error correction finite local Hamiltonian logical symmetry independent rotations tradeoff Harlow Ooguri
m3671  "quantum error correction" covariant physical logical Hamiltonian charge fluctuation conservation exact symmetry leakage expectation bounds trace distance distinguishability lost site
m3672  "approximate covariance" "error correction" symmetry absence global local covariance generator infinitesimal leakage variance charge conservation Liu Zhou
m3673  "local covariance" bound Fisher information quantum codes Hamiltonian variances code errors coherent gate infidelity logical conservation quantum Fisher
m3674  "group covariant" erasure quantum error correction quantum clock three qutrit code continuous rotations timing states exact phase leakage weighted tensors Eastin Knill
m3675  "approximate Eastin" optimal finite codes erasure 2026 bound covariance local error tight saturation nontrivial generator
m3676  "Eastin-Knill" holographic codes time evolution erasure boundary Hamiltonian Harlow covariant local generators short time logical gate
m3677  "Eastin-Knill" "minimum weight" interactions Hamiltonian boundary generator logical gate implementation 2-local cost preserving quantum code holographic transversal gate
m3678  "transversal" approximate quantum codes local rotations covariance erasure correction generator linear regression estimation norm projection optimal least squares physical operator compressed Hamiltonian
m3679  "local Hamiltonian" "logical" "leakage" code preservation geometric gates erasure nonlocal Hamiltonian locality operator error correction 3 qutrit code
m3680  "quantum clock" erasure non-transversal covariant code bounds phase space time evolution discrete local Hamiltonian holographic bulk quantum error clock cost
m3681  covariant approximate error correction distance in operator norm generator projection onto code logical covariance problem global infinitesimal covariance optimal symmetry violation rotations Hamiltonian QEC
m3682  "Eastin-Knill" almost covariance "local" nonconservation charge fluctuations approximate quantum gates optimal Hamiltonian generator variance
m3683  "continuous" error correcting clocks covariant codes approximate finite gates reference frame 2026 exact symmetry erasure generator
m3684  quantum erasure correctability variance clock Hamiltonian mean square best additive physical generator projection on logical generator holographic code transversal rotations distance three qutrit code
m3685  "harmonic mean" "covariance" approximate Eastin-Knill code clock transversal logical generators orthogonal array
m3686  "transversal" quantum clocks optimal reference fidelity "harmonic mean" phase covariance erasure clock generators finite quantum error correction code weighted
m3687  "harmonic mean" amplitude nonuniform deformed perfect tensor orthogonal array logical gate three shares erasure covariance charge leakage
m3688  "transversal gates" "orthogonal arrays" ququart qutrit four level logical phase continuous symmetries generator weighted tensors
m3689  "quantum secret sharing" "continuous symmetry" covariant codes 3 shares qutrit four-level code loss symmetric approximate QECC charge phase rate
m3690  orthogonal array 4,4 combinatorial codes weight deformed qutrit ququart imperfect tensor erasure correction continuous transversal covariance tradeoff local generator fidelity
m3691  "local covariance" "Choi" "average" error correction Frobenius norm logical approximate generators erasure transversal charge variance optimum Liu
m3692  "distance" optimal additive Hamiltonian logical generators Frobenius norm nearest transversal continuous covariance quantum error correction leakage tangent local unitary orbit stabilizer codes optimal infinitesimal
m3693  "symmetric" approximate Eastin Knill theorem "optimal" three registers covariant codes three bodies construction erasure correction nonuniform finite rotor
m3694  "local" generators logical charge dephasing induced leakage "transversal" covariant codes approximate Eastin Knill qutrit codes nonuniform weights syndrome
m3695  "linear regression" "transversal" quantum gates logical covariance optimal local Hamiltonian leakage minimize norm logical channel symmetry quantum codes
m3696  "quantum error correction" "clock" covariant noise generator minimization additive Hamiltonian gap transversal coherent control leakage optimal encoding ancilla 2026
m3697  "complementary" quantum erasure correction trade off covariance holographic perfect tensor nonuniform deformation charge local symmetry trade-off fidelity erasure
m3698  "sharp" inequalities between power means harmonic mean mean order 1/2 fixed arithmetic mean one variable extremal n variables
m3699  sharp extrema harmonic mean with fixed arithmetic mean and mean of square roots power mean three means one distinct coordinate n Gao
m3700  "harmonic mean" "power means" "extrema" fixed two means three means unequal weights one coefficient Rodin Cartwright Field variance
m3701  sharp inequalities entropies Renyi negative order -1 and order 1/2 probability vector fixed one norm maximum other Sakai Iwata
m3702  "bounds" "power means" sharp two moments given arithmetic and harmonic one variable n distinct values ratio Gao inequalities n numbers
m3703  "orthogonal arrays" covariant quantum error correction code local charges logical operations "Fisher" optimal charge generator lower bounds approximate Eastin Knill arxiv 2026
m3704  "transversal" symmetries "optimal" approximate covariance "average" tangent vector QEC residual Hamiltonian generator trace norm squared projection code non-conservation generator
m3705  "approximate" "error correction" holographic codes continuous symmetry "perfect tensors" charge local boundary Noether covariant deformed local generator weights
m3706  sharp "power sums" "fixed mean" variance extremal discrete moment sums third derivative one deviation Jensen inequalities 3-convex sample probability equal weights Samuelson bound
m3707  "Samuelson" "third derivative" sums discrete mean variance sharp bounds f(x) N Hermite interpolating polynomial extreme values inverses
m3708  "fixed mean and variance" equally weighted extremum 3 convex function upper bound Anderson Samuelson empirical distribution np numbers
m3709  "Samuelson inequality" "power means" extremum reciprocal moments given mean variance n elements
m3710  "reciprocal squares" sum "variance" given mean standard deviation extrema fixed power sums Hermite interpolation equal weights
m3711  tight bounds Shannon entropy Renyi entropy "negative orders" extremal distributions Sakai Iwata negative order norm monotonicity
m3712  "symmetric means" maxima fixing first two moments power sums inverse sum discrete n-vector 3-convex Jensen inequality Popoviciu higher order
m3713  "approximate symmetries and quantum error correction" fidelity local covariance violation optimal tradeoff Eastin Knill bound generator three shares local exact charge realization 2026
m3714  "covariance violation" "Choi" quantum error correction reference state process fidelity local gate generator approximate transversal average symmetry violation holography
m3715  "covariance" "transversal" "orthogonal arrays" approximate quantum error correction combinatorial orthogonal array codes AME GHZ three share U(1) analog logical unitary generation
m3716  "transversal" logical generator "leakage" conservation law perfect tensor Hamiltonian correction local continuous covariance optimal product unitary fidelity trace norm leakage quantum codes
m3717  "local charge" "transversal" additive clock saturation optimal covariance error erasure symmetric generator Fisher information covariance violation erasure channel 3-share code
m3718  "A sharp bound" "power sums" "arithmetic mean" harmonic mean Hermite interpolation n numbers convex third derivative Jensen Samuelson restrictions
m3719  "third derivative" "Samuelson" variance finite distribution bounds expected value Hermite interpolation convex stochastic orders measure support moment extrema Jensen
m3720  "Wolkowicz" "bounds" trace inverse eigenvalues third derivative tr(A) and tr(A^2) maximum function eigenvalues variance
m3721  "bounds" trace inverse maximum trace moment trace of inverse square given trace matrix square extremal eigenvalue Wolkowicz Styan lagrange multipliers
m3722  "extremal" "3-convex" expectations bounded support distributions first two moments Hermite interpolation continuous s-convex order Denuit upper bounds variance point
m3723  "Renyi" "negative orders" sharp probability vectors sum reciprocal weights power means generalized entropy pairs Sakai Iwata discrete
m3724  "perfect tensor" "ququart" transversal gate ququart code AME 4,4 approximate "symmetry" local rotation tensor weights
m3725  "continuous" approximate covariance "weighted" orthogonal arrays three ququart qudit error correcting codes diagonal transversal logical generators clock
m3726  "Eastin" four-qudit symmetric "local" additive transversal gates exact qutrit ququart logical charge harmonic mean
m3727  "clock" "Eastin-Knill" periodic finite subgroup product gates stroboscopic phase logical exact symmetry discrete charge boundary code
m3728  "transversal" approximate symmetry clock charge exact discrete subgroup Harlow physical reference gate code orthogonal array 4 4 2026
m3729  "quantum error correction meets continuous symmetries" journal liu zhou npj Quantum Information 2025 2026
m3730  "near-optimal" energy erasure local violation generators charge fluctuation local covariance infinitesimal orthogonal array metrology metrological code charge rate leakage projection
~~~
