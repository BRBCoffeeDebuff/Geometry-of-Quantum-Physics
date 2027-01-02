# 68B · Can an isolated source hide a split with half a unit in reserve?

31 December 2026 UTC · [Source 9acbc7b5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9acbc7b5ecdf814098559dd2dbe14522d83bef45) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim and earlier mathematics

Remove the product assumption of [68A](freshpulse.md). Allow a random, arbitrarily correlated program of optical states and initial detector variables chosen before **all** fresh settings. No optical feedback or new energy into a lamp except its current beam. Test whether the **ideal** independent sequence survives for the two fixed mutually unbiased bases of [67Z](bankswap.md), total initial usable energy at both receivers together at most half a unit. One incident and one locally paid unit every time, with no waste, deficits, other action or escaped energy. Each possible setting string must be served. The cumulative receipt at A modulo one fixes its remaining fractional energy. Check whether the histories compatible with that constraint enforce too much alternation. Do not extend the answer to loss or larger storage.

* [Thao and Güntürk, Eq. (5.3) and Theorem 5.2](https://arxiv.org/pdf/math/0308223#page=11), [ACHA](https://www.sciencedirect.com/science/article/pii/S019688580400106X), use a modulo-one transformation for sigma-delta quantization. That dynamics and residue accounting are prior. Here the choice of either of two possible optical fractions at each step produces a branching family of residues constrained to half an interval.
* [Budroni, Fagundes and Kleinmann, §IV Eq. (15)](https://arxiv.org/pdf/1902.06517#page=7), [NJP](https://doi.org/10.1088/1367-2630/ab3cb4), study finite-memory limits using temporal probabilities. Compare [67Z](bankswap-protocol.md) for optical detector memory, Bell memory and switched phases and [68A](freshpulse-protocol.md) for power and source independence. Here we bound stored energy, with no restriction on classical computing memory or its initial correlations. Searches include sumsets, quantization, online rounding, time correlations and subsequent work. No priority conclusion.

## Design before verification

Let $H$ indicate at least three homogeneous groups in the first 64 **disjoint** groups of four payments. Both AAAA and BBBB count. Let $L$ indicate ABA or BAB in the next three gates. Try proving $\mathbb E L\ge(5/16)\mathbb E H$. Suggested argument — before two setting histories have A balances separated by exactly half, each different fraction consumes some available interval width. After separation, check if the balance is a fair bit and classify every possible next launch. Compare to independent photons, with $\Pr(L)=1/4$ and $\Pr(H)$ from a binomial tail. Check whether dependence on $H$ invalidates any conditioning step. Do not exclude observed failures or use detection-conditioned probabilities.

For the exact model use mean score $(5/16)H-L$ above .034 over 6,000 blocks of 259 as the rejection condition, targets .001 false and .05 miss via bounded differences. Check setting leakage, the feedback rule of 67Z, zero storage, deterministic aims and splits, and invisible correlations including a common random seed. Keep the study distinct from a lossy physical test. Check all three-gate actions by direct complex propagation and short histories by enumeration on a rational grid with refinement. Use simulated independent blocks (at least 50,000 per case), seed 68002, five standard errors for comparisons, $10^{-9}$ for exact identities. Report which samples can actually be used and unresolved tolerances.

## Search log

~~~text
site:arxiv.org sumsets modulo one finite subset sums all in semicircle entire partial sums circle group inverse Kneser interval stabilizer arc lengths
site:arxiv.org "sumsets" circle subgroup intervals arcs diameters multiple sums on torus Kneser
site:arxiv.org quantization sigma delta finite state quantizer error bounded partial sums modulo 1 idle tones output correlation integrator single bit
site:arxiv.org Bernoulli i.i.d. source generated hidden Markov transition independent outputs stationarity lag autocorrelation finite memory ergodic
site:arxiv.org hidden detector memory accumulator one half energy interference two basis measurement single photon classical feedback absence temporal correlations
site:arxiv.org online rounding unit interval discrepancy non adaptive inputs rounding sums binary thresholds unsigned scalar quantization bounded discrepancy
site:arxiv.org sigma delta first order quantizer distribution quantization errors iid sequence circle rotation autocorrelations Thao Gray
"Ergodic dynamics in sigma-delta quantization" doi tiling invariant sets Yilmaz
"first order" sigma delta "modulo" first integrator quantization recursion residue Gray spectral analysis theorem
site:arxiv.org autocorrelation lag two temporal correlations dimension "memory cost" Budroni Kleinmann outcome sequences 2025
site:arxiv.org optical energy receiver unit costs exact independent sequences interleaving anti-persistent alternating processes pair three statistically independent renewal Bernoulli strings
site:arxiv.org classical single photon detector hidden memory temporal correlations repeat alternating output first order sigma delta temporal Leggett Garg measurement efficiency
~~~
