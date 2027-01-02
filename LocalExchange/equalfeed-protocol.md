# 67H · How often can equal waves pay a whole sequence, and can one surprise probe test the bill?

31 December 2026 UTC · [Source 0f53f03a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0f53f03aa8b59af9df5a74d89f6db4afa8cb3557) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Extend the [two-gate criterion](bothlight.md) to a whole direct history. One pair, either lamp may mark alone or both may stay silent. Use one unit for a paid mark and capacity $K$ for each local store with free disposal, simultaneous income and settlement, initially full. If the waves could always cancel, the energy arriving at the two lamps would be equal on any given gate. Let the common amount vary arbitrarily, including dependence on all intended outcomes. Minimize the total needed on one arm. Ask whether this minimum also bounds the two-output interference test when cancellation is incomplete. Determine the exact efficiency threshold under **block-average**, not per-time, energy normalization.

* [30Q, independent fair payments](../Absorption/balance-proof.md) already computes the reflected-walk correction and its fractional-width interpolation for complementary fills on a fixed-total pair with costly transfers. [Ghomrasni and Łochowski, Theorem 4 and Theorem 8](https://arxiv.org/pdf/1311.6405#page=6), [Math. Methods Appl. Sci.](https://doi.org/10.1002/mma.3077), treat minimum total variation in a corridor. [Bednorz et al., Definition 2.1 and Theorem 2.2](https://arxiv.org/pdf/2312.05570#page=3), revised preprint, study crossing counts and local times. Treat the corridor, reflection and variation results as prior. [67E](tiltbudget-protocol.md) covers related finite batteries, minimum-cost flow and the distinction between spending externally and splitting a pulse.
* The new question is about **common variable illumination**, not energy exchanged between stores. A single randomly located check of the incoming fields must refer to the same history as the direct test up to that gate. [67F](twodark-protocol.md) and [67G](bothlight-protocol.md) screen the optical and causal comparisons. Further searches included broadcast charging, identical replenishment, interval scheduling and random walk storage. No inference of priority from these searches.

## Before the runs

Compare minimum common energy from a record, a direct continuous linear program, exhaustive small histories, and a finite-state law at $K=0,1/2,1,2$, holding out $.75$ and $1.25$. Check $\eta=0,.5,.9,1$ and held-out $.8$. Also test alternation, repeated identical marks and blank gates. Compute finite and asymptotic thresholds for the ideal independent, fair exclusive-mark law with mean total energy one per gate averaged over the whole block. Check $n=2,4,16,64$ and a longer limit, absolute deterministic tolerance $10^{-8}$, keep boundary corrections. Try to break the price identity by changing a resource assumption.

Primary comparison uses 16 gates and half-unit stores. In half the blocks read all flags directly. Otherwise choose a uniform gate at which to mix and stop, keeping the entire past, including empty gates. Conceal all future choices. Count doubles conservatively as no credit, keeping the flags. Award twice the per-gate minimum common input on all-direct blocks. Subtract twice [67G's monitor charge](bothlight.md) on probe blocks. Both classes include every trial. Reuse the 67G number mixture .005, .99, .005, independent path noise, false event probability .0001, .95 mixed detection, and the corresponding lower meter response hypothesis. Take .90 direct efficiency and .988 contrast, the failed control in 67G. Check .95 contrast, efficiencies .5 and .97, the earlier two-gate case and one-unit stores. Require agreement by independent calculation and simulation. Reject the finite-store alternative above .035 with total absolute adverse bias .009. Use 1,500,000 independent blocks and seed 67008. Report the conditional risks, how to account for time and energy and the effects of a leaked switch.

## Search log

~~~text
site:arxiv.org "truncated variation" two-sided Skorokhod map reflection taut string finite Markov chains expected renewal random walk two barriers interval additive variation
site:arxiv.org random walk expected truncated variation IID Bernoulli simple symmetric walk uniform distribution renewal hitting threshold
site:arxiv.org discrete minimum total variation path approximation oscillation interval partition corridor stochastic positive variation finite storage discrete truncated variation random walks
site:arxiv.org energy harvesting multicast replenishment batteries "common" charging energy broadcast battery size two sensors demand minimal greedy common transmission
site:arxiv.org common inventory simultaneous replenishment optimal order equal quantities two locations battery charging finite battery broadcast energy minimum cost
site:arxiv.org "interval scheduling" covering multicover maximum disjoint intervals lower bounds capacity optimal weighted packing total dual integral
energy harvesting battery sharing simultaneous energy transfer "broadcast" common charging policy minimum sum energy multi users optimal time varying demand offline batteries
site:arxiv.org minimum energy broadcast identical harvested energy battery constraints finite energy station multicast offline efficient
"truncated variation" random walk discrete stationary distribution rate reflection greedy minimum random walk 2026
site:arxiv.org optimal stopping reflected truncated variation threshold complementarity interference visibility finite energy budget time gate sequential records
~~~
