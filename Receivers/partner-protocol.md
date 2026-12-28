# 32C · Reread the receiver test with a partner clue

28 December 2026 UTC · [Source 555a4b5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/555a4b508e9f21d765b1c048d358bd1ce6c1e2cc)

**Reason for reassessment.** The [32B test](blur.md) assumes a station has just two possible input laws. [30N](../Absorption/locality-proof.md#when-doubles-are-possible) already gives the common-response comparison for a random pair. [30O](../Absorption/shuffle-proof.md#sharp-bound-from-the-four-site-geometry) already derives a sharp optical bound for a **partner-dependent** field with a penalty for doubles. [30P](../Absorption/noise.md) adds detector noise. These close internal precedents were missed during the initial 32A–B searches and located during the subsequent cross-check. The older studies take priority for these mechanisms and for the penalized design.

## Scope and external comparison

Keep the same four receivers, source, tolerances and fresh private controls as 32B. Permit the local field law to depend on the other address and the role. Bound the diameter of all such local laws at each station, conditional on the common past. Earlier work already supplies the affine vertex reduction. Apply it first to the original statistic and then to a penalty on double clicks. Determine if the 32B decision survives, retain any false positive, and compare the two readings on the very same physical apparatus.

* [External comparisons in 30N](../Absorption/locality-protocol.md), [30O](../Absorption/shuffle-protocol.md), [32A](pair-protocol.md) and [32B](blur-protocol.md) include the triangle, maximal coupling, passive randomization and anticorrelation. [Sekatski et al., Quantum 6, 875](https://doi.org/10.22331/q-2022-12-13-875), [§3.1](https://arxiv.org/pdf/2112.11370), use on/off statistics to bound single-photon probability under optical assumptions. [Fiurášek, PRA 109, 033713](https://doi.org/10.1103/PhysRevA.109.033713), abstract, treats two fixed outputs with unbalanced splitting.
* [Observable nonclassicality witnesses for multiplexed detection systems](https://arxiv.org/pdf/2603.06237), manuscript Fig. 2, Eq. (16) and following paragraph, uses identical click detectors on a uniform split and refers to an extension to nonuniformity. The present apparatus illuminates only a random pair and allows arbitrary prearranged detector responses to the local fields. Search included recent optical inequalities, graph bounds and changes of measurement context. Some sources available only in part. This is primarily an internal comparison, with no priority claim.

## Frozen comparison

Use conditional total variation diameter $d=.20$ across all roles and partners, independent local controls and no additional partner channel. Test the same random ordered pair out of four. Score a disagreement $+1$, neither 0 and double $-\alpha$ among the **two selected** stations. Keep the unselected records separately. The earlier theorem upper bounds this selected score at $\alpha=1$ by the two-site calculation before inactive penalties. Compare to $\alpha=0$. Derive the sharp dependence on $\alpha\ge0$ and compare the worst-case expectation gap divided by the score range with no systematic errors as a separate exploratory calculation. Test sensitivity to brighter pulses and larger $d$.

1. Enumerate response corners independently on the six unordered pairs for $d=0,.05,.2,.33,.5,.75,1$, held-out .27. Include $\alpha=0,.5,1,2,3$, held-out 1.25. Cross-check the two-role reduction, a physical optical adversary using fixed total energy with possible loss, and a solver or exhaustive test different from the analytic argument. Target exact probabilities $10^{-9}$ and numerical design $10^{-6}$.
2. Retire the 32B score as confirmatory for this relaxed model if its .70 cutoff is attainable classically. For a fresh comparison preselect $\alpha=1$ and cutoff .70 at 16,384 trials, residual mean bias .010 including switching, dark, recovery and selection error. Require size below .01, miss below .05 for the 32B nominal number mixture. Compare with the coherent source and the best classical strategies for both scores. Seed 3203001. Simulate all station bits, including unselected dark counts. Report 99% simultaneous prediction ranges and all partner marginals. Only the fresh fixed penalized score enters the new decision.

## Search ledger

~~~text
n6631  nonclassical light click detector witness asymmetric losses conditional multiplexed unknown arbitrary detector single coincidence tradeoff hyperplane optimized scores mismatched channels
n6632  Specker anticorrelation inequality forbidden joint outcomes loss noise tight bound contextual fraction adversarial errors detector contextual label dependence optimized score incompatibility
n6633  complete graph pair measurements binary outcomes classical with context dependent conditional response interval fixed common randomness contextuality by default minimum disagreement probability measurement dependence error assumptions
n6634  classical photon anticorrelation beam splitter discrete routed random detector pairs nonidentical uniform imbalance leakage efficiency loophole detection threshold 2026
n6635  anticorrelation witness single and double clicks robust to efficiency imbalance optimization nonclassicality heralded single photons detector independent unbalanced HBT Semenov Fiurasek 2026
n6636  contextual fraction with noise measurement dependence no disturbance robustness binary measurements response functions disagreement hidden states bounded dependence Specker pairs complete graph penalties
~~~
