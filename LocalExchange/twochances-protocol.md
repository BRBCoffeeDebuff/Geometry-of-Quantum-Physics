# 91O · Can one reader be earliest at all deadlines for three signals?

2 January 2027 UTC · [Source d17d7a66](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d17d7a668d4714672c79a2b26cc1c82de8a4aeba) · [Plan](../RESEARCH_PLAN.md)

## One instrument, several deadlines

The binary construction in [91H](earliestcolor.md) attained all deadlines at once. Does this hold for three equally likely single-excitation phase patterns in four equal slots? A candidate counterexample arose during the proof screen, before any new numerical study. Use rows $+++,-++,+-+,++-$ for the arriving slots, columns for the labels. At the second deadline only the first label can be certified. At the third, the other two may compete with having given that first answer early. Find the entire attainable set under zero error, and a bound on the sum of the cumulative success probabilities that tolerates wrong answers.

* [Pang and Wu, manuscript Theorem 1](https://arxiv.org/pdf/0906.2990#page=3) give the Gram constraint for independent pure signals. [Chefles, Jozsa and Winter, Theorem 3](https://arxiv.org/pdf/quant-ph/0307227#page=6) give the general probabilistic transformation test. Use these known tools also for reduced rank via direct factorization.
* [Sentís et al., Quantum 6, 658 (2022)](https://doi.org/10.22331/q-2022-02-21-658), [manuscript (19)–(21)](https://arxiv.org/pdf/2107.02127#page=6) treat the horizon question for symmetric independent copies using local protocols. [Change-point comparison, (13) and discussion](https://arxiv.org/pdf/1802.00280#page=4) has a stream of systems. Later [multiple observers](https://doi.org/10.22331/q-2025-11-20-1919) study a different sequential requirement. Compare [29T, §§1–3](../LoopPhase/when-proof.md). Our arriving pieces of one excitation contribute additively to the Gram matrix. The receiver may keep any coherent memory and irreversible labels must persist. Searches through indexed articles and manuscripts do not establish priority.

## Test against the exact binary intuition

Before simulation, test the candidate maximum $C_2+C_3=(10-4\sqrt2)/12$ at zero errors, where $C_k$ is the probability of a correct report by bin $k$. Separate optimizers suggest $5/12$. Compare direct unitary propagation with an independent constrained maximization and permutations of the preparation, accuracy $10^{-8}$. Test different orders and small phase errors. Seed 91015. Keep ordinary coherent fractions and quantum probabilities separate from noiseless classical access to a complex field.

For one future test take 100000 independent uniform launches. Measure both deadlines on the same runs. Record each first answer and keep unresolved log failures as wrong. Use a one-sided Hoeffding lower bound of risk .0025 for the sum of correct rates (range two) and an exact binomial upper bound of risk .0025 for the wrong rate by slot three. Include adverse allowances .002 for the sum, .00001 for wrong answers and .002 on the derived ceiling if independently certified. Reject only if the lower bound exceeds the error-tolerant ceiling. Forecast a side channel with the two separately optimal average rates and no errors. Also test a phase perturbation and loss. This test cannot distinguish ordinary linear optics from the same one-particle mode evolution.

## Search log

~~~text
site:arxiv.org online sequential unambiguous state discrimination quantum change point optimal sequential local universal measurement online stopping deadline
time-bin single photon sequential unambiguous discrimination early causal receivers temporal slots shortest stopping time real time discrimination adaptive
site:arxiv.org unambiguous state discrimination multiple hypotheses optimal unequal failure probabilities Gram matrix geometric solution 3 states independent three Bergou Pang Sun 2010
site:arxiv.org probabilistic pure state transformation quantum states Gram matrix Chefles Jozsa Winter unambiguous discrimination conditions
quantum unambiguous discrimination online decision no regrets single photon wavefront prefix sequential measurement evolving states minimum time quantum state exclusion multiple hypotheses tomography stopping time
site:arxiv.org 'unambiguous' 'sequential' discrimination pulse adaptive optimal symmetric coherent states multi hypothesis achievable sequential measurements
"unambiguous" "online" discrimination horizon independent optimal discrimination several states unknown number of copies trine states Calsamiglia universal online measurement
site:arxiv.org online optimal unambiguous state discrimination any number of copies horizon multiple states anytime
site:arxiv.org Online identification of symmetric pure states horizon Arias online quantum discrimination positive overlap
site:arxiv.org online horizon-free discrimination unambiguous multiple pure states optimal online identification 2024 2025 2026
~~~
