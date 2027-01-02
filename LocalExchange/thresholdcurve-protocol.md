# 83A · Which qubit instruments preserve perfect exclusion at the threshold?

1 January 2027 UTC · [Source a88c1232](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a88c1232ea7fec714ff2f7978a08785a0a250fe9) · [Plan](../RESEARCH_PLAN.md)

## Claim being tested

Fix three pure early states of unit norm, cyclic inner product $e$, with positive definite Gram and $1/2<|e|<1$. A coherent late triple has cyclic inner product $\ell$ with $|e\ell|=1/2$. Restrict to one-way communication of a qubit plus flags, without entanglement assistance. Determine the entire allowed set of early instruments, up to refinements and output isometries, under the promise of perfect exclusion when this ending comes. Is the two-equal-weight family forced? Among admissible early operations, does either registered root of [82W](twokept.md) minimize the local leading excess of [82Z](brighter.md) when the final overlap rises just above a half? Do not infer exact equality of this continuous threshold and the discrete laser test without a separate argument.

## Literature

* [Molina, Eq. (2) and proof](https://arxiv.org/pdf/1702.06449#page=2), [published](https://doi.org/10.22331/q-2019-01-25-117), gives the three-state perfect exclusion criterion and equivalence with projections. [Johnston, Russo and Sikora, Theorems 3.2 and 5.1](https://arxiv.org/pdf/2311.17047), [published](https://doi.org/10.22331/q-2025-02-04-1622), identify the sparse Gram decomposition and a circulant criterion. [Factor width rank, introductory definitions](https://arxiv.org/pdf/2405.11556), [published](https://doi.org/10.1016/j.laa.2025.03.016), treats the number of sparse terms. The perfect threshold itself and the coarse-graining of rank-one effects are prior tools.
* [Bisio et al., Proposition 3 and Theorem 3](https://arxiv.org/pdf/1112.3853#page=6), [published](https://doi.org/10.1103/PhysRevA.85.032333), formalize the relation between memory dimension and rank under classical refinement. [Manna and Bhowmik, Theorem 3](https://arxiv.org/pdf/2602.15452#page=7), preprint v3, characterize perfect product-state exclusion with local operations and classical communication. One qubit is outside that class.
* [82Z screen](brighter-protocol.md) covers nearby results on unknown-length trines and multiple copies. Searches by title, rank, measurement preservation, decomposition and state exclusion found no matching classification and leading-error optimization for the promised product triples. Partial citation coverage and snippet limits prevent a priority inference.

## Comparisons

Compare against unrestricted joint exclusion and [82W](twokept.md), without fitted constants. Include fully asymmetric branches and test the actual Gram feasibility, rank and flag completeness in addition to the determinant. Construct a broken control by changing the weights or removing a phase relation. Check any local error coefficient by independent two-variable optimization of [82X](weightspectrum.md), varying the early overlap and the final phase. Demand Gram and completeness residuals below $10^{-9}$, and check scaled local coefficients to $10^{-3}$ or better sufficiently close to threshold for the registered equal-halves optical limit. Retain failed numerical methods. Distinguish a support test of an engineered memory from evidence about a real detector.

## Search log

~~~text
qubit memory quantum state exclusion rank reducing instrument preserve perfect antidistinguishability trine equality conditions
"local" "antidistinguishability" sequential perfect exclusion trine symmetry one-way quantum systems unique exclusion measurement
"state exclusion" perfect pure state Gram decomposition boundary measurement uniqueness qutrit qubit coarse graining
"antidistinguishability" "unique" optimal exclusion POVM triples near threshold qubit group-generated pure states
quantum trine "antidistinguishability" rank constrained memory minimal dimension sequential coherent memory quantum channel
memory cost quantum measurement instruments rank of Kraus operators subsequent projective measurements extremal quantum comb classification coarse graining
"antidistinguishability" pure states three state numerical range equality Caves Fuchs Schack triangle inequalities optimal exclusion
"three" "antidistinguishability" Gram cyclic exclusion pure states optimal general matrix factor width two decomposition equality
"factor width" two matrix decomposition uniqueness comparison matrix singular scaled diagonally dominant completely positive rank
optimal measurements coarse graining "quantum memory" postmeasurement information trine three states dimension rank refined instrument universal
"symmetric" "antidistinguishability" measurement uniqueness rank lower bounds preservation perfectly measurement linearly independent
"The memory cost of quantum protocols" extension coherent information dimension sequential measurement optimal generalized measurement rank
"Memory cost of quantum protocols" arxiv rank decomposition theorem Bisio
Molina "POVMs" three dimensional exclusion inequalities arxiv
quantum measurement compression post-measurement information qubit dimension SIC "rank" Kraus operators memory compatibility Schmidt number
"antidistinguishability" "online" pure state exclusion near-optimal local operations quantum memory trine coherent receiver
optimal communication state exclusion rank constrained quantum channels preserving antidistinguishability dimension preserving compressing states measurement universality rank memory
"antidistinguishability" exact quantum memory state exclusion "product states" three "exclusion" May 2026 entanglement
"partial ignorance" "uniform" exclusion qubit "antidistinguishability" extremal decomposition three outcomes POVM preprint
"quantum measurements" pure states exclusion rank constraints sequential implementation qubit ancilla POVM coarse grain "Quantum memory"
~~~
