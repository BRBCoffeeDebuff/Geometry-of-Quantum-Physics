# 29Y · Best return allowed by the energy interval alone

28 December 2026 UTC · [Source 47ac65b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/47ac65b48b89528db00e8bf2832378f7140f6391) · [Histogram problem](translate-proof.md)

## Comparison

Keep the two-frequency signal, strict energy conservation and a known upper bound W on the width of the final apparatus energy support. Fix f, the mean frequency-change probability. Minimize e, the mean probability of the wrong temporal sign. Vary the reference spectrum, degeneracy, state and interaction. No conclusive time report required. This is a best-case test for the unread wave before requiring a memory. Prioritize a formula depending on the number of gaps, including fractional widths. Check whether each additional gap helps, and whether a single optimal battery state works at every f.

* [Karasawa and Ozawa, PRA 2007](https://doi.org/10.1103/PhysRevA.75.032324), [Eqs. (24)–(27) and §VI](https://arxiv.org/abs/0705.1880), give the even and odd results for a classically complete NOT operation using a pure N-qubit ancilla and worst-input error. The value at f = 1 is a regression target. [Castellano et al., manuscript](https://arxiv.org/abs/2506.11855), Eq. (4) and App. C, study reversible qubit gates under battery assistance. See also [their entropic coherence analysis](https://arxiv.org/abs/2509.01515). A partial frequency-change probability need not specify a unitary target, a Choi fidelity or complete gate accuracy.
* [Navascués and Popescu, PRL 2014](https://doi.org/10.1103/PhysRevLett.112.140502), [§5.1, Eqs. (32)–(34), Apps. B and E](https://arxiv.org/abs/1211.2101), reduce the energy-restricted POVM problem to chains, semidefinite optimization and sine profiles. [Lostaglio et al., PRX 2015](https://doi.org/10.1103/PhysRevX.5.021001), [§II.B](https://arxiv.org/abs/1410.4572), treat coherence modes. [29X §3](translate-proof.md) gives exact attainability for fixed transition histograms. The unknown here is how to allocate both transitions and unshifted amplitudes across energies, with the same initial reference on each input.
* [MOSEK Modeling Cookbook §8](https://docs.mosek.com/modeling-cookbook/duality.html) covers conic duality. The geometric mean inequality, tridiagonal recurrences and sine eigenvectors are standard. Check that a certificate for a path with endpoints handles the extra unpaired transitions when the number of gaps is odd.

Searched constrained operations, finite references, gates, partial NOT, measurement tradeoffs, covariant channels, later battery results, conic programs and tridiagonal recurrences. The [preceding search](translate-protocol.md) includes the additive conservation and apparatus disturbance literature. Some results were available through indexes or preprints only. No priority claim for a solution of the remaining scalar tradeoff.

## Before testing

1. Compare the previous width relaxation, an exact constrained energy flow calculation and the controlled quantum or classical wave result $e=0$ with external phase control. State the support convention. Check endpoints, a nonintegral width, few levels, parity and the limit of many gaps. A feasible conserving unitary with lower e defeats a proposed universal bound. A formal dual alone needs a proof of attainment.
2. Train on gap counts 1, 2, 3, 4, 8, 16 with 5, 7, 12 and 17 held out. Test f in 0, .01, .1, .25, .4, .5, .6, .8, .95, 1 when feasible and extra continuous draws. Refine a scalar minimization separately. Require $10^{-8}$ agreement with directly propagated optimal columns, and $10^{-6}$ against a separate cone program on the original probability variables. Retain solver warnings, failed variants and cases of numerical cancellation. Compare with the fixed profile of 29X. Try a reference with all relative phases erased.
3. Reuse the predeclared .8/.2 randomized score of [29X](translate.md) for the same two-gap support limit and ideal comparison. Recalculate a sufficient independent binomial size at 1% size and 95% design power for .002 adverse bias each way. This is an updated alternative design for fresh data, not a second test on the same observations. Separate actual frequency exchange, information and the amount of action transferred.

## Search ledger

~~~text
m5114  Wigner Araki Yanase sharp spin half disturbance repeatability optimum fixed error probabilities degenerate battery finite size spin ladder nondemolition measurement reference frames 2026
m5115  finite dimensional constrained quantum coherence transfer exact region channels energy conservation qubit battery finite ladder tradeoff bit flip Z dephasing approximate partial exchange probability optimal coherence efficiency error quantum reference frame
m5116  energy-conserving qubit incoherent channel optimum preservation X coherence fixed population transfer battery energy distribution finite ladder Kraus weights swap probability gate infidelity Ozawa 2026
m5117  unitary spin flip finite reference frame exact minimum noise bit flip probability lower bound average x coherence conserving NOT Gate Karasawa battery-assisted qubit gates 2026
m5118  arbitrary energy conserving qubit channel exact finite battery optimization coherence population transfer Kraus fidelity sector filtration Chiribella Yang phase covariant generalized incoherent qubit operations converter coherence mode
m5119  Navascues Popescu how energy conservation limits our measurements full quantum operations exact energy ladder optimising over battery semidefinite program conditional disturbance post measurement state 2026
m5120  qubit time reference limited optimal probabilistic quantum NOT gate Hellinger fidelity partial bit flip finite battery finite clock measurement WAY unambiguous exact accuracy and disturbance channel
m5121  discrete Laplacian shift battery optimal phase state finite energy preserving probability of energy transition time delay state nondestructive dual optimization semidefinite qubit average partial swap fidelity
m5122  finite clock accuracy spin qubit conditional energy change finite battery qubit rotation symmetric optimal reference error spin oscillator fidelity conditional gate Choi analytical 2025 2026
m5123  limitations on quantum operations from energy conservation exact tradeoff off diagonal transfer work cost quantum channels battery qubit measurement repeating fidelity input populations preparation ensembles
m5124  reference frames resource theory asymmetry rotation coherence mode conversion energy optimal bound qubit channels partial dephasing gate time-energy work numerical semidefinite method
m5125  gate fidelity optimal controlled unitary rotation average error approximate conservation law eigenvalue width qubit battery qubit partial NOT non-power bit flip probability
m5126  duality geometric mean cone tridiagonal matrix optimal path chain continued fraction recurrence Chebyshev phase estimation covariant reference frame qubit sine finite chain
m5127  conservative NOT gate implementation Ozawa Karasawa exact optimal partial bit flip sharp tradeoff gate fidelity conservation of angular momentum n qubits eigenvalue parity followup reference frame battery 2026
m5128  qubit battery channel discrimination attainable coherence tradeoff energy preserving V gate tunable error 2026 "Exact requirements for battery-assisted qubit gates" citations
m5129  error disturbance pair energy conservation qubit detector optimal under conservation law XX fidelity constraint attainable region Zano Wigner optimal post measurement error probability spin reference
m5130  finite quantum reference frame optimal approximate measurement energy-degenerate sector quantum instrument fidelity two point number shift asymmetric resource maximal overlap phase qubit X population crossover
m5131  tridiagonal Toeplitz matrix perturbed corners Robin boundary characteristic polynomial Chebyshev recurrence cotangent eigenvalues finite Jacobi constrained norm path graph endpoints potential minimax overlap
m5132  quantum phase reference optimal state tradeoff discrimination qubit spin angular momentum two-level measurement coherence fidelity variance finite reference frame preserving system second harmonic sine state phase points
m5133  geometric mean cone rotated quadratic cone duality SDP strong Slater convex optimization geometric mean inequality constraints dual MOSEK Boyd geometric mean theorem
m5134  conservative quantum implementation qubit Pauli channels X gate apparatus width ladder phase sensitivity battery coherence error heralded failure 2026 arxiv quantum channel mode translation variance resource infinite
m5135  "qubit" energy-conserving "battery" finite reference operations population transfer optimal energy channel Ozawa NOT gate Choi distance 2026 exact analytic error finite-dimensional coherent reservoir swap
m5136  "How energy conservation limits our measurements" post-measurement states quantum channels energy constraints finite dimension battery generalizing Navascues semidefinite programs instrument exact
m5137  quantum Z conservation maximal visibility limited charge reference measurement complementarity partially distinguishing system X dephasing WAY tradeoffs phase reference quantum erasure disturbance qubit energy ladder
~~~
