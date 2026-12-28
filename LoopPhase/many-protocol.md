# 29P · Can many separate records leave interference?

28 December 2026 UTC · [Source 83a7bbf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83a7bbf974d00851e0e8c81adee5619374b6f7bd) · [Two-observer theorem](independent.md)

**Question.** Generalize the test to k simultaneously accessible reports independent given each of n uniformly chosen arrival slots. How accurate can the average report be at a required mean neighboring contrast C? Test the candidate of k translated optimal pointers, each having link overlap $C^{1/k}$. Try to disprove it starting at three. Determine the many-observer limit at fixed n, finite bounds, and what changes if an apparatus can compare nonadjacent pairs.

## What other work establishes

* [Ollivier, Poulin and Zurek, PRA 2005](https://doi.org/10.1103/PhysRevA.72.042113), [Corollary V.1, Eq. (14)](https://arxiv.org/abs/quant-ph/0408125), concern deterministic encodings of observables and the state after a measurement. [Brandão, Piani and Horodecki, Nat. Commun. 2015](https://doi.org/10.1038/ncomms8908), [Theorems 1 and 2](https://arxiv.org/abs/1310.8640), constrain typical reduced channels by a common measurement. [Ollivier, Entropy 2022](https://doi.org/10.3390/e24020277), [Theorems 1–3](https://arxiv.org/abs/2202.06832), treats objectivity in multipartite systems. The present goal is a guessing optimum at a measured contrast. We add conditional independence. A generic fragment theorem cannot establish this premise.
* [29N's literature record](witness-protocol.md) includes product environments, imperfect reports, and Feller et al.'s warning against inferring full independence from pairwise data. [Arora et al., preprint](https://arxiv.org/abs/2505.16889), Figs. 1–2, model measurements distributed over time. Here the arrival is one preparation label, with many observers of that one label.
* [Fuchs and van de Graaf, Prop. 5, Eq. (43)](https://arxiv.org/abs/quant-ph/9712042) give the classical total variation bound in terms of the square-root overlap. [Hunter, J. Appl. Probab. 1976](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/an-upper-bound-for-the-probability-of-a-union/092D711504BA968EF0D1D903A2685D60), abstract, describes the spanning-tree bound for a union. Apply the idea to the maximum of several label likelihoods. Weighted minimum k-cut is an established graph problem, e.g. [this SIAM article](https://doi.org/10.1137/0403007), abstract. Partitioning into indistinguishable groups is already a conventional coarse measurement.

Checked fragment distinguishability, protected subspaces, recording in time, the graph formulation, union bounds, multipath visibility, subsequent objectivity papers and cited antecedents. Open articles, manuscripts and indexed excerpts only. No claim to priority.

## Fixed tests and failure conditions

1. k is the number of observers, with **full** conditional factorization and arbitrary slot dependence. No inter-observer communication or side labels. Keep [29N's unconditional scoring](witness-proof.md) including misrouting, no signal and completed reports. Test exactly copied common answers as a broken control. Separate the fixed-slot limit from increasing the number of slots. Count mean success and the lowest individual success. Keep order, endpoints, exact integer thresholds and discontinuities explicit.
2. Try a single indistinguishable pair at $C=1/n$ for k = 3, including n = 8, 32, 64, 128 and 256. Test disjoint pairs and long groups. Seek a finite bound from a set of links with no cycles and a matching asymptotic construction. Include a leading finite correction if provable. Check a nonuniform graph of probed pairs against direct enumeration of the partitions, and stress-test with nonidentical records. Tolerance $10^{-8}$, exact combinatorics when possible. Compare the homogeneous model from [29O](independent-proof.md), direct product amplitudes, and the underlying classical guessing tables.
3. Primary comparison uses eight slots, eight reports and mean contrast 1/4. Compare two disjoint preserved edges with homogeneous resolution. For two independent preparations of the same random edge, measure the agreement of the two bright versus dark answers with independent quarter-turn phases. Use fair coins for genuine out-of-pair events. Size .01, power .95, calibrated bias .002 in the agreement probability under each device. Check a changed grouping, common drift and phase-only control. This tests whether the measured contrast is uniform, not which observers possess a record. Avoid attributing significance to other rows.
4. Explain the consequence for a physical recording surface, the role of the measured comparisons and what is still required before a stable event, a minimum-time route or a fixed transfer follows.

## Search ledger

~~~text
m4782  quantum Darwinism branching independent environment spin fragments large N decoherence visibility redundant records orthogonal pointer subspaces imperfect discrimination Zurek
m4783  quantum Darwinism redundant information preserved quantum coherence between indistinguishable pointer states degenerate observables coarse grained projectors decoherence free subspace branching multiple observers
m4784  environment observed by many observers classicality theorem Brandao Piani Horodecki error number fragments information disturbance guessing probability objectivity convergence rates
m4785  wave particle duality many detectors interference collective multiple independent paths observer guess conditional independence product records complementarity phase transition macroscopic observers
m4786  many repeated weak quantum measurements nonuniform pointer information efficiency limiting decoherence channel projective coarse grained observable superselection equivalence class measurement discrimination
m4787  total variation bound optimal multiclass guessing uniform distribution tree spanning tree path conditional distributions Bayes success Dobrushin contraction distance maximal leakage mechanism covering
m4788  min error state discrimination upper bound optimal spanning tree trace distance multi hypothesis Bayesian classification success graph total variation
m4789  optimal path knowledge partial which-path measurement incomplete decoherence remaining indistinguishable paths Hilbert subspaces multipath visibility distinguishability coherent groups 2026
m4790  quantum Darwinism asymptotic independent environmental states frequency redundancy approximate objective observables pointer record agreement measurement structure 2026
m4791  multiple observers decoherence product constraints fragments fidelity identify coarse grained states environment pointer spectrum broadcast upper bounds trace norm fidelity asymptotic convergence many observers rates
m4792  infinite environment multiple observers redundant records product states fidelity pair probability fixed visibility monitoring quantum Zeno weak interactions many observers information in fragments Zurek 2025
m4793  multipath slit complementarity wave-particle duality predictability optimal discrimination squared visibilities d path clustering visibility unequal fringe incoherent subgroups 2026
m4794  Hunter Kounias spanning tree bound union probabilities upper pair intersections Worsley homogeneous union tight maximum tree
m4795  Bayes error lower bound pairwise minimum overlaps spanning tree Kounias Hunter multiclass multiple hypotheses upper correct classification probability maximal overlap
m4796  multiple quantum hypothesis testing upper success probability weighted spanning tree pairwise trace norm minimum error discrimination outcomes Helstrom Qiu
m4797  zero fidelity trace distance Fuchs van de Graaf classical Bhattacharyya coefficient variation upper equality inequality 1999
m4798  decoherence free subspaces degenerate pointer states product conditional environments coherence overlap equivalence classes quantum Darwinism collective measurements product markers
m4799  fragment size tradeoffs visibility macrofraction multiple product records Quantum Darwinism objectivity many observers optimal probability all copies coarse graining critical scaling quantum information 2026
m4800  emergence objectivity asymptotic spin environment product conditional fidelity decay pointer measurement collective emerging observables strong quantum darwinism redundant coherent subspaces bounds Korbicz
m4801  graph minimum k cut maximum connected components after edge deletions weighted graph Goldschmidt Hochbaum exact fixed k algorithm min k-cut
m4802  partitions collective decoherence optimization graph cuts partial decoherence interference graph network dephasing sharp bound quantum coherence distinguishability objectivity independent copies
m4803  quantum coherence on graph partial interference incompatible measurement information disturbance edge constraint equal guessing probability many observers graph cut
m4804  product distributions conference guessing probability bound decision tree total variation divergence spread spanning tree extremal hypothesis testing complete graph 2026
m4805  binary quantum states Fuchs van de Graaf inequality Theorem inequalities maximum binary discrimination exp fidelity classical Bhattacharyya arxiv quant-ph 9712042
~~~
