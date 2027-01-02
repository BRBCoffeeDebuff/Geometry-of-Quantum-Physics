# 64M · Can the same run estimate and check one action without prescribing its value?

31 December 2026 UTC · [Source eb547f75](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eb547f7576de2ea9566f263371addf4ae839b402) · [Plan](../RESEARCH_PLAN.md)

## What survives screening

The obvious proposal is to combine two independent inputs at frequency $\omega$ and compare with one at $2\omega$. [26M, §§2–3](../Fields/energy-proof.md) already has the sharp consequence, shared-gain counterexample and a test with imperfect conversion. [26M's prior record](../Fields/energy-protocol.md) covers fixed points and physical proposals. [Eq. (21) and Fig. 2 of the sum-frequency measurement analysis](https://arxiv.org/pdf/2101.06360#page=4), [Physical Review A](https://doi.org/10.1103/PhysRevA.103.043711), also illustrate mode selection. A converter that accepts special pairs cannot justify unconditioned conclusions by discarding every failure. Do not rebuild this route.

Try a smaller question instead. Known narrow-band carriers, arbitrary nonnegative arriving totals, a single physical switch sending the whole input to one of two finite stores, fresh after the input is committed. Can a measured energy stream certify small **realized variance of action** across tested carriers, with the common slope estimated in the same run and no independent preparation assumption?

* [64L](twoerrors.md) used a **specified** reference energy. [33Y](../ActionScale/boost.md) identifies a quadratic invariant of a wave. [64B](colorcost.md) allows any mark multiplier law. Neither symmetry proves sharp action.
* West, Communications of the ACM 22 (1979) 532–535, weighted update, [NAG G10ZAF §3](https://www.afs.enea.it/software/libnag/nagdoc_fl22/pdf/G10/g10zaf.pdf#page=1), and [Waudby-Smith and Ramdas, §3.1](https://arxiv.org/pdf/2010.09686#page=9), [JRSS B](https://doi.org/10.1093/jrsssb/qkad009), are precedents for updating a variance and using predictable choices in an exponential bound. The target is an unobserved sum of squared residuals behind storage. Give the elementary argument in full.
* [Swordy et al., abstract](https://arxiv.org/abs/2611.17350), 2026 preprint, report 34–61 meV energy resolution over 1550–471 nm. This gives scale context. A resolution figure does not bound all other energy flows. Search includes conversion, pairing, energy calibration, sequential statistics and later work. Original articles partly accessible via indexed material only. No priority inferred.

## Prospective comparison

Use 128 blocks of 8,192 launches alternating angular frequencies 1 and 2 in known units. Each meter stores at most one energy unit. Absolute errors plus unobserved flows across both meters cost at most $.0001n$ per block. The first launch estimates the slope but has no prediction. At each subsequent gate use the ratio of earlier measured total energy to earlier summed angular frequency. Test signed residuals by the row method of 64L with $d=2+.0001n$, rate $1/(32d^2)$ and one-sided risk .01. Propagate the error in earlier totals. Bound the realized standard deviation weighted by angular frequency relative to the true weighted mean. Seek a certificate below 5%. No credit for missing readings or a nonpositive denominator.

Reference action .83 in simulation, withheld from the estimator. Challenge with a second constant, varying action, a fixed energy per launch, failed captures, finite stores, and a log-periodic law that survives the primary colors. Hold out a third carrier at $\sqrt{2}$. Include a shared random scale across a whole run. Use seed 64013, direct and online variance agreement to $10^{-9}$ relative to one plus the unnormalized variance, and calibrated units. State what remains free even on perfect agreement.

## Search log

~~~text
"Planck" "frequency doubling" derivation E=hnu energy of photon additivity argument action quantum fluctuations second harmonic probability
"sum frequency generation" "Planck" photon energy additivity derive photon relation independent energy distribution Planck law quantum energy
site:arxiv.org two single photons deterministic photon fusion sum frequency generation coherent photon conversion efficiency discrete mode Hamiltonian Rabi triplet
site:arxiv.org coherent photon conversion two single photons one higher frequency Manley Rowe unit efficiency two photon upconversion time reversed PDC pulse shape spectral entanglement
site:arxiv.org "X" smoothing transform fixed point nonnegative random variables distribution arithmetic mean two independent copies degenerate Laplace transform
site:arxiv.org convex order random variables same distribution average equal law equality Jensen comonotone dependence strict convexity variance bound
site:arxiv.org "sum-frequency generation" deterministic single photon signals fusion two single photons upconversion spectral energy correlation 2026
site:arxiv.org "Planck constant" fluctuations random photon energy conservation proportional frequency common scale uncertainty quantum h
site:arxiv.org "random matching" consensus gossip averaging expected variance contraction pairwise average correlated random perfect matching graph
site:arxiv.org pairwise averaging random permutation without replacement concentration Hoeffding random pairs finite population variance random matching sample
site:arxiv.org measurement unknown correlation same preparation single pulse nonlinear frequency conversion sum frequency generation pair selective conversion memory self calibration random pairs efficiency
site:arxiv.org "pairwise" gossip convergence averaging randomized consensus spectral gap variance 2026
site:arxiv.org identical distribution ergodic "average" same distribution stationary smoothing equality comonotonic without moments arithmetic mean
site:arxiv.org sum-frequency generation single photon quantum state fusion frequencies independent entanglement spectral mode selectivity non separable projection
online weighted variance update weighted Welford recurrence identity sum of squares West incremental calculation weights formula
site:arxiv.org weighted incremental variance update online algorithm Welford weighted mean total sum square residual recurrence
site:arxiv.org predictably centered empirical Bernstein adaptive means sequential prediction betting conditional confidence variance estimates Waudby Smith Ramdas
site:arxiv.org single photon calorimetry energy frequency Planck constant optical power different wavelengths calorimeter single-shot energy linearity counters test
site:arxiv.org single photon calorimeter transition edge 2026 laser wavelength energy detector nonlinearity precision electrical substitution
"West" "Updating mean and variance estimates" weighted algorithm formula 1979 weighted sum squares Welford
site:arxiv.org parallel weighted variances "Pébay" update M2 weight Welford variance formula two groups merge
"Pébay" weighted incremental variance "weight" equation pairwise sum 2016 numerically stable moments weighted
site:arxiv.org "Welford" weighted means variance incremental sum of squares identity updated weighted variance
"Updating mean and variance estimates" West ACM doi 1979
"Estimating means of bounded random variables by betting" doi 2023 Waudby-Smith JRSS
~~~
