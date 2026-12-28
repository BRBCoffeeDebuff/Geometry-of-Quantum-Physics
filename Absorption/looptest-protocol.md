# 30U · One-way response and minimum-cost histories

28 December 2026 UTC · [Source 69ecf16](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/69ecf1678dfe8cfbdb06e445bccd1e0c5d7ca690) · [Three-setting test](bias.md)

## Screen and claim

Allow completely arbitrary costs for entire histories, even random correlated costs for each possible pair. The only use of two independently swept controls x,y is to lower the cost by x for an early mark and y for a late mark. Can a single global minimum make the early probability independent of y while allowing the late probability to respond to x? Test measurable finite differences including ties. Check exactly where an apparatus can fall outside this assumption.

* [Shi, Shum and Song, manuscript](https://arxiv.org/abs/1604.06145), Definition 1, Proposition 1 and Lemma 2.1, give cyclic monotonicity of choice probabilities and the gradient of the expected optimized value, citing Rockafellar, Convex Analysis ch. 24. Their gradient statement uses continuity of the error distribution. [Ouyang et al., preprint](https://arxiv.org/abs/2306.04135), Eq. (2.1), write out the four choices of two binary indicators with possible interaction. Treat the underlying optimization inequalities as established. Here the binary indicators are observed marks at different times, and tie handling must be explicit.
* [Vignale, Phys. Rev. A](https://doi.org/10.1103/PhysRevA.77.062511), [Eq. (2) and following text](https://arxiv.org/abs/0803.2727), states the conflict between a putative symmetric second variation and retarded response, then repairs the variational formulation. [Galley, PRL](https://doi.org/10.1103/PhysRevLett.110.174301), [discussion of Eq. (4)](https://arxiv.org/abs/1210.2745), explains time symmetrization in a single-path action and develops a doubled formalism. Do not infer a general prohibition on causal variational physics. The proposed minimum is over actual reported bits. It is stronger than stationarity of action.
* [30S](routes-proof.md) and [30T](bias-proof.md) motivate a test beyond a particular metric. Consulted later work on controlled histories, convex choice, symmetry and response. Some searches only returned abstracts. No priority claim.

## Frozen comparison

Use a causal two-mark benchmark. Early A is Bernoulli x. With probability .75 forward the early result unaltered to the second reader, otherwise draw late A independently with probability y. Compare the same prepared two-bit readout law with ordinary classical memory and an ideal two-level quantum instrument. Neither is asserted to implement physical cost shifts. x,y are dimensionless, scanned on the unit square in independently reset trials. Scope of the inference requires identifying these inputs with additive rewards in the candidate representation.

* Try every pairwise comparison then a counterclockwise square broken into five equal segments per side starting at (0,0). Sample one oriented segment uniformly per block. Use the settings at its start. Score the measured bit of the coordinate being changed times the sign of the change. This is a virtual comparison across blocks. Independently try mesh widths 1, 2, 3, 4, 8, 16, 32, 64 with 7 held out and copy probability .43 held out. Compare a discrete hidden cost ensemble with ties, a forward update, a broken readout and a setting-dependent hidden interaction. Check inequalities by direct optimization and integration by finite differences. Compare the causal forecast with density matrices and sampling. Exact targets $10^{-9}$ and 99% simultaneous simulation coverage. Ties and the mesh limit need proofs.
* One planned comparison, 8,192 independent blocks. Score at least 512 challenges the fixed-cost family if adverse mean error is at most .015. Require size below .005 and power above .95. Allow the 30Q source and flag errors in an optional optical implementation. No discarded records. Report the extra calibration needed to interpret a knob as a reward. Compare with the case of separate optimization at the two times. No other confirmatory statistic.

## Search ledger


~~~text
m5646  random utility discrete choice probability gradient of surplus Williams Daly Zachary theorem symmetric substitution effects additive price shocks cyclic monotonicity welfare demand integrability
m5647  revealed preference quasilinear utility welfare random utilities discrete demand integrated symmetry cross price probabilities rectangle sign reciprocity indicators finite differences convex envelope
m5648  quantum arrow of time variational principle reciprocity impossibility causal unidirectional response symmetric action Hessian physical limit history initial value Kubo Schwinger Keldysh Galley causality problem
m5649  time dependent density functional theory causality paradox symmetric second derivatives action causality Vignale van Leeuwen inverse response retarded advanced maps
m5650  no retrocausality future boundary quantum history minimization reciprocal susceptibility symmetric mixed derivatives maximum utility dynamic discrete choice causal process cyclic monotonicity
m5651  causal decision systems additive random utility dynamic sequential choice forward looking revelation intertemporal preference independence regularity cyclic monotonicity effects future prices
m5652  nonreciprocal forces integrability Maxwell relations static susceptibility potential game response gradient unidirectional interaction finite loops experimental work reciprocity constraints
m5653  stochastic discrete choice data cyclic monotonicity tests cross derivatives panel multinomial random utility nonparametric identification finite sample threshold response 2026
m5654  closed time path causality variational histories action minimization temporal causal order measurements probability two time interventions quantum no backwards signalling 2026
m5655  classical field holographic boundary data Dirichlet to Neumann reciprocity causality variation optical Lorentz reciprocity theorem causal Maxwell Green symmetric retarded time domain
m5656  Shi Shum Song multinomial choice models cyclic monotonicity conditional moment inequalities social surplus random utility integrability gradient discrete alternatives theorem Rockafellar 2018
m5657  random utility models Williams Daly Zachary symmetry gradient probabilities choice welfare discrete choice convex analysis Fosgerau Melo Zhou McFadden envelope theorem
m5658  Galley classical mechanics nonconservative systems initial value doubled paths 2013 retarded equations time symmetric equations integrating out oscillator perturbing response
m5659  binary discrete choice two goods bundles cross partial symmetry Slutsky symmetry demand integral prices rectangle substitutes complements identification random quasilinear convex gradient testing discrete choices inequality
~~~
