# 74A · Can a forward reference isolate the part of storage a later meter uses?

1 January 2027 UTC · [Source cafff9f0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cafff9f00b3e3631aa956dec4e22b631bb8fd8d5) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

Test the contribution of the first tilt error in [73Y](ordertrace.md) to one later reading, allowing arbitrary downstream dynamics on an inaccessible memory. Use a signed instrument for a known first imbalance A, with all scores bounded by its norm. It must act on the signal alone and reproduce the Jordan map $(A\rho+\rho A)/2$ for every input and later observable. Seek a sharp second moment of the **instrument label itself on each state** at this optimal score cap, for an imbalance with both positive and negative extrema. Test what changes with a looser cap. Compare the true tilt with this independent intervention at a finite setting and in the derivative limit.

* [Dressel et al., Eqs. (A20)–(A21)](https://arxiv.org/pdf/1805.00667#page=12), [PRA 98](https://doi.org/10.1103/PhysRevA.98.012132), give exact signed anticommutator and commutator updates for involutions. [Du, Eqs. (11)–(13)](https://arxiv.org/pdf/2611.39324#page=3), 2026 preprint, treats arbitrary finite spectra with Gaussian probes plus phase flips. Estimating the temporal correlation without bias is established. Do not infer a general impossibility from the failure of one probe.
* [Buscemi et al., Propositions 3–4](https://arxiv.org/pdf/1312.4240#page=4), preprint record, give optimal statistical decompositions of two-output maps independent of **both** observables. Here the first observable is fixed. [Zhao et al., Theorems 2–3](https://arxiv.org/pdf/2309.09963#page=4), [Phys. Rev. Research 7](https://doi.org/10.1103/PhysRevResearch.7.013334), identify the optimum simulation overhead with a diamond norm. The additional question is the state-by-state second moment under a hard bound on the signed label.
* Searched instruments, correlation protocols, weak measurements, optimal signed simulation, subsequent work and optical realizations. Indexed records and selected full texts only. No priority claim.

## Freeze tests

Use [73Z](echoangle.md) with the stored rotation .4, downstream coupling 0 or .75. Contrast opposite first rotations of magnitude $h=\pi/4$, divided by $2\sin h$, with the forward reference at the same finite downstream parameter $s=\pi/3$. The physical target at the null is an ordinary unit path tilt. Include the [73Y](ordertrace.md) changed downstream rotation, refinement toward zero tilt, a completely unused store and a wrong test replacing the intermediate instrument with a final product. Test arbitrary spectra with both extrema, entangled inputs, noncommuting final readouts, and irreversible channels. Compare direct density updates, coherent path addition and a deliberately projective early reading. Check the proposed lower bound by an independent search in a diagonal class and give a proof for general instruments or an explicit counterexample.

Primary experiment uses 16,384 independent pairs of triggered launches with one fair first sign and one reference launch per pair. Also run 512 pairs descriptively. Use .006 total bias allowance on the contrast, one-sided .001 Hoeffding rejection for a positive change, seed 74001. Check simulations within five standard errors plus .0001, identities to $10^{-9}$, refined derivatives to $10^{-6}$. Keep all intermediate outcomes. Separate loss, physical postselection and a deliberate zero score. A null result constrains just one contribution at one setting.

## Search log

~~~text
site:arxiv.org exact measurement anticommutator sequential correlations arbitrary Hermitian observable ancilla controlled rotation qudit measurements strength reconstruction Dressel Yunger Halpern
site:arxiv.org "anticommutator" exact arbitrary measurement strengths sequential measurement generalized observable Kraus arbitrary eigenvalues anticommutator
site:arxiv.org "temporal correlations" "anticommutator" arbitrary dimensions two-time Jordan product weak measurements ancilla block encoding
site:arxiv.org "Jordan product" "instruments" anticommutator weak values unsharp operator direct measurement two time temporal correlations 2026
site:arxiv.org exactly measuring real time correlations arbitrary spin ancilla measurement arbitrary observables time correlations backaction destructive reconstruction
"weak values" "arbitrary" exact anticommutator signed instrument quasi probabilities two-time measurement arbitrary spectrum Kraus weak measurement POVM 2025
site:arxiv.org "exact" "anticommutator" quantum correlation functions arbitrary observables LCU ancilla Hadamard test 2026
"measurement" "Hadamard test" "anticommutator" exact two time correlator Jordan finite measurement first observable controlled time evolution no inversion
"Jordan product" quantum virtual broadcasting map canonical decomposition measurement cost ancilla arbitrary Hermitian measurement temporal correlators
"exact" "anticommutator" observable arbitrary dimension measurement Hadamard test pseudo density matrix canonical correlator ancilla Jordan products weak values experimentally measure
two-time correlations "arbitrary observables" unbiased estimators ancilla protocol anticommutator quantum correlations measurements Hadamard test block encoding controlled X
2026 "temporal correlations" "unbiased" Jordan product arbitrary operators measurement ancillary control reconstruction backaction observables
site:arxiv.org "anticommutator" "ancilla" arbitrary operators qudit LCU correlation measurement exact canonical quasiprobability Kirkwood Dirac finite
"block encoding" "two-time" correlation function Hadamard test nonunitary observables linear combination unitary spectral norm measuring spectral functions
"arbitrary Hermitian" "two unitaries" decomposition contraction arccos ancilla measurement correlation block encoding Hamiltonian expectation without control
"Jordan product" "ancilla" temporal entanglement "quantum correlations" sequential two operators generalized observables hermitian
site:arxiv.org non Hermitian linear response anticommutator Geier Hauke perturbation measurement symmetrized correlations imaginary time Kraus
site:arxiv.org "arbitrary observables" "correlation functions" nonunitary Hadamard test Hermitian LCU unbiased estimator powers
Kraus "I ±" anticommutator generalized measurement estimator sequential measurements exact covariance difference weak finite strength pointer
"linear response" "two-time" anti-commutator quantum correlation functions branch amplitude filter temporal quasiprobabilities ancilla finite strength
site:arxiv.org optimal sampling cost linear combinations trace non-preserving maps Jordan product Hermitian preserving map diamond norm quasiprobability
site:arxiv.org exact measurement "Hermiticity-preserving" "diamond norm" quantum instrument signed map simulation optimal cost nonphysical maps
"quantum instrument" "Jordan product" Kraus Hermitian anticommutator positive signed optimal variance eigenvalue sampling measurement real weak values 2026
"anticommutator" "Kraus operators" arbitrary strength generalized sequential measurements quantum correlation functions ancilla estimator sum difference observables 2026
"anticommutator" quantum instruments optimal variance exact estimator temporal correlation eigenstates saturation Kraus anticommutator arbitrary finite spectrum
"temporal correlations" "sampling cost" "backaction" exact operator estimator optimal variance instrument Jordan product Du December 2026
"variance" optimal "Hermiticity-preserving" Monte Carlo simulation nonphysical maps quantum instruments optimal shadow signed weights diamond norm eigenvalue score
site:arxiv.org "Hermitian-preserving" "measurement-controlled" variance optimal cost quantum instrument sampling instrument Monte Carlo maps
"non-physical maps" simulation variance "quantum instruments" cost estimator sample state dependent quantum measurement arbitrary linear maps
site:arxiv.org signed Kraus "variance" cost measurement controlled postprocessing quasiprobability simulation Jordan product measurement error amplification Hermitian preserving
site:arxiv.org "temporal correlations" "variance" unbiased estimation arbitrary observables finite-strength measurement 2026 strength sampling optimum anticommutator
"Jordan product" "measurement noise" minimum variance realization quantum instrument extremal spectrum temporal weak measurements exact correlation estimators arbitrary observable
"Power of quantum measurement in simulating unphysical operations" arxiv Theorem 3 measurement-controlled maps statistical overhead
"measurement-controlled" "diamond norm" simulation non-physical maps cost signed instrument variance Zhao 2025 2026
"simulation of Hermitian-preserving maps" "diamond norm" variance optimal Kraus operators ancilla score sampling
"controlled" "Hermiticity-preserving" "variance" maps instrument power simulation unphysical operations second moment state dependent 2026 arxiv
"Direct observation of any two-point quantum correlation function" Buscemi conference journal DOI
site:arxiv.org Buscemi "optimal" correlation function quantum variance estimator two-point noise nonphysical measurement instrument Jordan 2026
~~~
