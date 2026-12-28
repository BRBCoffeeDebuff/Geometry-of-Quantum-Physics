# 26Q · Concentrating a monitor on undecided trials

28 December 2026 UTC · Source [07fe2a5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/07fe2a5e295621d85f3c1ab6b11d96249f7b3d68) · [Continuous speed limit](watch.md) · [Independent schedules](deadline.md)

**Claim to test.** Fix all unread two-path channels from launch to be exponential dephasing. Among continuous nondemolition records, can an adaptive probe equal the strongest single binary probe at a chosen time? Compare finite mean integrated rate, mean peak rate and a uniform rate cap. Seek matching powers of the cap for the contrast shortfall. The observable is a difference of unconditional yes frequencies on the two definite inputs. No final measurement of the path is included.

## Closest prior results

* [Oreshkov and Brun, PRL 95, 110409 (2005), p. 2, the walk stopped at $|x|\ge X$](https://arxiv.org/pdf/quant-ph/0503017) already use the half log odds and opposite exits to implement a measurement with weak probes. [Varbanov and Brun, PRA 76, 032104 (2007), Theorem 1](https://arxiv.org/pdf/quant-ph/0701117) handle hitting probabilities in a continuous decomposition of more general measurements. Neither a weak implementation nor stopping when the evidence becomes strong is a novelty claim. [Wiseman and Ralph, Eq. 16](https://arxiv.org/pdf/quant-ph/0603062) also give the mean stopping work in the appropriate clock. The question here adds the *entire* unread channel curve and a fixed terminal time.
* The [measurement compatibility literature in 26N](choice-protocol.md#precedents-and-limits) bounds records by surviving coherence. [Huang, Zhao and Li, preprint 2609.31221, Theorem 1, Eq. 5](https://arxiv.org/pdf/2609.31221) already study peak feedback requirements at equal channel dynamics and reciprocal accuracy scaling. They vary Hamiltonian control of a multiqubit state ensemble under Pauli monitoring. Here measurement strength is controlled, there is no Hamiltonian steering, and the objective is a binary record statistic. [Liu et al., preprint 2607.09118, Eqs. 2–3](https://arxiv.org/pdf/2607.09118) study long-time impurity moments with detector loss and fixed-spectrum monitoring. [Jiang et al., PRA 102, 022612 (2020)](https://arxiv.org/abs/1910.02487) address qubit purification with inefficiency.
* [Ankirchner, Hobson and Strack, Bernoulli (2015), Eq. 6 and Theorem 1](https://arxiv.org/pdf/1306.3942) discuss finite, integrable and bounded embeddings by time change. [Campbell and Engelund, preprints 2607.20373, Theorem 3.2](https://arxiv.org/pdf/2607.20373) and [2608.12291, pp. 4–5](https://arxiv.org/pdf/2608.12291) cover binary posteriors and terminal absorbing martingales. Brownian exit times, the reflected heat kernel and Doob's maximal inequality are established. The issue here is the required *maximum local rate throughout each trial* under a prescribed curve of expected interference.
* Additional searches by receiver design, optical feedback, control strength, martingale embedding and terminal regularity followed references and later work. [Earlier m1864–80](deadline-protocol.md#additional-queries) form part of this screen. Some texts were available only as abstracts, snippets or preprints. I did not identify the exact lower bound for this objective and calibration. A priority claim would need a broader search.

## Predeclared comparisons

1. Keep the conditional quantum probe law of 26O with the instrument on each next interval chosen from the record so far. Keep the entire **unconditional** launch curve $e^{-t}$ in decay units. Use an equal prior to analyze the two labeled input experiments. Compare a constant strength, random schedules independent of the record, a stopped adaptive monitor and a single binary jump at the deadline. Use the same scalar yes contrast. Check missing probes, knowledge of the input, stopping without rescheduling, and a cap on every trajectory.
2. Attempt an ideal controller. Use a Brownian log-likelihood process in its intrinsic time, stopped symmetrically. Choose the physical time by the remaining mean coherence. Track all costs in dimensionless integrated measurement rate and peak rate relative to the reference, with no claim to joules. For a finite cap, switch at the first limiting rate and complete the required channel with ordinary dephasing. Score only using evidence accumulated before the switch. Seek a converse even for strategies that do not use these boundaries.
3. Primary deadline 0.5, cap 4. Hold out 0.15 and 1.5, and caps 2, 8, 16, 64, 256, 1024. At each case compare intrinsic killed-kernel series with image sums or finite probes. Test ceiling, restoration of the channel, probability, limiting power law and peak tail. Require independent continuum results within $10^{-9}$ and report finite-step errors separately. For a discrete realization use 16, 32, 64 and 128 probe steps per half-width. Refine time separately from sampling. Preserve any rate or clock mismatch. A finite-step instrument has discrete records.
4. The primary experimental design fixes two yes rates for the bounded adaptive measurement, uses 100,000 launches per definite input, NumPy seed 261700, total error probability 0.01 and independently certified bias at most 0.002 per rate. Compare to the independent Gaussian schedule envelope at a certified upper launch decay exponent 0.505. Predict the sufficient sample size, then simulate. A positive result can distinguish apparatus control assumptions. It would give no independent evidence for an actual collapse process or for a new spacetime direction.

## Search record

28 December 2026 UTC. Web with scholarly queries at m1916–19 and m1933–36. Empty and off-topic results retained.

~~~text
m1902  site:arxiv.org continuous weak measurements optimal feedback strength threshold time cost qubit purification first passage finite deadline arbitrary measurement operators implementation
m1903  site:arxiv.org weak measurement universal Oreshkov Brun continuous decomposition POVM peak measurement strength stochastic time change control fixed horizon
m1904  site:arxiv.org "continuous" "unsharp" measurement binary continuous measurement limit quantum nondemolition stochastic feedback stopping boundary sequential optimal binary POVM
m1905  site:arxiv.org efficient quantum measurement decomposition "random walk" first passage log odds universal qubit weak measurement time first exit feedback
m1906  site:arxiv.org "measurement strength" qubit stochastic master equation finite time feedback amplitude measurement schedule first-passage target probability unbounded convergence
m1907  site:arxiv.org continuous wave pointer homodyne measurement Helstrom bound Dolinar receiver singular local oscillator infinite strength finite photon number optimal projective binary
m1908  site:arxiv.org monitored qubit stochastic Schrodinger collapse "finite time" bounds resource expectation strength adaptive rare trajectories singular feedback stopping diffusion
m1909  site:arxiv.org "dephasing" "Helstrom" optimal discrimination homodyne quantum feedback adaptive contrast fixed dephasing qubit measurement rate
m1910  site:arxiv.org sequential analysis feedback energy error probability Gaussian channel stopping feedback peak power unbounded finite mean energy Burnashev variable length signal martingale binary optimum
m1911  site:arxiv.org posterior belief diffusion dynamic persuasion terminal binary posterior optimal control information cost variance fixed information flow stopping capacity martingale speed limit
m1912  site:arxiv.org martingale representation finite terminal distribution expectation supremum quadratic variation density integrable atom discontinuous Gaussian derivative Skorokhod embedding Bass stochastic volatility binary absorption
m1913  site:arxiv.org "finite time" "martingale" bounded volatility two point distribution binary discrete terminal law lower bound variance time integrability atomic target
m1914  site:arxiv.org Skorokhod embedding bounded diffusion speed fixed terminal distribution two point random variable peak volatility supremum unbounded martingales Bass maximum cost
m1915  site:arxiv.org "martingale" "smoothness" digital payoff fractional Malliavin derivatives weak terminal singularity expected hedging error indicator binary conditional variance
m1916  adaptive measurement strength near deterministic terminal time optimal binary quantum instrument implementation finite duration continuous measurement feedback
m1917  geometry Bayesian persuasion binary martingale stopping time bounded volatility peak variance terminal discrete laws digital payoff coupling
m1918  Skorokhod martingale terminal distribution integrability density supremum stochastic integral discrete variable terminal regularity conditional variance indicator
m1919  binary hypothesis testing information optimal stopping weak diffusion terminal posterior two values dephasing unsharp qubit channel
m1920  "bounded" "martingale" "two-point distribution" "volatility" terminal value Skorokhod embedding constraint dissipation discrete law Brownian diffusion optimal stochastic control speed
m1921  "martingale" "bounded volatility" atom "terminal" distribution martingale representation terminal discrete random variable necessary integrability stochastic integral bounded coefficients diffusion
m1922  site:arxiv.org martingale optimal transport "two-point" bounded volatility constraint controlled martingale terminal distribution atoms peak regularity
m1923  site:arxiv.org entropy optimal martingale win probability diffusion "most exciting game" terminal discrete "binary" martingale variance explodes near maturity
m1924  site:arxiv.org "win-martingale" binary terminal time volatility singularity entropy martingale bound probability scoring prediction posterior discrete expected volatility peak
m1925  site:arxiv.org "martingale" "terminal" volatility bound win martingales maximal volatility time change limit exciting game information constant rate remaining uncertainty
m1926  site:arxiv.org "measurement" "binary" "saturate" "information-disturbance" bound detector weak measurement implementation contrast dephasing phase damping interferometer
m1927  site:arxiv.org quantum trajectory "dephasing" feedback measurement strength "stopping" first passage time saturation quantum limit signature
m1928  site:arxiv.org "continuous measurement" "strength" qubit time optimized purity finite time constraints control detection state preparation quantum feedback measurement strength singular
m1929  site:arxiv.org binary posterior bounded variance speed diffusion hitting tradeoff adaptive optimal stopping same expected cost spread convex order pressure impact feedback observation
m1930  site:arxiv.org "Helstrom" "homodyne" adaptive power limitation finite energy receiver binary weak measurement performance gap inverse power Dolinar
m1931  site:arxiv.org continuous weak measurement "absorption" qubit unsharp "finite time" feedback log-likelihood stochastic stopping efficient measurement exponential channel
m1932  "martingale" "win probability" entropy terminal "volatility" maximum supremum lower bound moments singularity binary martingale diffusion
m1933  "first-passage" qubit hitting prescribed posterior diffusion stopping adaptive measurement QND residual coherence peak strength power tradeoff
m1934  bounded volatility martingale two point terminal distribution energy constrained diffusion convex order logarithmic variance lower bound
m1935  terminal law binary martingale bounds entropy optimal martingale geometric control path regularization Benamou Brenier pressure volatility cost
m1936  truncated mean supremum quadratic variation density martingale approximation terminal digital payoff rate diffusion bound distribution atoms
~~~
