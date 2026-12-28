# 30N · A local field at each lamp and a common random source

28 December 2026 UTC · [Source acd7511](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/acd7511c73eab612b3e21ef389e7d5e7cc0d0b5c) · [Previous detector assumptions](triple.md)

## Claim to screen

Remove both the incident number law and the independent Poisson response from the continuous-wave candidate. A unit-energy field reaches m physical stations in fractions $p_i$ summing to one. Each station sees only its own calibrated input and an arbitrarily shared random seed independent of the chosen split. Can it reproduce, on all splits, one click at i with probability $\eta_i p_i$, no doubles, and the remaining weight on no click? Seek a necessary and sufficient efficiency condition. Keep local response completely arbitrary for necessity. Try complementary random thresholds for sufficiency. Test a robust count inequality with only pairwise equal splits. A detector receiving a path marker or a copy of the whole setting is outside this hypothesis.

## Screen

* [Liang, Spekkens and Wiseman, Physics Reports 2011](https://doi.org/10.1016/j.physrep.2011.05.001), [Theorem 6 and Eqs. (12)–(13), with erratum](https://arxiv.org/abs/1010.1273) already give the binary triangle bound 2/3 for a common assignment. Treat it as prior work. [Zhan et al., Optica](https://doi.org/10.1364/OPTICA.4.000966), [Eq. (4) and paragraph below](https://arxiv.org/abs/1505.06825), explicitly distinguish this from generalized noncontextuality with noisy measurements. Their sharpness parameter is different from a detector's efficiency. Our physical input choice varies across trials and there is a specified common classical field model. No conclusion about arbitrary ontological models follows.
* [Amaral et al., JMP](https://doi.org/10.1063/1.5024885), [Definition 8 and Eq. (22)](https://arxiv.org/abs/1710.01318), give the cut polytope of binary disagreements. [Siddiqui, Proc. R. Soc. A](https://doi.org/10.1098/rspa.2026.0596), [Eqs. (3.1)–(3.2)](https://arxiv.org/abs/2605.14395) treats a triangle of overlaps and visibilities with jointly diagonalizable tags. Here the data are click records with losses. [Dependent randomized rounding, §2, p. 6](https://arxiv.org/abs/0909.4348) records the standard convex hull of sets constrained by a matroid. Fixed-size sampling, the union bound with pair corrections and the opposite uniform pair are standard tools.
* [La Cour, Foundations of Physics 2014](https://doi.org/10.1007/s10701-014-9829-6), [pp. 1060–1061](https://arxiv.org/abs/2104.12801), discards zero and multiple threshold crossings. [La Cour and Williamson, Quantum](https://doi.org/10.22331/q-2020-10-26-350), [§3](https://arxiv.org/abs/2004.08749), describe amplitude threshold detection with selection. Keep all launches. A switched network that transforms random input fields differently in different settings need not admit the common local responses assumed below. [Note 20](../TemporalPaths/weights.md) assumed invariance of local probabilities. Here check the stronger condition of the same local response at fixed hidden state.
* Searches included recent work on lost outcomes, countermonotonic random variables, classical wave models, distributed selection, contextuality and optical tests. Several results available only through abstracts. No priority inference. The remaining task is to connect a finite family of locally identical pulses, heterogeneous efficiencies and one response law on the whole simplex. Any use of the result on a real apparatus must address indistinguishability of the *physical* inputs at a lamp.

## Frozen comparison

Compare a standard single excitation through a passive splitter, a particle sampled centrally, the project minimum with access to every gain, and the local wave hypothesis above. Include a local setting leak, a pulse-shape mismatch, postselection and unsynchronized detection as failed controls. Vary m over 2, 3, 4, 6 and 8. Hold out 5 and 9. Try uniform and unequal efficiencies. Test active pairs and random positive splits. Cross-check the proposed limit using unrestricted binary assignments and linear programming. Check exact calculations to $10^{-9}$, optimizer to $10^{-6}$, sampling separately at 99% simultaneous coverage. Do not rederive the known minimum race.

One planned four-station test. Select one of six pairs uniformly after the random preparation, send half the normalized field to each active station, and keep the other two dark. Record every bit and timestamp. Score +1 on a sole report at an active port, zero on silence, −1 otherwise. Compare with a source having .03 vacuum, .96 one and .01 two excitations in the same input mode. Use recovered independent counters with total in-window efficiency .75 and dark probability .0001 per station. Reject the stipulated local wave law at **1,240 points in 2,048 independent launches**. Allow .02 adverse expected-score error per side including imperfect isolation and drift. Require size at most .01 and power at least .95. Withdraw if the design misses either criterion or the physical error allowance cannot be supported. No other choice is confirmatory.

## Search ledger

~~~text
m5520  Specker triangle noncontextual anticorrelation three pairs probability 2/3 Liang Spekkens Wiseman binary responses perfect anticorrelation detector loss single photon
m5521  single photon beam splitter three detectors single clicks anticorrelation pairs triangle noncontextual single wave threshold local classical model loss detector contextuality
m5522  single photon three path interference exclusivity which way detector Specker triangle anti-correlations minimal contextuality operational equivalences optical implementation with detectors
m5523  correlated threshold random hidden variables Born rule exclusive single click two detectors beam splitter anticorrelated thresholds classical fields local models multiple paths threshold no coincidence
m5524  shared random thresholds distributed sampling single categorical outcome local probability only correlated sampling Bernoulli sum one dependent rounding negatively dependent sampling one item decentralized
m5525  subsets of detectors quantum measurement classical wave models local hidden variables threshold detection Born anticorrelation Khrennikov La Cour Wigner single photon multiple detectors
m5526  graph anticorrelation inequalities max cut complete graph contextuality cut polytope single photon odd cycle inequality detection loophole loss efficiency
m5527  multiple outputs one photon exactly one click Bell exclusion classical waves detector locally determined antibunching click locality single particle nonlocality space like detector no simultaneous clicks
m5528  multiple symmetric detector efficiency threshold independent set graph fractional chromatic number relationship contextuality no double click pairwise measurements Specker LSW operationally equivalent measurement
m5529  jointly countermonotonic uniforms partial range lower Frechet bound pairwise only one jump distribution threshold at most one event multinomial indicators d dependent random variables copula
m5530  two detectors local hidden variables classical field anticoincidence three beam splitter identical pulses noncontextuality Specker postselection complement thresholds no click
m5531  minimal number of parameters triangle contextuality pairwise exclusive outcomes detection loss unsharp noise perfect anticorrelation marginal equalities 2025 2026
m5532  "pairwise countermonotonic" mutually exclusive nonnegative variables atoms lower Fréchet bound sum probabilities necessary sufficient d variables theorem
m5533  "pairwise countermonotonic" stochastic representation with atoms mutual exclusivity d uniform random variables minimal dependence Bernoulli
m5534  Frechet Hoeffding lower bound mutually exclusive risks lower orthant distribution random vector pairwise countermonotonic Dhaene Denuit theorem equivalent sum tail probabilities
m5535  random thresholds splitting multipath experiments "single photon" all outcomes classical detector anticorrelation threshold detector beamsplitter Einstein 3 slits optimal local hidden variable single photon experiment
m5536  optical triangle experiment single photon contextuality "Specker" pair of paths single particle photonic shared random variable efficiency threshold one click
m5537  maximum cut complete graph inequality anticorrelation contextuality noncontextual polytope cycle graph triangle probability binary measurement pairs cut ratio 2/3
m5538  quantum triangle inequality odd cycle anticorrelation lower bound probability binary complete graph graph maxcut Boole conditions correlations 1962 eta contextuality missing outcomes
m5539  contextuality detection efficiency arbitrary number of paths single photon no enhancement graph inequalities Hardy triangle quantum optics 2025 2026 loss thresholds
m5540  paired detector responses complement random threshold uniform variable two beam splitters local model unbiased anticoincidence Born rule signal visibility detector threshold path probabilities
m5541  population sampling inclusion probabilities fixed size universal coupling pairwise Bernoulli negative correlation uniforms at most one success simplex multivariate stratified sampling systematic sampling random ordering
m5542  marginal probabilities randomized subsets size at most two uniform matroid independent set polytope sum at most k dependent rounding theorem Gandhi et al
m5543  threshold shared complement uniform probabilities click one exclusive detector noncontextual response detector efficiency bound single particle splitting local hidden-variable model multiple detectors 2/n
m5544  anticorrelation inequality probability exactly one selected pair active graph clique bound sum marginals pair intersections second Bonferroni Dawson Sankoff Gallot Kounias inequalities mutually exclusive events
m5545  classical wave threshold single detector random thresholds detectors correlated location singles no communication splitting beam outcomes proof probability threshold losses locality 2026
m5546  measurement contextuality single photon simultaneous double clicks no clicks suppression classical wave detector model contextuality dark counts three paths noncontextual Born 2026
~~~
