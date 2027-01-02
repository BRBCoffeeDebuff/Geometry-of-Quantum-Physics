# 77V · How much misalignment and loss can a clock versus interference test tolerate?

1 January 2027 UTC · [Source ca50e569](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ca50e56901663a5444672d290a5ba392d4aedcf3) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

For the two choices in [77U](eightparts.md), model actual delays before an ideal equal mixer, all light collected, with a possible constant phase shift in each input and known transmission factors relative to the clock path. Remove the premise that the measured bright and residual actions estimate those of a lossless, perfectly aligned input. Bound action in short time intervals directly from **actual** sorter outputs. Test whether shortening the accepted gap by the maximum spread of delays protects arbitrary pulse shapes, and whether deliberately attenuating the timing arm can help. Test necessity in the worst case. Look for failure with unknown modes and dispersion.

## Originality and scope

* [Foucart and Liao, Theorem 1, Eq. 9 and footnote 1](https://arxiv.org/pdf/2401.11112#page=4), [Journal of Complexity 2024](https://doi.org/10.1016/j.jco.2024.101841), give the sharp quadratic bound over two centered ellipsoids. Apply with observation kernel the whole space, normalized bright and residual maps and interval restriction for the target. Infinite-dimensional applicability needs their stated lower bound. This already handles the calibrated operator optimization in principle. The work here is a direct optical specialization and its failure cases. See also [38G](../OpticalStates/binary-protocol.md), [earlier S-procedure exactness, Theorem 1](https://arxiv.org/pdf/2310.09677#page=4), and [77U's projection screen](eightparts-protocol.md).
* [Green Machine Fig. 1c and p. 6, paragraph on internal losses](https://arxiv.org/pdf/2310.05889#page=6), [published](https://doi.org/10.1038/s41467-025-59107-4), discusses around 20 dB net loss in the GM4 system and a future target below .4 dB per stage. A communication rate with loss backed out cannot certify action on each individual launch. It is important to retain the loss in both choices and count silent launches. Followed literature on projection estimates, temporal stacking, Green Machine receivers, and detector mismatch. Open versions and indexed excerpts only. No priority assertion.

## Frozen comparison

Use the .12 microsecond payment allowance and two arm scores of 77U. Test spread .010 microseconds, phase spread .05 radians, equal check transmission .82 and timing transmission .85, through a single effective optical path per slot, without frequency filtering or clipping. Use exactly the original check readout thresholds, with good passes implying at most 2.30 and .11 units at actual outputs. Set the reported gap cap to .75, other timing gates unchanged. Keep .79 efficiency after transmission, .04 recovery and .01 jitter. Include all false successes under the payment model and damaging events under the quantum reference in .015 per branch per launch, conditional on the past. Count leakage into residual outputs under the reference against this budget. Use .001 sampling risk and .001 joint calibration risk, 200,000 launches, .95 target. Other settings are sensitivity checks only. Account for tests 77S–V.

Derive the allowed loss ratio, separate branch risks and predicted reference leakage. Generate held-out shifts and phases, compare direct optical propagation with an analytic bound for the uniform reference, test arbitrary grid fields, a burst near the forbidden length, and a missing output. Vary mesh and random sampling separately. Check probability calculations to $10^{-9}$ where exact. Seed 77022. No claim about performance in a particular laboratory.

## Search log

~~~text
pulse stacking Hadamard receiver temporal mode differential delay timing errors coherent combining interferometer robustness jitter pulse distortion time bins frame arbitrary pulses
sharp worst case signal concentration two quadratic measurements bounds Hilbert space S procedure dual Toeplitz Hausdorff Dines theorem quadratic forms infinite dimension exact two constraints
Landau Pollak position projectors signal uncertainty operator norm two ellipsoid intersection optimal recovery Hilbert space two quadratic bounds Foucart Liao
Douglas lemma range inclusion lower frame bound energy stable reconstruction Hilbert space subspace estimate partial measurements two quadratic forms kernel
site:arxiv.org two constraints quadratic forms infinite dimensional Hilbert space optimal recovery Foucart generalized trust region universal S procedure exact
"Radius of information for two intersected centered hyperellipsoids" theorem arxiv Foucart Liao exact theorem recovery dual
site:arxiv.org robust uncertain time slot delay error phase jitter pulse stacking passive coherent optical temporal Hadamard transform Green Machine synchronization detection 2026
site:arxiv.org "Green Machine" timing error losses visibility crosstalk interferometer Hadamard receivers delay unequal photon efficiency
optical coherent pulse addition temporal stacking tolerances arbitrary shapes loss bound pulse compress timing jitter mode sorter delay errors time energy concentration
"Radius of information for two intersected centered hyperellipsoids" published doi Foucart Liao 2026
site:arxiv.org Foucart Liao two centered hyperellipsoids intersections worst case inference 2025 follow-up three constraints
site:nature.com Superadditive communication Green Machine insertion loss dB temporal sorter delays detector calibration
matched attenuation both arms fair sampling loss balanced reference test detector time bins photon correlations threshold efficiency loophole optical measurements classical fields
energy budget concentration temporal interference loss balancing unequal paths Green machine pulse recombination port temporal quantum witness attenuate reference path
site:arxiv.org optical loss matched random basis trusted calibration efficiency mismatch time shifted pulse comparison quantum key distribution detector response
~~~
