# 87Z · What is the best one-photon decision when the whole launch is random?

2 January 2027 UTC · [Source 1605faf9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1605faf965fb7358caf9603ad00981261d1679ab) · [Plan](../RESEARCH_PLAN.md)

## Specific claim and prior

Use equal gains, $m$ active leaves, uniform simplex shares and the [87Y](onecopy.md) restriction to one photon occupying the $m+1$ turn modes in the programmed coherent network. No classical record of the preparation, reset, phase reference external to the modes or repeat of the hidden choice. Minimize probability of guessing the wrong minimum. Contrast a direct leaf count with random guessing on central return. Compare a receiver with all phases erased and a receiver allowed every quantum measurement. The geometric question is whether permutation symmetry reduces the optimum to a few wave projections.

* [Eldar, Megretski and Verghese, §IV and Theorem 2](https://arxiv.org/pdf/quant-ph/0211111#page=15), [IEEE TIT](https://doi.org/10.1109/TIT.2004.828070), already allow an optimal symmetric measurement for geometrically uniform mixed states. Here the permutation group has a nontrivial stabilizer. [Zhou et al., Proposition 8](https://arxiv.org/pdf/2501.12376#page=8), [J. Phys. A](https://doi.org/10.1088/1751-8121/ae0a95), treat irreducible representations. The mode representation here includes two invariant directions as well as the zero-sum leaf space. Check positivity and the full decision bound directly.
* Prior searches also covered recent mixed-state discrimination, spatial receivers, hidden subgroup and marked-index problems. Some hits were unrelated or empty. Public texts and abstracts only. No claim of priority for twirling, dual bounds, measurement dilation or state discrimination. Seek a closed expression specific to the conditional ensemble and test it out of sample.

## Checks before runs

Primary three leaves, duration 4. Reserve two and eight leaves, duration 1, and longer sweeps at 8 in three branches. Include a tie-independent no-coupling limit, an exact one-port limit, a nonwinning subspace control and independent phase erasure. Train on 4,096 draws, validate on an independent 8,192 per case, seed 8726. Keep conditional success probabilities and sampled successes distinct. Use the full complex wave equation with refinement and a separate adaptive check, tolerances $10^{-7}$. Check the full operator dual gap and normalization to $10^{-8}$ and the scalar optimizer by an independent search. Separate simulation error, uncertainty about the optimum and validation error. Use simultaneous 95% intervals over five cases in each family. For hardware precommit a receiver and test the primary gain over direct counting on independent randomized trials. Include an explicit loss model.

## Search log

~~~text
site:arxiv.org optimal minimum error discrimination geometrically uniform mixed states Eldar Megretski Verghese group covariance optimal POVM
site:arxiv.org quantum state discrimination permutationally symmetric mixed states reducible representation minimum error covariant optimal measurements symmetric group
site:arxiv.org mixed state discrimination symmetry standard representation permutation group multiplicity diagonal seed optimization group average projectors
site:arxiv.org 2025 2026 optimal discrimination geometrically uniform mixed states symmetry semidefinite programming group covariant projective
site:arxiv.org discriminating mixtures symmetric m pure lifted simplex states noisy state discrimination pyramid geometrically uniform measurements mixed state minimum error
site:arxiv.org Helstrom optimal guess index marked element one copy Grover minimum error noisy faulty oracle symmetric mixed states rank one
site:arxiv.org group covariant measurement optimal discrimination single copy hidden subgroup permutation m alternatives projectors density matrices binary symmetric
site:arxiv.org "mixed states" "permutation" "state discrimination" "minimum-error" lifted trine reciprocal pyramid covariant optimal measurement
"maximum confidence" discrimination permutation invariant mixed states standard representation one marked channel photon symmetry
site:arxiv.org oracle identification minimum error quantum query state discrimination Grover hidden marked index one photon symmetric noisy hypotheses generalized measurement
site:arxiv.org "geometrically uniform" quantum state readout Helstrom "multiplicity" guessing mixed states projective optimal representation invariant stabilizer permutation 2026
site:arxiv.org state discrimination symmetric mixed states minimum error optimal POVM eigenvalues S_n group permutation representation standard representation
site:arxiv.org hypothesis discrimination pure states minimum error covariance Yuen Kennedy Lax dual certificate trace semidefinite program
site:arxiv.org "geometrically uniform" ensembles "optimal detection" mixed states discrimination geometrically uniform dual problem symmetry reduction theorem
site:arxiv.org Stinespring POVM passive multimode single photon linear interferometer realization Naimark dilation single photon Neumark arbitrary measurement
site:arxiv.org "geometrically uniform" "error" "discrimination" 2026 finite group symmetric noisy mixed quantum signals
"Optimal Detection of Symmetric Mixed Quantum States" DOI Eldar GU measurement
site:arxiv.org "semidefinite" minimum-error quantum state discrimination dual feasible solution Yuen Kennedy Lax theorem
site:arxiv.org "permutation group" "mixed states" geometrically uniform "state discrimination" symmetric group transitive covariant POVM
site:arxiv.org "mixed quantum states" "group covariant" observable optimal detector minimum error discrimination dual semidefinite representation optimal 2025
~~~
