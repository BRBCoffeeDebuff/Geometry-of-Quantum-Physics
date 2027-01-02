# 84N · Can tiny deposits at widely separated frequencies spoil the product law for repeated measurements?

2 January 2027 UTC · [Source c64033b2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c64033b2c741e301c2533125fc3d51aca0f1a68e) · [Plan](../RESEARCH_PLAN.md)

## Literature and claim before calculation

Assume a fixed, independently programmable configuration in repeated uses of the same [84K](sharingpair.md) transfer, including identical detunings, with fresh state preparations and independent readout conditional on it. Find the probability of $k$ different specified output labels in $k$ shots. Equivalently integrate a product of $k$ different continuous port fractions in the original model. The [large-share result](threemeters.md) alone cannot rule out a dominant contribution from many small tails.

* [Jansen, Ruskai and Seiler, Sec. III B, Lemmas 2–3](https://arxiv.org/pdf/quant-ph/0603175#page=6), [published article](https://doi.org/10.1063/1.2798382), provide the standard commutator inverse and integration by parts. The remaining need is a decay estimate at **each ordered spacing**, uniform over the other spacings, with a smooth separated center. [Earlier multistate screen](sharingpair-protocol.md).
* [The randomized measurement toolbox](https://doi.org/10.1038/s42254-022-00535-2), [discussion around Eq. (3)](https://arxiv.org/pdf/2203.11374#page=4), uses multiple records in a common measurement setting before averaging. [Review of photon correlations](https://doi.org/10.1016/j.physleta.2022.128059), [Sec. II](https://arxiv.org/pdf/2109.01437#page=2) gives the standard higher order correlation framework. Our use needs only independent preparations conditional on a common transfer, without bunching or a reconstruction of quantum purity.
* For the readout follow-up, [Benchmarking single-photon sources](https://doi.org/10.22331/q-2022-12-13-875), [§3.1.4, Eqs. (11)–(16)](https://arxiv.org/pdf/2112.11370#page=4) discuss deviations of individual patterns under detector imperfections. [Speckle comparison](https://arxiv.org/pdf/1211.5083#page=5), Fig. 4, concerns joint input beams. Searches include subsequent reports and random-channel memory. Selected manuscripts only. No priority inference.

## Protocol

For a triple product use 60/30/10, $k=m=3$, quadratic taper. Compute a limiting integral without a threshold, cutoffs 4, 8, 12 and mesh refinement. Repeat in the full model at 128, 512, 2048 by stratifying **all** score differences on their feasible domains. Compare to independent redraws, to the nonzero-threshold exponent and to the [two-state result](metervariance.md). Check a four-port tail, vary the largest gap at fixed small first gap, and retain failures of the earlier fixed-threshold argument. Require normalization to $10^{-9}$. Treat either meter products or repeated labels as separate readout models. No claim that a naturally occurring hidden preparation is automatically shared by two trials. A separate counter calculation must address actual losses and dark events.

## Search log

~~~text
site:arxiv.org repeated hidden variable shared randomness optical beam splitter two particles input correlation distinguishable photons Fock state binomial distribution output probabilities
site:arxiv.org random unitary shared classical memory noise channels correlations two uses repeated quantum channel correlated dephasing memory effect independent ensembles
site:arxiv.org intensity correlation classical fluctuating transmission speckle memory shot to shot two photons coherence second order random medium photon-counting speckle cross correlations
site:arxiv.org randomized measurements output collision probability purity independent copies same random unitary estimating overlap quantum protocol
"two copies" "collision probability" classical distribution estimator diagonal probability index of coincidence Simpson diversity
site:arxiv.org quantum optics photon number counter single photon input two sequential pulses dark counts dead time detection efficiencies anticorrelation beam splitter Grangier
site:arxiv.org Fock n photons same mode one input beamsplitter photon counting multinomial splitting probability multiple output modes quantum network
site:arxiv.org nonuniform adiabatic theorem commutator equation integration by parts gap Jansen Kato Avron Elgart bound
site:arxiv.org factorial moments intensity correlation light photodetection normally ordered loss invariant quantum correlations n photon coherent Fock
"randomized measurements" repeated same unitary collision probability overlap states purity Elben Eq protocol site:arxiv.org
site:arxiv.org multiported speckle single mode Fock input beamsplitter n parallel photocount bins multinomial detector multiplexed factorial moments
~~~
