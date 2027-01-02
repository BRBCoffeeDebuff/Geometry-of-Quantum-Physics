# 87B · How much does gain feedback save for two launches?

2 January 2027 UTC · [Source 4421e8ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4421e8efcf1cb606d9eaef44d9513771f283ce4c) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim

Vary the number of equally spaced gain cuts in [87A](howmanyseeds.md). Each launch has one rank before its setting. The first setting can drive an arbitrary deterministic update, without access to the later choice. Seek exact least support and least seed entropy for every pair of binary settings producing the product law. Include potential failure of attainment from indivisible masses. Do not assume that the update is a permutation.

## Closest comparisons

* [Kocaoglu et al., Theorem 2](https://arxiv.org/pdf/1611.04035#page=6), [AAAI 2017](https://doi.org/10.1609/aaai.v31i1.10674), give hardness of minimum independent support for a general conditional channel. Their §3 relates exogenous entropy and coupling. [Li, Theorem 8](https://arxiv.org/pdf/2006.07955#page=5), [IEEE TIT](https://doi.org/10.1109/TIT.2021.3076986), gives a universal refinement under majorization. [Compton et al., Theorem 3.4](https://arxiv.org/pdf/2302.11838#page=6), [AISTATS 2023](https://proceedings.mlr.press/v206/compton23a.html), use atom sizes to lower bound coupling entropy. [Later approximation results, e.g. Theorem 1.4](https://arxiv.org/pdf/2612.12535#page=4), preprint. These allow general couplings. Here first outputs must form nested sets, and the same seed has to generate a second ordered output for every previous command.
* [Nonlocality in sequential correlation scenarios, Eq. (30) and following condition](https://arxiv.org/pdf/1308.0477#page=5), [NJP](https://doi.org/10.1088/1367-2630/16/3/033037), enforce time order on each side of a different experiment. No distant party here. Searches included earlier coupling work, later causal discovery and neighboring integer partition problems. Selected passages, bibliographies, abstracts and search snippets only. No priority inference.

## Checks registered before derivation

An ideal product preparation with independent projective port readings, or two fresh classical ranks, gives AA probability $ij/m^2$ at cuts $i/m,j/m$. Evaluate all four cells at all settings. Use a separate minimum-support mixed integer program on complete deterministic response tables at $m=2,3,4$, with unrestricted real probabilities. Try the candidate construction on every menu through 40 with 61, 97 and 128 held back. Exact integer mass checks. Require solver gap zero and validate all displayed optima to $10^{-8}$. Force the first command to be ignored at the update as a control. Use no random trials. Give a gain-error budget and familywise bound for a possible binary certificate at $m=4$. A single invalid program or smaller feasible support defeats the claim. Distinguish support from a stationary physical reservoir.

## Search log

~~~text
"common randomness" "minimum entropy coupling" ordered threshold deterministic simulation two-stage binary interventions varying probabilities shared random variable
site:arxiv.org "minimum entropy coupling" minimum support greedy permutations uniform distributions majorization 2026
site:arxiv.org common random variable deterministic partition with uniform marginals "entropy" simultaneous subdivisions minimum cardinality
site:arxiv.org "sequential" simulation minimum shared randomness ordered threshold models causal deterministic binary interventions exogenous variables minimum support
"minimum" "threshold" "shared randomness" Bernoulli ordered binary repeated sampling arbitrary probabilities gain feedback minimum support conditional uniform
"minimum entropy" subcoupling Cicalese majorization "common refinement" atoms interval uniform partition minimum support cardinality
site:arxiv.org causal coupling adapted optimal transport deterministic bicausal sequential generation minimum randomness entropy channels
site:arxiv.org multiple marginal "minimum entropy" causal mechanism recursive causal discovery greedy coupling majorization lower bound
site:arxiv.org "common refinement" "uniform" packing increasing integer parts simultaneous equal sums martingale prefix k partitions
site:arxiv.org "minimum" "partition" integer multiset divided into equal sums k bins all k simultaneously greedy complete sequence
partition integers all prefixes "equal sums" complete sequence bin packing m-way partition simultaneous common random variable exact
site:arxiv.org "exact simulation" "common entropy" adaptive shared randomness sequential nonanticipative simulation of channels
"Entropic Causal Inference" Kocaoglu NIPS proceedings "entropy" theorem 2
"Minimum-Entropy Coupling Approximation Guarantees" conference authors publication ICML NeurIPS
"Minimum-Entropy Coupling" "profile" 2025 2026 causal simulation "Li" majorization
"common random variable" "minimum entropy" refinement "uniform" nested threshold partition adaptive strategies independent trials ordered
site:arxiv.org "minimum entropy coupling" "sequential" deployment Markov process approximate online coupling exact discrete
site:arxiv.org "minimum entropy" coupling constrained "causal direction" finite monotone deterministic thresholds Bernoulli
"Entropic Causal Inference" 2017 AAAI Kocaoglu "10.1609" causality minimum support theorem
site:arxiv.org "Entropic Causal Inference" 2026 minimum entropy exogenous 2025 causal Kocaoglu entropic undercomplete
~~~
