# 92U · Can an independent dark output constrain the average change of a detector's answer?

2 January 2027 UTC · [Source 7ccfae39](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7ccfae390779f17f8b041ba1531efd5fbefa37a2) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Replace [92T's uniform requirement](partnerclue.md) by a bound averaged over the prior state and the six sites on the range of each conditional response over its ten groups. Keep conditional independence of fresh responses and independent group choices. Compare with an alternative cost averaged over the 45 pairs of groups for each site. Find sharp ideal costs using the original [92Q](threeslips.md) score and a response table with a single variable site. Do not equate bounds on these two different averages.

Can interference of all ten routes to a given site on a fresh randomly diverted launch constrain either cost? Try [30P's private Gaussian field](../Absorption/noise.md) on signal trials and a monitor calibrated to give at least a specified chance of an alarm on optical differences. Include the extra clicks due to deliberately added light. Check how the result fails if the monitor paths or their gains depend on whether calibration is in progress.

## Originality screen

* [Dzhafarov and Kujala, Definition 1](https://arxiv.org/pdf/1604.04799#page=5), 2016 manuscript, use simultaneous maximal agreement for each subset of a binary connection. [Jones, Definition 5 and `4](https://arxiv.org/pdf/1906.02716#page=5), 2019 manuscript, examines hidden changes at fixed causes. [Abramsky, Barbosa and Mansfield, Eqs. (1)–(3) and Theorem 1](https://arxiv.org/pdf/1705.07918#page=3), [PRL (2017)](https://doi.org/10.1103/PhysRevLett.119.050504), use the least weight of a contextual part. The number of sites that change and the number of pairs that mismatch are different costs. Reuse maximal couplings, convexity and deterministic representation. See [92T screen](partnerclue-protocol.md) for conditional ranges.
* [Andersson, Curty and Jex, `II.C and Eqs. (10)–(11)](https://arxiv.org/pdf/quant-ph/0601130#page=4), [PRA (2006)](https://doi.org/10.1103/PhysRevA.74.022304), compare many fields at a balanced Fourier multiport. Eq. (3) gives the two-beam no-click comparison. Earlier [many-state comparison](https://arxiv.org/abs/quant-ph/0305120) and later [comparison amplifier](https://arxiv.org/abs/1404.4277) use related comparisons. Here one source feeds ten passive transfers on a calibration trial. Identity of those transfers across trial types is an extra premise.
* [30P, projected Gaussian bound and optical noise transformation](../Absorption/noise.md#how-much-can-a-hidden-shift-change-a-report) already supplies both laws. The difference sought is their combination with the two sharp finite-table costs and a monitor that actually samples the same prior. Searched earlier and later literature on coupling, contextual cost and optical comparison. Open manuscripts and public previews. No priority claim.

## Prospective decision

Fresh independent launches, randomly interleaved to the stated totals. Half empty and half two in one occupied mode. Signal trials illuminate a random triple equally. Efficiency .75 before independent additive circular Gaussian fields of .05 standard deviation per real coordinate at the recovered active ports. Then ideal threshold detectors and .0001 independent dark chance per gate. Keep all records. For the wave alternative this private displacement must reach every admitted mode with no side record. One mode per site for the main forecast. Hold out two and eight admitted modes to check the cost. Also examine zero displacement and .025 and .1 per coordinate.

On independent monitor trials choose a uniform site, split the same input into ten equal arms for its ten possible groups and interfere its ten fields at a balanced Fourier multiport before the private displacement. Assume identical linear path transfers to the corresponding signal trial, including station loss. A joint monitor of all nine orthogonal outputs has conditional alarm probability at least $1-\exp(-.8D)$ for total difference energy $D$ in units of one photon energy. Forecast independent combined monitor background $10^{-8}$ per trial with perfectly matched paths. Use *raw* alarm counts, including all missing monitor logs. Require comparison with a deliberately bypassed path, a leaked private displacement and a shape change outside the admitted space.

Use two million signal trials and twenty million monitor trials, .005 one-sided exact binomial upper risk on alarm rate and .005 Hoeffding risk for the range-one [92Q](threeslips.md) score. Charge .0003 adverse bias to each signal mean, minimum score on absent signal logs. Use the better proven bound from the same monitor confidence limit. Require .95 lower power at the forecast. State tolerance to undesired monitor alarms. All variants diagnostic only. No data have been acquired.

Independently check deterministic extremal costs by exhaustive reduced enumeration or integer optimization, reconstruct the full ideal law, compare Fourier propagation with the variance and pair distance identities, and compare analytic count forecasts to Gaussian radial quadrature with explicit routing. Require $10^{-8}$ absolute difference except for integer solver objective tolerance $10^{-6}$. Check small power and rare labels. Seed 92021 for synthetic mode tests. Treat the monitor as a trusted instrument with defined coverage, no independent action derivation.

## Query record

~~~text
contextuality cost average minimum number of measurements that change context deterministic hidden variables contextual fraction weighted context dependence contextuality by default
quantifying contextuality minimum number of contextual observables deterministic assignments contextual fraction contextual rank average number disturbed observables 2025 2026
site:arxiv.org minimum average number of measurements affected contextual fraction contextuality parameter dependence resources noncontextuality mismatch coupling variables context
coherent states comparison balanced beam splitter difference port no click overlap intensity identical modes phase Andersson Barnett Chefles universal comparator
optical contextuality calibrated repeated measurement difference interferometer control simultaneous routes setting error contextuality randomized independent noise measurement device mismatches
site:arxiv.org "canonical causal models" Jones hidden influences causal contextuality direct influence minimality probabilities mismatch connections noncontextual
site:arxiv.org "contextuality" maximal coupling sum probabilities unequal context connections binary all equal multimaximal coupling hidden variables minimum mismatch probability
site:arxiv.org interferometer optical coherent comparison Andersson Barnett coherent states dark port measurement difference squared quantum optical comparison 2025 subsequent experiment
site:arxiv.org repeated observables contextuality witness optical wave setting error dark port phase comparator calibration bound systematic leakage finite precision 2026
multiport comparison coherent states identical inputs symmetric subspace Fourier multiple actions Andersson Curty Jex dark detectors many copies comparison 2006 2025
site:arxiv.org compare multiple coherent states Fourier linear optics dark port all identical coherent lights unambiguous state comparison Andersson Jex 2006 2026
average parameter dependence contextuality hidden variable cost minimum sum mismatch contextual fraction coupling results minimum context dependent observables maximal connection 2026 2025
"Contextuality-by-Default 2.0" DOI binary 2017
"Experimentally realizable quantum comparison of coherent states" doi phys rev
"1906.02716" Jones hidden influences DOI
~~~
