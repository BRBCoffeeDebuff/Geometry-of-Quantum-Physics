# 26P · Can the average monitor hide a deadline?

28 December 2026 UTC · Source [61fac2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/61fac2cc139cc9d35c4a4cce7c6a8ec7bae42e6d) · [What the conditional bound assumed](watch-proof.md#1-model-and-result)

**Claim to screen.** Use a classical measurement-strength schedule drawn independently of the path, fresh informative probes with continuous posterior and no phase noise. Can the unread channel from launch be exactly exponential for all states and times while individual records achieve exact certainty at a finite random time? Compare what an arbitrary finite grid of interventions and a dense family of unconditioned restart tests can guarantee. Locate the unbounded physical resource.

## Prior work before calculation

* [Brody and Hughston, Eq. 2](https://arxiv.org/pdf/quant-ph/0503231) and [Brody et al., §IX](https://arxiv.org/pdf/quant-ph/0511046) are direct precedents for forcing reduction at a specified time with singular observation strength. These are published time-dependent stochastic reduction models. Treat the divergence mechanism as known. The question here is how it can disappear in an average over launch schedules.
* [Wudarski and Chruściński, PRA 93, 042120 (2016), Eqs. 12–14](https://arxiv.org/pdf/1603.00680) explicitly mix two decay laws into an exponential semigroup. [Xu and Jagadish, preprint 2605.23852, Theorem 1](https://arxiv.org/pdf/2605.23852) address convexity for Weyl channels. In the proposed example each conditional channel is itself a nonincreasing dephasing with no revival and its internal record is diffusive until the singularity. An exponential average by itself is old information.
* [Burgarth et al., PRA 103, 012203 (2021)](https://arxiv.org/pdf/2009.10605) and [PRA 104, L050404 (2021), Eqs. 9–10 and discussion on pp. 3–4](https://arxiv.org/pdf/2108.05750) construct memory that remains hidden up to an arbitrary time, even under interventions. [Lonigro and Chruściński, Corollary 2.1 and §2.3](https://arxiv.org/pdf/2202.11056) distinguish single-time dephasing from quantum regression. These results rule out a general identification of memorylessness. Here only **externally sampled nonnegative rates unaffected by system interventions** are used. Conditional phase factors, arbitrary baths and adaptive measurement strengths are outside the proposed restart converse.
* [McNeil and Nešlehová, Ann. Statist. 37 (2009), Definition 3.2 and Example 3.2](https://arxiv.org/pdf/0908.3750) give the Williamson transform and the gamma radius associated with exponential survival. This is exactly the integral identity for integer powers. Arbitrary positive powers follow by the same gamma integral or the beta-gamma identity. [Chefles, Phys. Lett. A (1998), Eq. 1.1](https://arxiv.org/pdf/quant-ph/9807022) reviews the Ivanovic–Dieks–Peres equal-prior failure bound. This already explains the role of probe overlap in limiting error-free conclusive answers. [Oreshkov and Brun, PRL 95, 110409 (2005), abstract and construction](https://arxiv.org/pdf/quant-ph/0503017) provide the weak-measurement decomposition precedent relevant to the separate adaptive alternative.

The [earlier query record](watch-protocol.md#search-log), especially m1800–17, m1824–31 and m1844–45, is part of this screen. Additional searches looked at related dephasing models, intervention tests, stochastic hazards, sequential control, conclusive discrimination and survival mixtures. Some indexed texts and forward references were accessible only through snippets or abstracts. I found no direct match to the complete proposed comparison. No priority claim.

## Frozen tests

1. Put the ordinary dephasing rate at one in the chosen time unit. Compare uninterrupted monitoring with an independently sampled deadline $D$ of gamma shape $1+\alpha$ and unit scale. Require conditional amplitude factor $(1-t/D)_+^\alpha$ from launch, with the monitor switched off after $D$. Use $\alpha=1$ first. Check $\alpha=1/2,1/8$ and the small-power limit. Test the resource integral, continuity, ensemble invariance and a jump control. Compare the probability that a **truly certain** record has been reached by a fixed time. No inference from a software threshold alone.
2. Reprepare the paths equally and coherently after waiting $s$ without resetting the monitor. Read the constructive interference port after a further $h$. Compare to both devices freshly prepared for $h$. Primary $s=h=1$ and $\alpha=1$. Hold out $(0.25,0.2),(0.5,1.5),(2,0.5)$. Use a real rate ceiling 4, 16, 64 or 256 on the singular law as a control. Also test a smooth binary mixture with conditional amplitude $e^{-t}[1\pm0.8(1-e^{-t})]$ at equal weights. No adjustable parameters. Derive a finite strength bound on launch error. Look for an example with bounded smooth rates that matches from launch exactly.
3. Ask whether all restart intervals force deterministic strength without a uniform rate bound, and whether a finite predetermined grid can do so. Try independent restarts of the hidden schedule at grid edges. Test 1, 2, 4, 16 and 64 cells on $[0,1]$, varying $\alpha$ independently. Preserve every launch and distinguish ignored probes from probes included in the final test.
4. Use closed integrals, independent quadrature, explicit matrices for a real interference experiment and random schedules with Bernoulli port counts. Require absolute agreement $10^{-9}$ where analytic and quadrature results apply. Increase quadrature precision separately from the number of cells. Use NumPy seed 261600 and 100,000 trials per setting. Use a fixed 1% total false rejection budget for two independent port proportions, 0.002 bias per mean, and compute a sufficient sample size against the primary difference. Only that comparison is confirmatory. Use fresh preparations, randomized clock ages and a fixed gate. An effect detects memory or a preparation fault, with no evidence for physical wave collapse.

## Additional queries

Web on 28 December 2026 UTC, with scholarly queries m1877–80 and m1897–1901. The first group also screens the adaptive extension. Empty matches retained.

~~~text
m1864  site:arxiv.org weak measurements universal any POVM random walk feedback threshold weak random walks first exit implements generalized measurement Brun Oreshkov
m1865  site:arxiv.org implement qubit binary POVM continuous measurement random walk log likelihood threshold measurement reversal stopping criteria qubit measurement feedback
m1866  site:arxiv.org quantum measurement synthesis fixed qubit measurement via continuous nondemolition measurement threshold hitting probability walk stopped realized POVM partial collapse
m1867  site:arxiv.org "sequential" homodyne "stopping time" optimal discrimination dephasing measurement rate Helstrom threshold fixed fidelity continuous measurement unsharp qubit
m1868  site:arxiv.org quantum non demolition "adaptive" "dephasing" weak measurement stop threshold saturated Helstrom qubit information gain unsharp feedback detector binary yes no
m1869  site:arxiv.org "weak measurements" synthesis via random walk decomposition qubit stochastic processes positive operators weak measurements unitary feedback hitting boundary approximate continuous
m1870  site:arxiv.org quantum trajectories optimal measurement protocol random time manipulation deterministic time likelihood ratio stopping time measurement angle fixed time adaptive variable coupling continuous outcome QND
m1871  site:arxiv.org unsharp POVM synthesis diffusive continuous sequential measurements variable strength feedback stop average measurement time qubit binary
m1872  site:arxiv.org "time change" "measurement strength" continuous quantum measurement trajectories Brownian stopped homodyne time-dependent strength optimization feedback bounded rate
m1873  site:arxiv.org "finite-time" quantum measurement stopping time stochastic Schrödinger equation arbitrary POVM diffusive saturation minimal disturbance singularity feedback continuous
m1874  site:arxiv.org "dephasing" distinguishability trade-off quantum measurement single output detector Helstrom quantum efficiency coherence binary discrimination path quantum eraser overlap Englert
m1875  site:arxiv.org "continuous" "first passage" measurement time probability statistical distance stopping controlled posterior information bounded volatility likelihood spontaneous localization "time change"
m1876  site:arxiv.org stochastic time changes measurement dephasing qubit survival rate singular collapse stochastic trajectory fixed Lindblad master equation time subordination rate random channel operational dephasing
m1877  stopped Brownian motion qubit measurement controlled effort fixed end time posterior conditional threshold dephasing action exponential preserving single time dynamics information
m1878  continuous weak measurements optimum information extraction binary unsharp measurement first exit effect time delay quantum nondemolition sequential state discrimination hitting times
m1879  quantum trajectories stochastic measurement diagonal measurement synthesis Brownian fixed total decoherence measurement efficiency dephasing curve feedback optimal discrimination qubit
m1880  non Markov quantum measurement processes same exponential dephasing law stochastic trajectories adaptive stopping hazard clock hidden time change
m1881  site:arxiv.org hidden non-Markovianity qubit dephasing semigroup process tensor late intervention hidden memory arbitrary finite times Burgarth Facchi Lonigro
m1882  site:arxiv.org quantum Markovian dynamics "genuine" "hidden" non-Markovianity any finite number of interventions process dephasing exponential operational indistinguishability
m1883  site:arxiv.org "Markovian" "finite" hidden memory process tensor coarse graining temporal resolution all measurements time grid continuous dephasing restart
m1884  site:arxiv.org "semigroup" resetting system coherence qubit dephasing simulation time dependent random rate stationary mixture credibility Jensen cumulant decoherence pure dephasing
m1885  site:arxiv.org random Lindblad rate pure dephasing semigroup time-dependent random dissipation rates dephasing Jensen convexity CP divisible mixtures finite semigroup time varying
m1886  site:arxiv.org "non-Markovian" mixture of Markovian dynamics semigroup convex combination non-Markovian qubit dephasing exponential rate each maps unravelling
m1887  site:arxiv.org deterministic cumulative hazard Jensen uniqueness multiplicative functional mean exponential semigroup stochastic intensity random environment Cox process memoryless exponential survival stationarity
m1888  site:arxiv.org exponential interarrival times "Cox process" deterministic intensity conditional Laplace stochastic rate survival Jensen stationary Poisson process
m1889  "stochastic intensity" random integrated rates "exponential survival" unconditional mixture frailties time varying independent survivor intervals Jensen identification hazard
m1890  "random hazard" stationary exponential survival "Jensen" ergodic Cox process Poisson void probabilities deterministic random intensity
m1891  site:arxiv.org exponential mixture compact support "Williamson transform" real alpha non integer beta gamma exponential radial dependence d transform Weyl fractional integral
m1892  site:arxiv.org beta gamma algebra length biased uniform mixture Williamson fractional d monotone functions power survival gamma exponential
m1893  site:arxiv.org "randomized" Brownian bridge "random length" conditional expectation collapse finite time adaptive deadline gamma prior
m1894  site:arxiv.org "quantum state reduction" "random time" bridge variable stopping Brownian information wave function physical state measure singular finite energy
m1895  site:arxiv.org "finite time" "unambiguous" state discrimination continuous measurement stochastic driven readout QND photon counting bound failure overlap dephasing
m1896  site:arxiv.org nonorthogonal state discrimination unambiguous success minimum probability erasure Ivanovic Dieks Peres overlap equal prior Helstrom Englert visibility
m1897  finite interventions random clock dephasing measurement singular finite time stochastic reduction quantum trajectories hidden non Markovianity
m1898  quantum dynamics non-Markovian memory multiple time scales hidden arbitrarily long quantum nonmarkovianity process tensors
m1899  stochastic intensity frailty mixture integrated hazard deterministic uniqueness exponential survival stationary rates
m1900  Williamson transform beta gamma identity fractional order mixture scale uniform distribution survival function gamma exponential
m1901  coarse graining open quantum systems process tensor hidden memory interventions non-Markovianity semigroup reset single time measurements
~~~
