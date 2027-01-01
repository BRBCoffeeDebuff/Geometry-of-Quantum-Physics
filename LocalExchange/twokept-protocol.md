# 82W · How close can a qubit come on the actual optical pulses?

1 January 2027 UTC · [Source 6d21f248](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6d21f24833987d6b9fcc46b8883c74d7d450d266) · [Plan](../RESEARCH_PLAN.md)

## Prior work and smallest claim

Fix the apparatus in [82U](referenceprice.md) and [82V](lastphoton.md), including finite coherent reference power, number-covariant local operations, proportional temporal splitting, no other link between stages, an unlimited classical record and an excluded label on every trial. Is there an implementable **two-level** early memory strategy that keeps every perfectly excludable sector perfect and increases error by at most 20 per million at the two specified powers? The universal optimum is bounded below by the joint optimum already calculated. A good explicit upper bound is enough. No assumption that the early operation knows the late total.

* [Bandyopadhyay et al., Eqs. (3)–(4)](https://arxiv.org/pdf/1306.4683#page=2), [published](https://doi.org/10.1103/PhysRevA.89.022336), give primal and dual programs for minimum exclusion error. [Molina, p. 2](https://arxiv.org/pdf/1702.06449#page=2), [published](https://doi.org/10.22331/q-2019-01-25-117), and [Johnston, Russo and Sikora, Theorems 3.2 and 5.1](https://arxiv.org/pdf/2311.17047#page=10), [published](https://doi.org/10.22331/q-2025-02-04-1622), cover perfect three-state exclusion and its Gram characterization. Zero diagonal rows or their refinements are standard.
* [Zhou et al., §4.3](https://arxiv.org/pdf/2501.12376), [published](https://doi.org/10.1088/1751-8121/ae0a95), discuss symmetric exclusion. [Diebra et al., Eq. (5)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), solve pure orbits. [Wallden et al., Theorems 1–2](https://arxiv.org/pdf/1312.5205#page=7), [published](https://doi.org/10.1088/1751-8113/47/12/125303), examine square root measurements for symmetric costs. Our conditional triples on the individual early branches need not be symmetric.
* [Nakahira et al., Fig. 2](https://arxiv.org/pdf/1706.02125#page=3), [published](https://doi.org/10.1103/PhysRevA.97.022320), bound classical feed-forward in three-phase minimum guessing error. [Sentís et al., pp. 8–9](https://arxiv.org/pdf/2107.02127#page=8), [published](https://doi.org/10.22331/q-2022-02-21-658), study online identification. The [previous screen](lastphoton-protocol.md) includes coherent storage and number covariance. No priority claim. Some sources were available as indexed abstracts or snippets only.

Searches included adjacent formulations by Gram factor width, singular values, square-root measurements, state exclusion with general priors, repeated copies, adaptive optical receivers and bounded storage. The specific attempt is to allocate unequal weights to the three possible perfect exclusions **at the exact boundary**, pull them back through a known number of early signals to an effect of rank two, and keep the same weights without being told how much of the pulse remains to be measured. Try the signed square root of a diagonally weighted Gram matrix as the later meter for imperfect sectors. It must be an explicit valid measurement. No claim that maximizing a signed singular-value gap over arbitrary column weights is a lower bound. In fact one can keep a single column and get a positive gap on a perfectly excludable triple.

## Tests before calculation

Use mean signal 0.5 and reference means **64 and 256** with equal time shares. Keep the earlier 2,992 independent launches, at most one wrong or absent exclusion, 0.000020 absolute bias and the same classical comparator. Check added error below 0.000020 and separately whether 99% power survives at 256. Compare both nontrivial roots of the early rank constraint. Keep both results and predefine the primary candidate as the root giving less weight to the exceptional pair. A different orientation is secondary. Try a late measurement without weights, the early operation alone without label-dependent phase coherence in memory and the benchmark three-level receiver. Hold out an intermediate power, unbalanced temporal divisions and different signal intensities. Log failures rather than tuning the tolerance.

Check positivity, normalization and rank on each early branch independently of the late count. Verify the actual terminal effects on product amplitudes and direct detector probabilities to $10^{-8}$ on well-conditioned cases, including random labels and both first roots. Check the zero-error threshold exactly in algebra. Compare with a distinct numerical minimization or dual bound where the weighted receiver loses. Truncate count sums with total omitted mass below $10^{-11}$ and compare a separate exact evaluation of the joint error. Record numerical roundoff separately. Use a fixed seed and 30,000 binomial runs per design point for the power check. These are predictions for a receiver design, not new observations.

## Search log

~~~text
quantum minimum error state exclusion arbitrary three pure states analytical solution minimum error formula antidistinguishability optimization 2026
optimal state exclusion analytic formula three pure states general unequal overlap exclusion semidefinite exclusion probability
minimum error cost antidistinguishability three pure states weighted Euclidean distance to factor width two cone fidelity
approximate quantum memory low dimension sequential measurement unknown sample size trine geometric phases collective state exclusion
"minimum error" exclusion "three pure states" projective measurement antidistinguishable optimization 2026
"antidistinguishability" "minimum-error" lower and upper bounds formulation Gram matrix overlap distance to set state exclusion
"quantum state exclusion" arbitrary pure states numerical analytic optimal exclusion POVM state discrimination projective
adaptive exclusion receiver "coherent states" phase reference finite number unknown copy ternary PSK feedback optical discrimination optimal
"state exclusion" online "copies" pure states memory cross time interval measurement unknown horizon
"quantum state exclusion" approximation errors compression quantum memory qutrit qubit divide and conquer cyclic state
"antidistinguishability" "three states" weighted priors exclusion probability new theorem 2026 preprint arxiv
"state exclusion" "Gram matrix" projection optimality antidistinguishable vector distance pure state ensembles
"state exclusion" "minimum error" analytic solution "pure states" Pusey Barrett Rudolph projective Bandyopadhyay exclusion optimal SDP
"minimum error" quantum state elimination projective states exclusion arbitrary 3 formula Barnett Caves Fuchs Schack
"minimum error" exclusion "Bures" distance positive cone factor width two triple Gram states
"quantum state exclusion" "fidelity" "optimization" minimum error matrix convex cone antidistinguishability unambiguous quantum states
"approximate antidistinguishability" pair probabilities threshold minimum error exclusion characterization quantum states 2026 new
"state exclusion" "quantum" weighted triple matrix problem "three" minimum-error optimization projective rank-one arxiv
"three pure states" perfect state exclusion qutrit Molina POVMs projective arxiv
"state exclusion" trine phase states followup 2026 "quantum state exclusion for group-generated ensembles" arxiv
analytic antidistinguishability 3 states PSD comparison matrix criterion constructive exclusion projective matrix factor width two arxiv
"optimal state exclusion" general dual orthogonal states pure quantum elimination overlap 2026 arxiv
"state exclusion" "singular values" optimal weights optimization antidistinguishability diagonal scaling Gram matrix minimum-error Pusey
"exclusion" "quantum states" diagonal rescaling "square root measurement" optimal error weighted gram minimum error state exclusion
"antidistinguishability" Gram diagonal scaling spectrum bound largest singular value quantitative minimum-error exclusion incoherence
"state exclusion" "Gram" exclusion probability error diagonal weights rank one minimum error excluding pure states 2026 arxiv
"antidistinguishability" exact bound "eigenvalues" scaled Gram matrix 2026 Johnston factor width n-1
"minimum error" "state exclusion" "Gram matrix" arbitrary pure states square root cost weighted formula convex
"quantum state exclusion" fidelity factor width duality matrix cone optimal measurement "singular"
"pure states" exclusion "positive semidefinite" quantum -group -coherent 2026 recent arbitrary
"state exclusion" signed pretty good measurement weighted rank-one pure states linearly independent analytic Eldar Mochon optimum
"optimal discrimination" weighted square root measurement equivalence Mochon linearly independent pure states inverse Gram classification
"factor width" n-1 condition scaled spectrum Gram matrix 2026 generalized eigenvalue Johnston n incoherent dual matrices
"optimal state exclusion" "pure" quantum antidistinguishability optimal measurement projective constraints 2026 preprint
"On the distinguishability of geometrically uniform quantum states" arxiv exclusion pure states
"minimum cost quantum measurements" symmetric exclusion cost square root Wallden quantum arxiv
"weighted" "Mochon" "pretty good measurement" pure state discrimination linearly independent Belavkin prior weights proof arxiv
"minimum error" "quantum state exclusion" exact solution formula post measurement minimizing over Gram structures 2026 2025
"three" "antidistinguishable" condition matrix comparison "Johnston" proof square root Tr H eigenvalues X states Gram arxiv
"conclusive exclusion" convex optimization states Krovi Perry bounds Caves Schack three states pure general lower bound
"approximate" quantum state exclusion with error bounded strategy postmeasurement reduction optimal apparatus conclusive SDP
"perfect state exclusion" "matrix" Gram projective factorization antidistinguishability diagonal scaling pure states spectral 2026
~~~
