# 69J · Can a swap expose a shared fluctuating price within the low pair?

31 December 2026 UTC · [Source b2fef0a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b2fef0a165d7d2f5a06d50b7ea349036999bbe8b) · [Plan](../RESEARCH_PLAN.md)

## Proposed change

Drop independence of the two low excitations in [69I](octavesign.md). Keep the sign preparation and conservation assumptions. Calibrate a single bounded score on the high branch against the doubled reading of one uniformly selected low member. On a separate setting use two independently prepared copies of the complete low pair. Exchange one randomly selected subsystem between copies, measuring the swap sign. Test whether the phase and exchange scores together force a common sharp payment, allowing arbitrary quantum correlations in each low pair. Try for a variance bound on the exponential score. Check dependence between repetitions and state mismatch.

## Nearest results

* [Mixed-state twin observables, §4, (8)](https://arxiv.org/pdf/quant-ph/0004085#page=5), [J. Phys. A](https://doi.org/10.1088/0305-4470/33/34/308), gives commutation with the marginal in the exact case. [Ozawa, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0501081#page=7), [Ann. Phys.](https://doi.org/10.1016/j.aop.2005.08.007), characterizes perfect correlation by the action of observables on the state. A pure subsystem is independent of the rest. These results already explain why perfect equality and local purity are sufficient.
* [Ekert et al., (2)](https://arxiv.org/pdf/quant-ph/0203016#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.88.217901), and [68W](trainpurity.md) use the exchange measurement with independent copies. For optical complications see [An optimized photon pair source, abstract and experimental setup](https://arxiv.org/pdf/1304.6635), [Opt. Express](https://doi.org/10.1364/OE.21.013975). [69I literature](octavesign-protocol.md) covers the energy comparison and [26M](../Fields/energy.md) already flags shared calibration. Search included interference, temporal correlations, local purity and variance witnesses. No priority claim. Accessible preprints and indexed results only.
* Remaining question is a direct finite inequality using the actual swap and sign observations under this coarse single-score calibration. Distinguish independent copies of a pair from an assumption on the two members.

## Planned tests

Compare the action of swapping one member on two purified copies with the difference of their bounded readings. Try unequal marginals, a perfectly correlated coherent pair, a mixture with the same local statistics, random complex pairs and perfectly correlated repetitions. Check exact finite matrices, a separate scalar bound and numerical refinement. Hold out local dimension five. Algebra $10^{-9}$, seed 69010, sampling within five standard errors.

One proposed certificate aims for pooled bounded variance below .020 with independently established absolute scale error at most .0002. For 350,000 independent sign trials and 20,000 independent two-pair trials, require at most three failures on each setting. Allow absolute bias .000001 and .00002 respectively, including losses. Target true failure ceilings .00005 and .001, false certification below .001 in total and miss below .005 at ideal response with adverse bias. Retain a failure of this design. These requirements concern a calibrated analogue, with no claim current photon experiments reach them.

## Search log

~~~text
site:arxiv.org "purity" "swap test" "variance" correlations two copies entanglement local observables separability approximate product pure state
site:arxiv.org "local purity" covariance correlation observable upper bound concurrence linear entropy connected correlations normalized pure bipartite states correlation maximal
site:arxiv.org quantum variance "swap" two copies coherence observable conservation variance Wigner Yanase skew information exchange purity commutator
site:arxiv.org quantum marginal local purity perfect correlation twin observables approximate predictability variance fixed energy additive conservation pure state entangled
site:arxiv.org approximate twin observables perfect correlations purity remote state preparation shared classical randomness energy assignments local covariance
site:arxiv.org classical quantum energy correlations "swap test" local entropy constraints pair energy fluctuations conservation two copies interference
site:arxiv.org quantum uncertainty relation purity subsystem local variance correlations convex roof law total variance two copies measurement quantum Fisher information skew information
site:arxiv.org "purity" "correlation" Hilbert Schmidt norm commutator operator paths variance distribution correlation two independent copies swap energy constraints
site:arxiv.org estimation intrinsic variance correlated sources swap energy measurements classical correlations Hellinger Bhattacharyya shared random variable quantum optical two copy calibration
site:arxiv.org equivalent "perfect correlations" "commute" reduced density operators twin observables Herbut Ozawa
site:arxiv.org source independence test quantum swap local purity photon pair Schmidt modes indistinguishability coincidence coherent superposition frequency entanglement
site:arxiv.org swap test "correlated" copies purity correlated sources failure tomography permutation symmetric estimate 2025 2026
site:arxiv.org Herbut "twin observables" commute with reduced density operator theorem
site:arxiv.org detecting entanglement two copies "swap" antisymmetric projection concurrence local purity Mintert Buchleitner
site:arxiv.org Hong Ou Mandel single photon purity normalized overlap two copies Tr rho squared spectral entanglement frequency purity source
site:arxiv.org variance difference correlation "purity" covariance upper bound concurrence bipartite local measurements entanglement correlators largest spin variance
site:arxiv.org "swap test" equality subsystem purity approximate independence two copies product test Harrow Montanaro product test probability
site:arxiv.org "two-copy" purity "correlations" quantum sources non iid independence swap test purity estimation failure 2025 2026
site:arxiv.org "purity" "correlation" triangle inequality bipartite observables equal outcomes source independence swap "variance" local measurement entropy uncertainty
~~~
