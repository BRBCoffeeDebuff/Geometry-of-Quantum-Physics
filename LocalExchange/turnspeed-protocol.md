# 83H · Does the fastest turn fix the most work per unit action?

1 January 2027 UTC · [Source 92ba7da1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/92ba7da1896d054cf957cba142e1510c494cb2b5) · [Plan](../RESEARCH_PLAN.md)

## Target

For the two independent real traveling channels, use the full frequency convention in [83G](turngain.md) with $q=q_1+iq_2$. Rotate by $u=e^{i\theta(t)}$. Is the largest absolute wave energy change per input action exactly $\|\theta'\|_\infty$? Compare a constant angular speed, rational turns of one handedness, a nonwinding reversal, and smooth time gates. Check a one-sided spectrum and inputs mixing both signs. No external state, photon sector, local pointer or microscopic work meter is included.

## Literature and scope

* [Calderón (1965)](https://doi.org/10.1073/pnas.53.5.1092) and [Muscalu, Eq. (2) and Theorem 1.1](https://arxiv.org/pdf/1201.3845#page=2), [published](https://doi.org/10.4171/RMI/798), give the first commutator bound with a Lipschitz coefficient. This gives a finite constant times peak speed, leaving the proposed constant 1 to check. Higher order and higher dimensional extensions like [Lai](https://arxiv.org/abs/1712.09020) concern other endpoints.
* [Aleksandrov, abstract](https://doi.org/10.1007/s10958-014-2057-y), published, relates operator Lipschitz properties of model spaces to the bounded derivative of the inner function. Only abstract and partial search coverage. Treat the positive kernel factorization for rational inner functions as an established technique. [Lenzmann and Schikorra, Theorem 5 and the map above it](https://arxiv.org/pdf/1702.05995#page=11), [published](https://doi.org/10.1007/s00222-018-0785-1), use opposite multipliers on the two frequency halves for a different spectral equivalence on a subspace. Here one local channel rotation acts on all frequencies.
* The [degree estimate](turngain-protocol.md) fixes an integrated squared slope. A signed generator changes by the instantaneous phase derivative. Neither directly gives the sharp norm for the absolute-frequency generator. Searches included first commutator constants, absolute position and momentum, Mellin kernels, relativistic propagation, operator Lipschitz norms, half-wave maps and optical work. No exact comparison for this input-output task identified. Several results were unrelated, inaccessible or abstract only. No claim of priority.

## Checks

Use the quadratic form difference and the commutator on the same inputs. Seek a local high-frequency lower bound and a matching analytic upper bound, then try to break equality near a change of direction using a log-scale wave packet on both sides. An example with normalized difference above 1 disproves the universal ceiling. Require a proof independent of a truncated Fourier grid. Compare real-space integration with separate spectral evaluation where feasible. Vary duration, smoothing, carrier and time resolution separately, reverse an input phase, remove a channel contribution and preserve finite-size failures. For a finite positive example give the excess, a precision requirement, comparator and an explicit rejection rule. Distinguish a canonical operation on one channel from the physical two-channel control.

## Search log

~~~text
"Calderón commutator" sharp norm constant first commutator L2 norm Lipschitz derivative sharp real line blowup norm absolute value
"first Calderón commutator" best constant sharp norm homogeneous |D| Mellin transform line L2 absolute value counterexample
"commutator" "square root of the laplacian" L2 operator norm optimal constant Lipschitz absolute value multiplication R
norm sharp commutator square root Laplacian Dirac operator Lipschitz Connes spectral distance absolute derivative line Calderon constant greater
"|D|" Blaschke product commutator half wave maps degree 1 half laplacian |D| Lenzmann commutator norm
"half-wave maps" "Blaschke" half-harmonic linearization commutator Hilbert transform potential identity conjugation operator wave
"commutator" "Blaschke" product derivative Hilbert transform first Calderon commutator norm absolute value spectrum optimal Lipschitz
noncommutative geometry commutator Lipschitz first Calderon commutator exact norm |D| Lipschitz function conjecture sharp constant
minimal excitation leviton energy work Lorentzian voltage pulse operator bound energy difference peak voltage work probability electron quantum phase
energy increase quantum light phase modulation maximum instantaneous frequency shift upper bound energy work Sobolev norm
"Calderón's first commutator" Lp boundedness Muscalu arxiv commutators theorem
"Calderón commutator" "sharp constant" L2 estimate Lipschitz graph norm estimate Coifman McIntosh
"norm of the Calderón commutator" Hilbert singular integral Lipschitz function
"first commutator" "sharp" "Calderón" L2 Lipschitz exact constant operator bound best
"commutator" Lipschitz "absolute value" Kato sharp best constant real line derivative function L2 Calderon commutator
"Blaschke product" "reproducing kernel" boundary derivative sum Takenaka Malmquist systems Cauchy kernel orthogonal rational functions half plane
"phase derivative" "Blaschke" kernel norm model spaces upper half plane Bernstein inequality reproducing kernel
"operator Lipschitz" "Blaschke" derivative norm commutator inner function optimal norm analytic function Aleksandrov Peller
"operator Lipschitz" "finite Blaschke" norm OL sharp derivative equality
"commutator" "Blaschke products" Hilbert transform norm derivative L2 boundedness positive kernel Schur multiplier
site:arxiv.org Aleksandrov Peller "operator Lipschitz" "inner" functions "Blaschke" derivative equal norm
site:arxiv.org "Calderón commutators" Muscalu revisited 1 Lp first commutator theorem
"first Calderon commutator" "sharp" "Lipschitz" "Mellin transform" absolute value function |x| R estimates
"operator lipschitz functions and model spaces" Blaschke norm derivative Aleksandrov DOI
site:arxiv.org "Blaschke" "operator Lipschitz" norm equality analytic inner functions estimate Peller
"commutator" "|D|" Calderón sharp Fourier Lip gap "first" commutator 1 dimensions wave maps absolute value symbol
"Lenzmann" "On energy-critical half-wave maps" doi
site:arxiv.org "higher Calderón commutators" Lipschitz Muscalu later estimate optimal constant L2 commutator Calderon graph
"half-wave" positive frequency "phase" time modulation "energy shift" modulation bandwidth maximum photon energy operator upper bound
"Calderón" "Commutators of singular integral operators" 1965 doi theorem Lipschitz
"Calderón commutators and the Cauchy" "First commutator" Muscalu DOI published
"commutator" "|x|" "|p|" operator norm uncertainty position absolute momentum massless commutation norm velocity bound
"[|P|, |Q|]" norm commutator "absolute" position momentum nonlocal speed relativistic Hamiltonian
"absolute momentum" "absolute position" commutator eigenvalues Mellin transform half Laplacian Dirac
commutator massless Hamiltonian |p| expectation "speed of light" radial propagation bound velocity operator |x| faster quantum nonlocal
"commutator" "absolute value of position" "Mellin" momentum modulus Carleman operator
half wave equation "propagation speed" expectation of distance commutator |p| |x| massless faster than light expectation
"Calderón commutator" "Mellin" kernel absolute value Lipschitz |x| symbol Mellin transform angular velocity quantum
"Blaschke" "" Александров операторно липшицевы функции внутренней функции норма OL операторно липшицевы
"finite Blaschke" "operator Lipschitz" Peller upper half plane estimate norm derivative inner function equality commutator peller site:arxiv.org
~~~
