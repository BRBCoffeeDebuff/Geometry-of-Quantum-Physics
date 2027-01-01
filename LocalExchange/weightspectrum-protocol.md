# 82X · Can one weighted spectrum determine the best phase exclusion measurement?

1 January 2027 UTC · [Source b0b7e527](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b0b7e5270cdd49026f2509a65ec6b9b39f996f1a) · [Plan](../RESEARCH_PLAN.md)

## Prior work and candidate

The last instrument in [82W](twokept.md) receives a pure ensemble with unequal branch probabilities. Fix any finite list of pure inputs with weighted columns $x_i$ (norm squared equals prior times any subnormalization). Always exclude one label. Let the loss be the sum of the probabilities of wrongly excluding the true label. Search for a **convex minimization over ordinary scalar weights** $p_i\ge0$, $\sum p_i=1$. Set $M=\sum p_i x_i x_i^\dagger$. The candidate objective is the square of the positive part of the largest square root eigenvalue minus the sum of all the others. This is a minimization. The superficially attractive maximization already fails on orthogonal columns.

* [Bandyopadhyay, Jain, Oppenheim and Perry, Eqs. (3), (4) and Theorem 1](https://arxiv.org/pdf/1306.4683#page=3), [published](https://doi.org/10.1103/PhysRevA.89.022336), give the exclusion semidefinite program and its optimality condition. [Ji et al., Proposition 7](https://arxiv.org/pdf/2407.13728#page=9), [published](https://doi.org/10.1109/TIT.2026.3661340), give a general one-shot characterization using hypothesis testing. Start from the rank-one version of the former dual. The general dual is prior work.
* [Johnston, Russo and Sikora, Theorems 3.2 and 5.1](https://arxiv.org/pdf/2311.17047#page=13), [published](https://doi.org/10.22331/q-2025-02-04-1622), already give a sufficient root inequality for perfect exclusion and necessity for circulant Grams. [Diebra et al., Eq. (5)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), give the exact positive-error formula for pure finite group orbits. Are arbitrary pure lists, including dependent and unequally likely ones, covered by optimizing a diagonal scaling? Distinguish a condition on the unscaled Gram, a scale-optimized condition and the exact positive cost.
* [Singal and Ghosh, Eq. (21) and Theorem 3.1](https://arxiv.org/pdf/1407.5389#page=6), [published](https://doi.org/10.1088/1751-8113/49/16/165304), use a weighted positive square root with a diagonal consistency condition for correct identification. See also [Tyson, Theorem 3, after Belavkin](https://arxiv.org/pdf/0907.1884#page=3), [published](https://doi.org/10.1103/PhysRevA.79.032343). Exclusion reverses the objective. Test a signed root with one positive eigenvalue. The signed root alone, absent a consistent choice of weights, failed in [82W](twokept-fit.csv).
* Reviewed later spectral and list classification searches, including [arXiv:2609.17411](https://arxiv.org/abs/2609.17411) and [Eriksson, abstract and first equivalence](https://airr.science/papers/ARR-2026-1K20N0WC7W89YSCZ/), a screened manuscript without peer review. These concern perfect exclusion, multiple excluded labels or pairwise thresholds. Positive-part rank of a witness is not by itself a new observation.

The [previous protocol](twokept-protocol.md) covers optical applications and Gram criteria. Searched also by diagonal congruence, factor width and absolute incoherence, errors at finite sample size, ordered singular values, reweighted square roots, projectivity and optimal measurements. Some later manuscripts were accessible only in abstract or snippets. No claim of priority.

## Decisive checks

Prove or break the candidate on the actual input span in finite dimension. Handle rank loss, zeros, inactive labels and all identical inputs. Recover the known binary and pure-orbit results. Show how to turn valid weights into an attained measurement and an independent lower bound in the positive-error case, including a statement on uniqueness where justified. Attempt an incorrect mixed-state extension. For the conditional triples in 82W, test whether complex conjugation and a label interchange reduce the last operation to a scalar problem.

Check against a separate semidefinite solver using the original exclusion inequalities with no input from the proposed formula. For random complex lists with two through six labels, nonuniform priors, dependent lists and held-out physical branches of 82W, target an independent upper/lower bracket of width $2\times10^{-7}$ and agreement of the spectral score to this tolerance. Check convexity numerically, with deliberate near-singular and zero controls. Record precision failures. Use a separate measurement check on the positive-error cases. Carry one finite diagnostic through to a record. Preselect early 25 and late 25 for the smaller root at reference mean 64. Compare the optimal measurement with the unweighted late control. These counts are to be deliberately prepared. Predict rates before sampling, compare an adverse absolute bias of 0.000020, use a midpoint rejection rule with at most 1% one-sided size and miss probability, and simulate 30,000 repetitions. This theorem and diagnostic concern conventional quantum mechanics. Apply a quantitatively verified solution across the full Poisson ensemble in the next step.

## Search log

~~~text
"minimum error" "state exclusion" diagonal rescaling signed matrix square root arbitrary pure states rank-one dual Lagrange conditions
optimal state exclusion pure states linearly independent analytic projective measurement square root Belavkin weights diagonal condition
minimum error pure-state "exclusion" mirror symmetry qubit qutrit three arbitrary states matrix rank optimal elimination Helstrom
"optimal" "state exclusion" positive semidefinite program explicit solution Gram matrix Caves Chitambar 2026
"quantum state exclusion" dual minimum error pure states linearly independent rank exclusion error analytical solution
"quantum state exclusion" "minimum-error" unequal weights signed square root measurement symmetric subsets projective 2026
antidistinguishability pure states scaled Gram spectrum diagonal dominance weighted condition error signed square root
"state exclusion" "quantum states" Bandyopadhyay dual projective square root least error three lines linearly independent Ghosh
Belavkin weighted square root methods semidefinite optimal quantum discrimination pure states gram equations Singal Ghosh
"optimal measurement" minimum error discrimination linearly independent pure states diagonal matrix square root signal Gram weighted positivity iteration
Gram matrix quantum exclusion quantum state elimination error minimization rank-one Kraus dual 2025 arxiv
"quantum state exclusion" arbitrary number pure states optimal POVM 2026 solved by sign of gram diagonal
site:arxiv.org pure linearly independent states minimum error discrimination Singal Ghosh matrix square root equations diagonal
site:arxiv.org "Belavkin" "weighted" optimal measurement Tyson pure states discrimination
site:arxiv.org optimal state exclusion semidefinite program rank one projection minimum error exclusion 2026 exact general states
"minimum-error" "projective" "exclusion" linearly independent quantum states Bandyopadhyay Molina 2026
"unambiguous elimination" "minimum cost" pure states weighted square root with costs optimal elimination quadratic projective 2025 quantum
"quantum state exclusion" "weighted" measurement Minimize arbitrary priors error projective Grammian distinguishability 2026
site:arxiv.org "pure states" "state exclusion" optimal minimal error scaling diagonal signed square root dual rank
"state exclusion for group-generated" sequel general pure states formula tightness 2026 arxiv follow up quantum
"maximum likelihood" measurement quantum exclusion weighted fixed point square root theorem Gram states Barnett 2026
"linearly independent pure states" "state exclusion" quantum POVM optimal minimum probability arxiv 2026 global lower bound
optimal antidistinguishability positive error variational formulation matrix minimum-error exclusion 2026
"Gram" "exclusion" analytical minimum error pure quantum states general ensembles projective factor width SDP 2026
"Structure of minimum error discrimination for linearly independent states" Singal Ghosh linearly independent mixed states arxiv
"Minimum Error Discrimination for an Ensemble of Linearly Independent Pure States" Ghosh 1407.5389 J Phys A 2016 DOI
"state exclusion" nonzero minimum error pure states projective measurement "Gram matrix" dual positive cost 2026 postselection
"State exclusion" trine symmetric pure states exclusion optimal positive minimum error conditions projective measurement Helstrom arbitrary three
minimum error exclusion pure states semidefinite generalized pure states POVM three arbitrary "exclusion" preprint quantum 2026
arxiv state exclusion geometric unitary PSD matrices pure states "projective" imperfect Molina weighted criterion general probabilities
"antidistinguishability" "diagonal scaling" Gram matrix eigenvalues criterion sharp sufficient necessary scaled Johnston Russo 2026
"antidistinguishability" "scaling" diagonal Gram matrix eigenvalues pure family matrix eigenvalue formula zero condition
"factor width" "diagonal scaling" n-1 incoherence spectral criterion eigenvalues square roots scalable Johnston
"antidistinguishability" "reweighting" eigenvalue sufficient all sets pure states arbitrary probability distribution sqrt
"Gram matrix" "antidistinguishability" eigenvalue criterion scaling diagonal recently proved conjecture 2026 n-incoherence
"antidistinguishability" "probability distribution" spectral characterization pure states convex combination eigenvalues 2026
"state exclusion" minimum error distance fidelity eigenvalue "singular values" square roots general pure states 2026
"quantum state exclusion" "exact formula" pure states ensembles arbitrary state exclusion error general criterion necessary sufficient 2026
"antidistinguishability" necessary and sufficient spectral "pure states" general characterization eigenvalues arxiv 2026
"conclusive exclusion" pure quantum states "eigenvalues" arbitrary necessary sufficient "Gram" spectrahedron
"absolutely" "incoherent" "diagonal" eigenvalues n-1 characterization scaling Burer factor width cone Johnston arxiv 2026
"singular values" "state exclusion" quantum implicit formula exclusion score optimality signed sum general pure states
"antidistinguishability" Johnston criterion "weights" 2026 arxiv ensembles probability distribution generalization
"antidistinguishability" "mixed states" convex hull eigenvalue criterion "eigenvalues" operator weights matrix characterization exclusion eigenvalue 2026
"state exclusion" "spectral" arxiv 2026 quantum antidistinguishability eigenvalues arbitrary pure states analytic tight dual
"Johnston" "antidistinguishability" "diagonally" criterion diagonal congruence eigenvalues noncirculant 2026 pure
quantum exact characterization optimal measurement for excluding pure states state exclusion proof eigenvalue distribution "spectral" online arxiv 2026
"antidistinguishability" "convex hull" arbitrary pure states weighting criteria arxiv
site:arxiv.org "Absolute k-Incoherence" Johnston eigenvalues diagonal
site:arxiv.org "quantum state exclusion" pure states "error probability" 2026 arxiv measurement minimal
site:arxiv.org "state exclusion" optimal minimum error probability pure states spectral criterion 2026 new preprints
"state exclusion" "minimax" pure states "exclusion" exact single copy formula square root relative entropy radius fidelity barycentric distance
"state exclusion" "spectral characterization" pure states optimal error probability trace square root variational 2026
"antidistinguishability" "convex" measure purity certificate average trace square root weighted Johnston proof 2026 criterion
"Gram" "scaled" "antidistinguishability" pure states square roots diagonal weighting exclusion weighted states criterion recent
"quantum state exclusion" "closed-form" pure states exclusion error convex optimization arbitrary single-shot pure prior
"quantum antidistinguishability" "spectrum" scaled diagonal complete spectral criterion 2026 article eigenvalues
factor width n-1 cone diagonal scaling elementary symmetric polynomial eigenvalues root cone convex relaxation antisymmetric Gram
"coherence" "antidistinguishability" weighted ensembles complete criterion one-shot convex spectral exclusion eigenvalues diagonal multipliers
"state exclusion" "single-shot" "pure states" cost barycentric upper bounds least error eigenvalue formula 2026 SDP
~~~
