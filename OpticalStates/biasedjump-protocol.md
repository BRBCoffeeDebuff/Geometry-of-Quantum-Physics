# 59C · What changes when a path is more likely?

31 December 2026 UTC · [Source a92d193](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a92d1931e1d881ce74e7cee94b7a8b2b5e9b4089) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Take a known input share $p$, diagonal nonnegative report amplitudes, and a prescribed relative coherence $C$. Minimize the expected squared change in that share. Is revelation with probability $1-C$, and no change otherwise, still optimal? Can the minimizing terminal laws be realized at every sampled time by the same sequence of probes? Compare with keeping a single unadjustable meter across inputs. Use the leading action from [59A](jumpcost-proof.md) and the share calibration from [59B](fairscale-proof.md).

## Closest work

- [Jaeger & Shimony, Phys. Lett. A 197, 83–87 (1995), first procedure](https://doi.org/10.1016/0375-9601(94)00919-G) generalize Ivanovic, Dieks and Peres to unequal priors. They maximize the chance of an error-free conclusive report for two pure states. Publisher abstract checked, [Feng, Duan & Ji, Eq. 35 and discussion](https://arxiv.org/pdf/quant-ph/0506021#page=6), [PRA 2005](https://doi.org/10.1103/PhysRevA.72.012313), give a later fidelity bound. We count the information in inconclusive answers as well.
- [Katz, Samorodnitsky & Kochman, IEEE TIT 2024, Theorem 2 and Lemma 1](https://arxiv.org/pdf/2311.02366#page=9), [DOI](https://doi.org/10.1109/TIT.2023.3333414), treat the exact binary posterior geometry. Part 1 minimizes remaining quadratic uncertainty. Part 2 gives a three-outcome probe for concave-admissible costs under their restriction on skew. Here **maximize** remaining quadratic uncertainty at fixed mean overlap, including highly skewed priors. Track any overlap with the known unambiguous probe explicitly. See also [39P](pilot-protocol.md) on the opposite objective.
- Screened pure-state discrimination, extremal divergences and continuous optical implementations, following the two prior-work chains via indexed text. No exhaustive citation coverage or claim of priority. In particular an existing optimal receiver under another loss is still an existing receiver.

## Comparison before calculation

Use the same pure amplitudes and measured coherence ratio for a binary Bayesian calculation, a diagonal quantum implementation and a proposed physical display. Include $p=0.7$, the reverse input and the equal limit. Hold out 0.93 and a nearly certain input. Test both sides of any transition. Compare with an independently optimized grid at fixed mean and overlap, refine the grid, and test conditional probabilities, phases, signs, absorption and time composition to $10^{-9}$ for exact identities. For an adjustable device include the cost in assumptions of knowing $p$. Only visibility and the conditional display or path report are accessible.

## Queries

~~~text
1 site:arxiv.org quantum unambiguous discrimination two pure states unequal priors Jaeger Shimony regime two stages formula failure discrimination posterior max confidence
2 site:arxiv.org minimum information binary pure states optimal measurement posterior variance Bhattacharyya coefficient nonlinear costs concavity Chefles Fuchs Levitin
3 site:arxiv.org fixed Hellinger affinity minimum chi squared discrimination skew triangular discrimination two point extremal binary variational distance Topsøe
4 site:arxiv.org optimal signal structure posterior probabilities minimum variance fixed expected square root posterior dephasing path distinguishability unequal priors mutual information
5 site:arxiv.org quantum binary pure states general cost functions optimal measurement posterior probabilities unambiguous Dolinar concave convex 2025 2026
6 site:arxiv.org continuous optimal unambiguous discrimination sequential measurement changing prior no click time Dolinar displacement pulse
7 Jaeger Shimony optimal distinction between two non-orthogonal quantum states 1995 unequal priors DOI solution formula piecewise priors unambiguous discrimination
8 site:arxiv.org unequal prior unambiguous discrimination pure states piecewise optimal failure probabilities prior probability η1 η2 two pure states 'Shimony' special case two
~~~
