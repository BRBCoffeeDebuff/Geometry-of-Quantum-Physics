# 26X · Can a finite angular check control every receiver size?

28 December 2026 UTC · [Source 3d4e0c4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3d4e0c47c7f9e219f02d321ef098ff7180049fcb) · [Why one latitude fails](majority-proof.md#no-bound-uniform-in-receiver-size)

**Question.** Keep one fixed quantum channel from a trusted qubit to an unknown odd number of spin halves, then measure the sign of their collective spin along the chosen input axis. Check both poles of each tested axis with equal probability. How far can the output depart from a transmitted spin half if the matched error is small? Can a fixed finite set of axes match the best uniform angular calibration without a size bound? This proposal needs additional preparations or tag bases.

## Priority screen

* [Gisin and Massar, PRL 79, 2153 (1997), Eqs. 2–3](https://arxiv.org/pdf/quant-ph/9705046) give the distribution of correctly aligned copies in a universal cloner. Its odd-majority success follows by summing those probabilities. [Chang et al., Theorem 2.3](https://arxiv.org/pdf/2105.00709#page=4), [journal article](https://doi.org/10.1142/S0129055X22500210), identify the extreme covariant spin channels. Since isotropic scoring permits rotation averaging, optimizing a fixed spin block under uniform directions is closely related to established results. We claim no priority for that benchmark.
* [Zhu and Zhang, Phys. Rev. A 101, 042316 (2020), Prop. 2 and Eq. 23](https://arxiv.org/pdf/1910.14032#page=3) use state 2-designs and rank-one ideal output checks in quantum gate verification. [Chen, Li and Zhu, Phys. Rev. A 107, 022616 (2023), Eqs. 58–63 and Theorem 3](https://arxiv.org/pdf/2206.15307#page=8) give optimal bond verification by spherical designs with strength tied to the total spin. This is the closest finite angular test. Our positive-majority projector contains half the weights and has no fixed polynomial degree as the output size increases. The aim is one finite rule that controls **all** higher spins even when it does not integrate each full score exactly.
* [Shabtai, J. Lie Theory 31 (2021), Theorems 1.1–1.2](https://arxiv.org/pdf/2008.00221#page=2) and [Lett. Math. Phys. (2021), Theorems 1.2 and 1.4](https://doi.org/10.1007/s11005-021-01448-4) establish nontrivial norm limits for pairs of spin projections. A coarse detector need not be uniformly close to commuting observables. We will avoid assuming a classical high-spin limit.
* The approximation technique is established. [Bustamante, Quesada and Martínez-Cruz, J. Approx. Theory 164, 791–802 (2012)](https://doi.org/10.1016/j.jat.2012.02.006) obtain best one-sided sign and step approximants by Hermite interpolation on Jacobi nodes. I checked the abstract. [*A differential version of the Chebyshev–Markov–Stieltjes inequalities*, §2](https://arxiv.org/pdf/1407.2467) covers moment representations. Our comparison needs a polynomial below a spin sign score whose **discrete, spin-dependent** moments yield a matrix inequality, without requiring an optimal scalar approximant.
* Searched backward and later work on covariant channels, cloning, rotation tests, state and gate verification, sign observables, quadrature and moment bounds. Some results available as abstracts or excerpts only. No exact match located for optimizing the finite calibration of unknown-size majority. No priority inference.

## Freeze before calculation

1. Use a maximally entangled source with trusted conjugate tag measurements, retaining both outcomes and independently selecting axes, or independently supply the corresponding pair of antipodal input qubits. Select axes independently of the channel and keep failures. Compare Haar directions, three Cartesian axes, six icosahedral axes and a positive exact quadrature built from Gauss heights and evenly spaced azimuths. A universal cloner and the input-independent control of 26W are conventional comparators. First derive a size-independent bound on probability outside the ideal spin-half identity sector of the joint source–receiver state. Separate that statement from the maximum probability error of an individual test.
2. Look for a tight upper limit valid for any directions, then a matching finite construction. Try low-order moment bounds and one-sided polynomial approximation to control all omitted spin sectors. Check low orders even if an earlier optimum is found. An exploratory search may select polynomial nodes or order. A theorem needs explicit reproducible nodes, exact finite calculations and an analytic or rational certificate for the infinite tail. Do not claim minimality among all designs from a failed lower-degree method.
3. Numerically diagonalize actual finite-setting verification operators on irreducible blocks independently of the bounds. Include spin 1/2, 3/2, 5/2, hold out 9/2, 15/2 and spins beyond the degree of the selected rule. Verify against continuous averaging where exact, a direct control channel and a deliberately incomplete arrangement. Use $10^{-10}$ tolerance for matrix identities. Record any low-rank or precision failure. The count of quadrature points is not a count of physical trials.
4. Preselect a simple detection target, 10% probability in a known higher-spin block mixed with the perfect transmission channel. Compare to the tight bound for the same weight. Retain raw signs for both stations. Simulate 20,000 independent launches per channel with seed 262400, use simultaneous 99% one-sided uncertainty for matched failures and an independently bounded 0.001 probability bias, and give a sufficient precision target. Explain why independent random signs, power or mode counts, unknown angular errors and adaptive channels do or do not invalidate the result. Separate any diagnostic marginal contrasts from the primary failure test.

## Exact searches

Web and scholarly queries on 28 December 2026 UTC.

~~~text
m2226  sign spin axis dichotomic measurement "quantum steering" spin j Pauli correlations 3 orthogonal settings entropic operator dimension
m2227  rigidity sign angular momentum measurements orthogonal axes positive projection spin qubit steering self testing correlations higher spin
m2228  "sgn" "spin" "Pauli" higher spin singlet Bell inequalities sign of spin polarization quantum reference frame three directions Jz Jx Jy
m2229  "majority" quantum qubit decoding universal quantum cloning majority fidelity N identical spin sign majority threshold qubit averaged
m2230  universal qubit to spin j covariant channels Bloch sphere spin stretching optimal fidelity direction amplification quantum information transmission
m2231  universal covariant quantum channels spin j input qubit output SU2 highest spin cloning classification complementary channels Clebsch Gordan
m2232  "quantum stretching" qubit to qudit average directional fidelity operation optimal cloning majority projector positive hemisphere
m2233  symmetric "majority vote" N clones universal quantum cloning qubit state majority success quantum decision optimal
m2234  collective spins rotation benchmarking qubit to spin transfer sign measurement verification dimension-independent fidelity average entanglement fidelity
m2235  positive spin signs anticommutator commutator semiclassical norm orthogonal angular momentum projections "spin"
m2236  "Signs of" angular momentum spin operators norm commutation quantum mechanical sign matrix noncommutativity semiclassical
m2237  "sign" "angular momentum" "spectral projections" noncommutation spin axis projections joint higher spin commutator norm semiclassical Toeplitz
m2238  "quantum" spin matrices positive spectral projections "commutator" spin j Jx Jz Szegő discrete Laplace
m2239  verification quantum channels tight average fidelity design 6 states mutually unbiased bases robustness no trusted output dimension self testing spin
m2240  verification fidelity higher-spin coherent states covariant measurement average angular rotations Clebsch-Gordan direction universal quantum cloning
m2241  finite measurement settings approximate optimal SU(2) twirl spin arbitrary dimension averaging spherical design dichotomic hemisphere qubit operator projectors
m2242  "spin" sign operators sums norms three perpendicular quantum angular momentum violations Bell test large spin limit coarse grained projection
m2243  verification of quantum gates and channels output leakage dimension robust state verification process fidelity tests Haar average Zhu
m2244  optimal extraction unitary channels spherical averaging quantum receiver spin qubits "direction" universal cloning collective votes state discrimination
m2245  "covariant" "quantum majority" quantum channel majority spin tomography collective quantum voting decision state amplification
m2246  "sign" spin positive spectral projections spin operators commutators quantum entanglement Pauli sign matrices Shabtai
m2247  "Commutators of spectral projections of spin operators" follow ups three operators angular momentum higher spin qubit first eigenvalues
m2248  "sign of spin" "Pauli" quantum spin measurement steering coarse grained spin quantum correlations finite sets measurement axes
m2249  "quantum majority vote" channel spin qubit SU(2) covariance majority projection reverse majority vote problem Dicke decomposition
m2250  irreducibly SU(2) covariant quantum channels classification extreme Clebsch Gordan Landau Streater qubit to spin
m2251  "spin" "spherical designs" verification pure quantum states higher spin angular momentum protocol spin coherent spherical design tomography finite moments
m2252  tetrahedron icosahedron optimal verification two qubits Pauli sphere designs Zhu entangled pure qubit states noise gap spherical designs weighted
m2253  "spin" "verification" "spherical designs" quantum many body AKLT verification bond operators optimal homogeneous test Clebsch Gordan
m2254  "spin coherent states" verification design highest spin projection optimal verification angular momentum heterogeneous gap spherical design
m2255  "icosahedron" "steering" sharp dichotomic sign Pauli self testing qubit singlet spherical design fidelity correlations
m2256  "sign" "Pauli" spin steering qubit coarse grained singlet dichotomic projections "spin-j" angular momentum verification
m2257  "self-testing" steering quantum channel qubit fidelity one-sided self-testing measurement axes 3 Pauli signs dimension independent robustness
m2258  "spectral gap" verification AKLT state isotropic spin direction measurements t-designs higher spin robustness calibration detectors
m2259  "rotationally invariant" qubit spin-j SU2 coupling entanglement fidelity total spin j+1/2 projector optimal
m2260  "covariant" "universal cloning" spin 1/2 to arbitrary spin Werner optimal fidelity N clones quantum channel SU(2) classification N to 1
m2261  spherical t-designs angular momentum spin states extremal verification efficiency finite point Markov moments Casimir highest spin quantum design
m2262  universal cloner qubit average gate fidelity qubit symmetric projection expectation optimal cloning output distribution number of correct clones
m2263  "quantum majority" "SU(2)" optimal quantum problem majority qubits mixed input symmetric
m2264  "Verification of quantum" "spin" angular momentum coherent states distributed tomography spherical design verification quantum channels icosahedron
m2265  robust qubit channel verification average input pure states spherical t design gate fidelity prepare and measure effective output dimension
m2266  quadrature Markov Stieltjes bounds cdf polynomial minorant heaviside step Legendre Christoffel function moment theorem Chebyshev
m2267  one-sided polynomial approximation sign function moments Gauss quadrature Markov Stieltjes polynomial minorant step function Jacobi
m2268  polynomial lower bound indicator function Chebyshev Markov Stieltjes inequalities extremal interpolation Gaussian quadrature moment problem
m2269  "finite" verification "AKLT" spherical design optimal spin bonds largest spectral gap Zhu icosahedron design verification spinor
m2270  icosahedron spherical design quadrature degree 7 9 11 Lebedev positive weights antipodal sphere polynomials exact t designs Delsarte
m2271  "quantum state verification" "spherical" designs finite number measurement axes spin-f singlet balanced rotations tests isotropic spherical harmonic single bond
m2272  "quantum" "sign" angular momentum spectral projection benchmark higher spin coarse graining Pauli operator sum signs anticommutation spin commutator
m2273  "Commutators of spectral projections" spin operators pair qubit uncertainty high spin antipodal projections convergence spectral gap
m2274  universal quantum cloner 1 N symmetric output probability distribution number of clones Gisin Massar Werner qubit projection
m2275  universal cloning fidelity verification spin stretching highest weight covariant channel sign operator homogeneous spin symmetric Clebsch Gordan
m2276  "optimal" one-sided approximation Heaviside polynomial Gauss-Jacobi Lobatto quadrature extremal polynomials Markov Stieltjes discrete Chebyshev
m2277  one-sided polynomial approximation sign function Gaussian quadrature classical Markov inequalities sphere threshold upper lower weight quadrature order
m2278  "finite measurement" "spin" majority sign quantum certification SU(2) channels dichotomic positive steering measurement direction verification higher spin
m2279  "entangled" "icosahedron" optimal measurement verification qubit singlet self test spherical design group twirling state steering directions
m2280  verification untrusted dimension steering singlet robust extractability average singlet fidelity linear witness three Pauli settings state extraction trusted side
m2281  "Heaviside" distribution polynomial approximation one-sided moment matching Gauss quadrature polynomial degree duality interpolating orthogonal polynomials
~~~

## Calibration extension and numerical plan

After finding the order-16 polynomial, check common axis drift separately from a mismatch between the reference and the analyzer. [Rosset et al., Phys. Rev. A 86, 062325 (2012), Definition 1](https://arxiv.org/pdf/1203.0911#page=2) set out the imprecise-axis problem for qubit measurements. Use the classical derivative inequality in [Totik, *Bernstein-type inequalities*, Eq. 1.1](https://publicatio.bibl.u-szeged.hu/3240/1/2150364.pdf#page=1) on the lower polynomial, since the actual majority operator can vary rapidly. Verify a common drift of up to 0.1° in fixed known directions numerically and derive a separate uniform bound. Check local marginals on a separate crossed pair of axes including both choices at both ends. Keep the primary family of two error counts unchanged. Keep this diagnostic distinct from a loophole-free causality test.

The rational certificate and the finite grid were chosen after numerical exploration of interpolation orders and a shift by half a spin spacing. Use 9 Gauss heights and 18 equally spaced azimuths, identifying antipodal axes. The finite proof will be a direct inequality certified for all spins. No statistical comparison for selecting polynomial nodes.

~~~text
m2282  "quantum verification" "imperfect measurements" quantum state verification noisy rotation angle measurement error robustness optimal two-qubit state certification
m2283  "approximate spherical designs" quantum systems moment operator errors approximate design norm spherical harmonics polynomial quadrature perturbation bound
m2284  Bernstein inequality trigonometric polynomials degree n derivative sup norm n times sup proof classical theorem
m2285  "parameter-shift" trigonometric polynomials Bernstein angular measurements errors quantum state verification rotation bounded frequency directional derivative
m2286  measurement misalignment robust measurements entanglement witnesses angular errors qubit axes Rosset strength independent calibration
m2287  "quantum state verification" calibration "AKLT" practical verification experimental measurement errors angles robustness spin
m2288  "gate verification" reference frame-independent experimental angular imperfections sign measurement fidelity independent calibration
m2289  self-testing extracted qubit diamond norm Choi trace distance gate error dimension qubit worst case entanglement fidelity inequality
m2290  "Robustness" "singlet" self-testing measurement misalignment verification gate trace distance Fuchs van de Graaf channel average fidelity all input states bound 2
m2291  spherical designs Gauss Legendre product rule equally spaced azimuth spherical harmonic exact quadrature sphere t-design weighted Gauss nodes
m2292  spherical t designs icosahedron symmetry finite quadrature Delsarte Goethals Seidel platonic solids spherical 5-design bound
m2293  "verification" "spherical" icosahedron sign operator unknown dimension dichotomic spin tests AKLT higher spin
m2294  "degree" "spherical designs" verification robustness spin t averaging finite twirling tests unknown dimension singlet steering
~~~
