# 32Z · Before removing the infinite calibration

28 December 2026 UTC · Source [7afb4f5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7afb4f5cb4c34ec498ffe1d197d84b8a71ccb52c). Use the same incident electron and readout as [32Y](ramp.md). Can the finite set of harmonics 1 through 384 alone certify a single-rate and interference bound, allowing all higher transmissions to be arbitrary? First try the usual energy-tail argument, then count only the modes that are calibrated. Ask separately whether samples can upper-bound an unknown mean.

## Screen

* [Characterizing the performance of continuous-variable Gaussian quantum gates, Eq. (45) and Proposition 1](https://arxiv.org/pdf/1810.12335), gives the energy cutoff and state disturbance under a supplied mean constraint. Here the mean of the prepared ladder need not be known. The finite measurements are a single rate and an independent pair rate.
* [Bahadur and Savage, 1956, Theorem 1 and Corollary 2](https://doi.org/10.1214/aoms/1177728077), also discussed [in Huber-Robust Confidence Sequences, p. 5](https://arxiv.org/pdf/2301.09573), give the statistical obstruction behind rare tails. Use a direct discrete contamination argument for nonnegative integer grades.
* Ford, [Discrete Analysis](https://doi.org/10.19086/da.38090), [Theorem 1.3](https://arxiv.org/pdf/2104.12019), bounds joint binomial moments of counts of cycles in disjoint sets. It already supplies the mean and variance bound after independent marking. [Cantelli's inequality, Theorem 2.1](https://doi.org/10.1007/s11749-022-00844-9) supplies the one-sided tail estimate. Neither ingredient needs an optical postulate. The additional step is whether the estimate suffices for the **full spectral overlap** optimization, including coherent superpositions.
* Screened permutation statistics, energy cutoffs, distribution-free inference and finite-band detection. Follows the electronic amplitude and optical literature in [32Y](ramp-protocol.md). Indexed results, cited preprint sections and publication metadata only. The joint use of these known tools for the specific apparatus was not located. No assertion of priority.

## Prediction and failure criteria

Fix the 32Y nominal ramp and a weighted deviation of .001 on modes 1–384 only. Use the same .820 singles premise and .9 output efficiency. Keep all trials and the same rejection thresholds .824 and .09285 with .001 other bias and 524,288 independent samples per stage. Fail the extension if the finite-band argument does not certify at least .09685 coincidences per attempted pair for every independent vacuum collection profile. The upper band may equivalently be routed to a dump at the herald, so that downstream efficiency needs calibration only inside the admitted band. The claim excludes frequency conversion across the cutoff, number saturation and unresolved false heralds. Standard quantum theory predicts the same charge-sector probabilities. A classical field has no built-in particle decision.

Use exact rational comparisons, independent simulation by sequentially revealing cycles, a full count recurrence, and a control that collapses multiple counts into one. At and above grade 385 vary all higher-mode transmissions between zero, one, and a held-out irregular profile. Compare 192, 256, 320, 384 and 512 calibrated harmonics. Require finite recurrence moments within $10^{-9}$. Seed 3226000. Model separate calibration as independent Bernoulli probes. Try 400,000 per nominally deterministic channel, requiring no failures, and one million for each of the seven partial settings, with a simultaneous .001 false certification budget. State how much data that would cost. These are proposed checks, not measured performance.

## Search ledger

~~~text
n7016  uniform permutation variance cycles of prescribed lengths Turan Kubilius inequalities Ford factorial moments number of cycles in interval weighted cycle marking
n7017  Ewens uniform permutation count subset of cycle lengths negative dependence variance bound mean factorial moments inequality finite n counting long cycles
n7018  energy constrained diamond norm infinite dimensions continuity high energy cutoff quantum state gentle measurement energy test photon number finite calibration outlier rare event
n7019  confidence limit mean nonnegative unbounded distribution Bahadur Savage theorem no finite upper bound finite observations rare outliers
n7020  quantum source certification photon number statistics truncation errors finite bandwidth detectors dimension bound energy tail photodetection squashing homodyne
n7021  one electron chiral edge finite band measurement high harmonics threshold photons leakage count purity variance random permutation currents
n7022  Bahadur Savage impossibility theorem upper confidence mean unbounded finite mean nonnegative distribution large data testing mean proof
n7023  sharp one sided Cantelli inequality integer valued random variable discrete quadratic majorant mean variance one sided bound Pr(X≤1) factorial moments
n7024  finite-size photon number tail energy test general continuous variable quantum systems dimension reduction cutoff gentle measurement analog photon measurement bandwidth calibration
n7025  Bahadur Savage nonexistence certain statistical procedures nonparametric problems 1956 Theorem 1 Corollary 2 DOI
n7026  one-sided Chebyshev Cantelli inequality variance sharp upper tail arxiv theorem probability inequality Cantelli
~~~
