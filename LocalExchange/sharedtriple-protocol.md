# 82O · What is the exact cost of sharing a meter across a symmetric triple?

1 January 2027 UTC · [Source ea85414b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea85414b513a992d5c1bc90b979d41d09f780065) · [Plan](../RESEARCH_PLAN.md)

## Originality checkpoint

Let three unit pure inputs have cyclic Gram entries $G_{01}=G_{12}=G_{20}=g$. For all positive quadratic meters, minimize the average of the three classical Hellinger affinities and the largest of the three. Include all failures. Can the probability of an inconclusive answer for **state exclusion** give the exact cost for this different optimization even when the columns span three dimensions?

* [Nuradha, Mishra, Leditzky and Wilde, Definition 5.40](https://arxiv.org/pdf/2404.16101#page=32), [published](https://doi.org/10.1088/1751-8121/adc645), defines measured average pairwise fidelity. [82M](trinecost.md) solved the two-mode family, and [82N](phasecircle.md) gave a bound and an independent orbit search. [Xu, Eq. (69)](https://arxiv.org/pdf/2110.10891#page=14), [published](https://doi.org/10.1088/1751-8121/ac552a), addresses alignment for equality with the separate optima, leaving the excess in the incompatible region.
* [Diebra et al., Eq. (6) and Lemma 1](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), **already solve** unambiguous exclusion for finite group orbits. With $q_j$ the three eigenvalues of $G/3$, $q_0$ largest after reordering, their minimum inconclusive probability is $s=\max(0,q_0-(\sqrt{q_1}+\sqrt{q_2})^2)$. The paper optimizes the probability of no exclusion under a zero-error constraint. Here a meter need never exclude any state. Its score instead compares all three distributions of outcomes. Even the proposed filter is closely related to their optimal measurement. Do not claim the exclusion result.
* [Balan et al., Proposition 3.4 and following remark](https://arxiv.org/pdf/2002.00879#page=15), [2021 book](https://doi.org/10.1007/978-3-030-61887-2), gives a decomposition upper bound for complex positive three by three matrices. Their objective $\gamma_+(G)$ equals $3+6F$ for the minimum average overlap $F$. The Lagrange bound need not be sharp on the present family. [Later dimension-dependent bounds](https://arxiv.org/pdf/2405.06154#page=1) concern a worst ratio over matrices. [Vollbrecht and Werner, Eqs. (38)–(39)](https://arxiv.org/pdf/quant-ph/0010095#page=10), [published](https://doi.org/10.1103/PhysRevA.64.062307), give the general symmetry reduction for convex roofs.
* The analytic target for the common optimum is $|g|$ in the perfect exclusion region and $(1+s)/2$ otherwise. Try the elementary-symmetric polynomial of degree two in the amplitudes of one output, expressed in the three Fourier coordinates. Proving a lower bound for arbitrary non-excluding measurements is the remaining issue.

Searched multivariate fidelities, ternary phase receivers, group covariance, coherence concurrence, complex matrix decompositions, state exclusion and the references to earlier formulas. Some books and newer reports were available only as citations or abstracts. The indexed portion of Xu is as in [82N](phasecircle-protocol.md). No priority claim follows.

## Registered comparisons

Work in the pure-state quadratic model with unrestricted complete measurements, allowing continuous outcomes and private randomization. Compare a tailored single-pair meter, the best single meter, a phase-blind number meter and a classical isometric wave encoding with normalized port powers. Construct matching columns and prove their implementation on the state span. Check $g=0$, pure real and nonreal cases, rank change, the circle $|g|=1/2$, the two-mode formula, and at least one incorrect extension of the proposed expression. For equally spaced coherent states derive the dim asymptotic and the value at mean excitation 0.25.

Use exact overlap sums of the constructed columns, a separate direct probability computation from photon sectors and an independent optimization on a grid of random rank-one and sparse rows. Compare with the earlier [82N grid](phasecircle-grid.csv), which was available when forming the claim. Hold out noncoherent triples with unequal Fourier weights including a boundary rank and all permutations. Check Gram reconstruction and meter completeness to $10^{-8}$ away from tiny singular values. Search for counterexamples among random complex rows. Keep quadrature and grid errors separate from trial uncertainty.

For a finite implementation test at mean 0.25 predict the probability of a report that rules out one input. Compare the four-port construction with one in which 10% of such reports independently become inconclusive. Use every trial, half-way cutoff, 0.002 absolute bias per predicted probability, and one-sided size and miss probability of 1%. An independent measurement of the error on each ruled-out input is needed to interpret the labels. This test compares two specified implementations and cannot certify an optimum.

## Search log

~~~text
"measured average pairwise fidelity" coherent states three symmetric pure states measured multivariate fidelities exact expression 2026
"circulant" "coherence concurrence" convex roof l1 norm qutrit phase rank three explicit formula maximally coherent mixed
"convex roof" "coherence concurrence" qutrit symmetry diagonal unitary norm analytical lower bound explicit solution rank two
"convex roof" l1 norm "circulant" qutrit coherence phase matrices factorization triangle absolute off diagonal Fourier Jensen
"measured average pairwise" fidelity pure state coherent states trine minimum average classical fidelity quantum 2026
"convex roof" l1 norm coherence three states measured fidelity Gram symmetric ternary circulant ensemble convex hull
minimum absolute column sum factorization positive semidefinite circulant matrices qutrit gamma plus Balan three analytical formula
optimal measurement classical Bhattacharyya average coherent PSK three symmetric coherent states discrimination nonbinary exclusion
"positive semidefinite" "factorization" "1-norm" Balan minimal l1 decomposition matrix 3 by 3 complex Fourier cyclic
"coherent states" three symmetric state exclusion optimal discrimination state separation sequential filtering three phase shift keying Hellinger
"gamma+" positive matrices 3x3 "Balan" factorization optimal Hermitian 2025 gamma plus examples
positive semidefinite Balan Jiang gamma plus complex matrices norm Fourier lower bound explicit value rank three arxiv
Balan gamma norm positive semidefinite matrices circulant "duality" examples 2026
matrix factorization "Balan-Jiang" conjecture 2026 restricted trace Moore extremal d=3 PSD entrywise decomposition
"coherence concurrence" "convex roof" l1 norm coherence circulant family isotropic highly symmetric states example Vidal Werner
"convex roof" characteristic curve symmetric cyclic quantum coherence invariant minimum twirl Vollbrecht Werner qutrit entanglement
quantum phases "circulant" optimal measurements three state quantum exclusion receiver ternary coherent states square root measurement accessible information
site:arxiv.org "measured average pairwise" fidelity multivariate 2026 "pure states" Fuchs
site:arxiv.org "multivariate fidelities" "measured" SDP 2026 pure average fidelity equality spectra
site:arxiv.org Balan-Jiang conjecture exact matrix factorization gamma rank-one terms diagonal dominance entrywise norm
site:arxiv.org Balan Jiang factorization positive semidefinite operators 1 norms duality gamma plus Bandeira Kashin decomposition counterexample factorization
site:arxiv.org gamma+ matrix Balan Optimal decompositions PSD matrices trace norm 1:1 rank 3 problem
site:arxiv.org "Vollbrecht" "Werner" entanglement measures symmetry convex roof group twirl 2001
"circulant" "gamma+" "Balan" absolute summable factorization positive semidefinite rank 1 matrix decomposition
site:arxiv.org "Three" Hellinger affinity symmetric pure states measured optimal exclusion trine filtering measurement information
"convex roof" "qutrit" Fourier basis coherence concurrence circulant family Mixture diagonal maximally coherent states norm bound matrix
phase-modulated "coherence concurrence" mixed states Bell diagonal entanglement qutrit negativity convex roof entanglement maximally correlated
"measured average" "fidelity" quantum states optimization "Bhattacharyya" symmetric qubits PSK triangle quantum communication 2026
site:arxiv.org "l1" "coherence concurrence" exact examples inequality "phase" qutrit Xu 2026
three bosonic coherent PSK phase coherent-state mutual overlap generalized optimal measurement square root extremal trine POVM minimum Hellinger
"optimal l-one" "3 × 3" "Balan" norm optimal matrix rank one decompositions circulant 2026 citing phase lower bound
"Optimal l-one Rank One Matrix Decompositions" chapter Springer DOI gamma dual matrix decomposition Balan 3x3
"Balan" "Jiang" "gamma" positive matrix norms dual problem copositive arxiv entrywise
qutrit symmetric coherence convex hull triangle Gram matrix nonnegative off diagonal phase "l1" quantum states Xu generalizations
"complex" "Balan" "Jiang" 3x3 matrices exact values sharp inequality gamma matrix problem Fourier
"coherence concurrence" bounds qutrit circulant states robustness coherence cycles l1 analytical result
"measured average pairwise fidelity" "strict" classical fidelities for three quantum states 2026 exact inequality pure states
"coherence concurrence" qutrit eigenvalues "circulant" coherence qi gao yan exact l1 optimal decomposition
"three" "symmetric" "fidelity" "exclusion" probability inconclusive outcome symmetric quantum states quantum communication coherent states trine optimal unambiguous state exclusion
"3x3" circulant "Balan" decomposition rank-1 matrix gamma complex PSD matrices l1 exact formula Fourier
"coherence concurrence" "circulant" geometric mean eigenvalues formula maximally correlated Fourier mixtures
"state exclusion" "inconclusive" three symmetric quantum states filtering equal probability optimal unambiguous exclusion average failure
"unambiguous exclusion" "symmetric states" optimal failure probability pure Gram three arxiv
"quantum state exclusion" "geometrically uniform" inconclusive outcomes optimization 2026 coherent states
"l1" "convex roof" "Balan" coherence measurement convex roof norm Fourier spectra positive semidefinite
site:arxiv.org "Quantum state exclusion for group-generated ensembles of pure states" inconclusive section geometrically uniform
site:arxiv.org "On the distinguishability of geometrically uniform quantum states" unambiguous exclusion failure
site:arxiv.org "unambiguous state exclusion" cyclic phase states optimal inconclusive failure multiple numbers
site:arxiv.org "conclusive exclusion" "inconclusive" exclusion failure maximum probability Bandyopadhyay
site:arxiv.org "state elimination" "symmetric states" optimal measurement equal overlap probability failure
~~~
