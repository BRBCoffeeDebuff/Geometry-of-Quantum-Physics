# 32B · How much arm information survives random attenuation?

28 December 2026 UTC · [Source c531e3a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c531e3a91ddf0c2b9c04f5a9afcc305980f0618a) · [Equal-field loophole](pair.md)

Can a known distribution of local wave transformations bound the single-report probability of classical receivers whose responses to fields are completely unknown? For a given launch condition on all common classical variables before two independent private optical changes. Assume no signalling between stations. Bound how much the two possible local input distributions at each address differ in total variation. Compare continuous loss and a finite control menu, keeping light lost in the comparison. Use the simplest setting that leaves a detectable signal.

## Originality check

* [Sperling et al., PRL 118, 163602](https://doi.org/10.1103/PhysRevLett.118.163602), [Eqs. (1)–(2) and supplementary section on asymmetric data](https://arxiv.org/pdf/1701.07640), give the balanced, identical multinomial response argument. [Bohmann et al., PR Research](https://doi.org/10.1103/PhysRevResearch.1.033178), Eq. (4) and Appendix, allow different monotone detectors. [32A](pair-protocol.md) lists the earlier two-thirds, correlation and experimental anticorrelation results. Here the receivers may share classical noise and use arbitrary, even nonmonotone, functions of a single local optical input. The new restriction is independent, private randomization conditional on the common past.
* [Probing free-space quantum channels with laboratory-based experiments](https://arxiv.org/pdf/1702.04127), manuscript Eqs. (1)–(3) and §II B, uses discrete attenuation data to model fluctuating transmission for specified measurements. Here physical losses are independently selected on each arm. We need worst-case distinguishability before any unknown measurement. Check whether discretization preserves that property.
* [Den Hollander, Probability Theory, The Coupling Method, lecture notes](https://mathematicaster.org/teaching/lcs22/hollander_coupling.pdf#page=15), Theorems 2.4 and 2.12, give the coupling inequality and maximal coupling. Use half the variation norm there, i.e. the supremum difference of event probabilities. Directly applying the previous result to coupled potential inputs is a baseline. The remaining question is the sharp ceiling when the two physical draws are actually independent.
* Search covered detector-independent later work, classical alternatives, distinguishing paths, fluctuating attenuation, exchangeable response bounds and noisy binary comparisons. Prior references were followed through 32A and the detection papers. Some search results concern different uses of random modulation and were excluded. No exhaustive novelty or publication claim.

## Comparison before running

1. Uniform ordered distinct receivers. Use $m=2,3,4,5,6,8$ including held-out 5. Test conditional total variation caps $0,.05,.2,.4,.5,.65,.8,1$ and held-out .33. Maximize exactly-one probability allowing arbitrary classical fields, common seeds and local responses, with no dependence on partner. Compare an analytic result or finite algorithm against direct vertex enumeration in small arrays and an independent numerical method. Target $10^{-9}$ for identities, $10^{-6}$ for numerical optimizations. Keep the simpler coupled bound as a comparator. Break the assumptions with non-private controls, an extra mode and discrete steps.
2. At each station assume a trusted single waveform and passband, either both roles dark or conditional incident powers with absolute log ratio at most .024 before randomization. Independently randomize each arm's phase uniformly around the circle and its **log power loss** uniformly from zero to .12 in natural logarithmic units. Unknown incident brightness. Check continuous, discrete and common settings. Account for the source, instrumental recovery and all unused ports as in 32A. Do not infer conditional overlap just from mean power.
3. Repeat 32A's number mixture, optical comparison and four-station test with the added losses. For the quantum alternative use a nominal balanced splitter and fixed .80 efficiency before added loss. Use dark probability .0001, exactly 16,384 fresh launches, seed 3202001. Reject only at exactly-one frequency above .70, allowing total residual systematic error .010 on the score. Require size below 1% against the new bounded classical family and miss below 5% for the specified source. Compare a coherent source, an optimal classical strategy and a deliberately broken apparatus. Use 99% simultaneous count checks. If insufficient, keep the failed design.

## Search ledger

~~~text
n6615  beam splitter single photon classical wave anticorrelation random attenuation phase scrambling amplitude mismatch distinguishability arbitrary detector responses heralded nonclassicality classical threshold
n6616  single photon nonclassicality witness randomized optical attenuation transmission fading untrusted detector pair click efficiencies classicality robust arbitrary threshold routing
n6617  optical classical light spatial mode filtering speckle scrambling random phase loss input port distinguishability overlap nonclassicality single photon beam splitter
n6618  probability total variation common part maximal coupling under translations uniform distribution log scale random attenuation two detector distinguishability randomized gain calibration
n6619  finite exchangeable Bernoulli anticorrelation independently misclassified observations signed binary arbitrary difference pair correlation minimum conditional expectation fixed mismatch bound
n6620  Sperling multidetector sub-binomial detection independent quantum light arbitrary detector splitting imbalanced unbalanced loss mismatch multiplexing common click statistic nonideal nonidentical detectors
n6621  sampled without replacement receivers anticorrelation optical detection label mismatch arbitrary bounded differences max cut two colors independent random flips Specker noise bound contextuality
n6622  photon noise beam splitter classical anticorrelation threshold detection random attenuation polarization insensitive randomization first order mode match phase space classical optics
n6623  classical random field balanced splitter threshold detectors anticorrelation dark port fields vacuum fluctuations detector model classical optical single photon 2026
n6624  maximal coupling total variation probability common density overlap 1 maximally coupled theorem lecture notes Lindvall
n6625  random loss variable optical attenuator free space quantum channels laboratory measurement transmittance simulated photons Semenov Tatarskii 1702.04127
n6626  classicality detector independent verification of quantum light sufficient conditions detector response identical nonlinear detector splitting Sperling Bohmann 2025 detector agnostic nonclassicality imbalance
n6627  threshold detector model anticorrelation beamsplitter semiclassical single photon Grangier 1986 classical field vacuum La Cour single photon classical discrete detector
n6628  robust photon antibunching witness deterministic threshold detector model indistinguishable signals path label side information total variation optical attenuation randomizer
n6629  max cut complete graph two role independent noisy inputs exact disagreement probability uniform distinct pair binary channel bounded total variation distance game
n6630  experimental single photon verification detector response monotone arbitrary devices multiplexed nonclassicality detector agnostic 2026 asymmetric channels calibration
~~~
