# 36C · How reliable can one optical reference be?

29 December 2026 UTC · [Source a082156](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a0821566460c1bf51a09bd97ebda8067f96e68db)

[36B](device-proof.md) gave an unbounded ratio between the best change of a signal probability and the trace distance on a fixed reference. What replacement for a linear bound is sharp? For channels, let $\delta$ be half the trace-norm distance of their joint outputs on **one fixed probe**, and $D_E$ the largest such distance on any signal of mean occupation at most $E$ with any reference. Try the single common guarantee
$$
 D_E\le C (1+E)\delta^\theta,\qquad 0<\theta\le1,
$$
for all energies and channels. The chosen cost $1+E$ assigns unit weight to a vacuum trial and adds one per mean excitation. It is a decision criterion. Keep the simpler question of an exponent at a fixed $E>0$ separate. The sent half of the probe has mean budget $B>0$. Check one and several modes of one frequency, arbitrary mixed probes and no assumed Gaussian restriction on devices.

## Closest results

* [Caiaffa and Piani, PRA 97 (2018), preprint Theorem 1](https://arxiv.org/pdf/1703.09656#page=3) gives the exact channel discrimination power of a pure finite-dimensional probe by its smallest Schmidt probability. Least-supported directions already bound the worst case. The cost and the infinite-dimensional inverse problem are different here.
* [Shirokov, energy-constrained norms, Proposition 1 and §3](https://arxiv.org/pdf/1706.00361#page=5) connects faithful states, strong convergence and energy-constrained norms. [ArXiv 1802.05719, Lemma 3 and Remark 5](https://arxiv.org/pdf/1802.05719#page=7) uses truncation. [J. Phys. A, DOI 10.1088/1751-8121/aba469](https://doi.org/10.1088/1751-8121/aba469), [Lemma A11, Eq. A.6](https://arxiv.org/pdf/2003.08153#page=16), gives a linear weighted Choi bound for spectra satisfying its hypotheses. The inverse of one plus ordinary oscillator occupation is not summable. Keep their weighted estimate and [36B's](device-proof.md) elementary filter proof as prior.
* [Hadamard three-lines lemma, EPFL notes Lemma 1.1](https://www.epfl.ch/labs/pde/wp-content/uploads/2021/05/Lecture5.pdf) is the interpolation tool to try between a contraction estimate and a filtered output estimate. Screen included channel discrimination power, fixed-probe tomography, earlier faithful states, later energy-constrained bounds, minimax design, interpolation and bosonic channel learning. Some access limited to indexed excerpts and preprints. No priority conclusion.

## Comparisons fixed before derivation and computation

1. Try weights that fall as a power of one plus occupation. Optimize the common constant at fixed exponent and budget. Try to disprove the bound by a device acting only on one level, phase reversal, input entanglement, energy hidden in rare states, a probe with the correct histogram and no phase correlations, and many levels of equal energy. Check the endpoint at which finite mean fails. Distinguish fixed-source guarantees from tuning the source per comparison and from a finite sample claim.
2. Independently optimize finite blocks by linear programming and check the predicted constant for budgets .5 and 2, exponents .25, .4, .5 and held-out .31 in one and two modes. Refine cutoff separately from trials on generic channel pairs. Check generated isometries and entangled inputs, losses of phase and classical flags by explicit density matrices. Use deterministic seed 36291. Relative or absolute tolerance $10^{-8}$ on well-conditioned checks. Include deliberate endpoint and budget failures.
3. Primary finite proposal uses a source of budget .5, exponent .4 and single-mode occupation through 32. Move any higher tail to zero for implementation. Compare a channel raising a flag exactly at occupation eight to one never raising it, retaining every launch. Use the midpoint, adverse absolute .00001 per law and directional .01 risk. Also report the ordinary geometric source at the same budget, resolve feasibility under bias, and separate knowing a specific flag from certifying the full trace distance. Other examples exploratory.

## Search ledger

~~~text
n8576  energy-constrained diamond norm channel tomography trace norm distance Choi approximation weighted probe Hölder bound faithfulness stability infinite dimension Shirokov
n8577  optimal energy fixed probe quantum channel tomography faithful states trace norm scaling sensitivity mean photon number minimax power law inverse inequality
n8578  channel discrimination power faithful single state separable entangled diamond norm ratio Piani Caiaffa infinite dimensional energy constrained optical
n8579  complex interpolation Hadamard three lines weighted Choi energy constrained diamond norm trace norm estimates geometric means process channel bounds bosonic
n8580  "energy-constrained diamond" "Choi" Hölder continuity estimate trace distance learning bosonic channels probe state energy bound single faithful state
n8581  "energy-constrained diamond" "Choi" upper bound inverse bosonic energy cutoff finite energy faithful input probe tomography theory generalized
n8582  "channel discrimination power" infinite dimensional entangled correlation energy faithful tomography Choi minimax
n8583  "Refined diamond norm bounds" f-Choi lemma A11 arxiv cited infinite dimensional oscillator diamond distance modifications 2026
n8584  Hadamard three-line lemma finite strip maximum principle exact statement interpolation Riesz weighted Stein norms theorem
n8585  operator energy-constrained diamond norms Choi weights f-Jamiolkowski channel discrimination trace distance optimal fixed probe inequality Holder interpolation channels
n8586  "channel discrimination power" infinite dimensional ancilla discrimination energy channels faithful probes lower bound worst case Caiaffa Piani follow up
n8587  single probe tomography energy constraint diamond distance trace norm bosonic channel certification worst case Hölder interpolation finite energy
n8588  energy constrained channel discrimination power diamond norm faithful probe weighted minimax optimal Schmidt coefficients finite energy reference Hölder exponents bosonic channels measurement rare level
n8589  energy limited channel discrimination universal probes one shot fixed input channel distance Wigner trace norm energy constraints maximally entangled state infinite dimension Holder interpolation ancilla
n8590  "discrimination power" bipartite states quantum channels infinite dimensions energy constrained generalization Caiaffa Piani theorem 1
~~~
