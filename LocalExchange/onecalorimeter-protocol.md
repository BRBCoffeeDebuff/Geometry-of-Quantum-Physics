# 71U · Can one energy meter expose a fluctuating response without counting individual quanta?

1 January 2027 UTC · [Source 63836485](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/638364853cd0b9886f4220134b0420f8ba60abb2) · [Plan](../RESEARCH_PLAN.md)

## Small claim and closest results

Use the linear drive of [71T](workdrive.md) on a vacuum and positive work readings, with zero, one and two units of **squared** drive. Assume a fixed conditional signal law for which the double dose has the distribution of two independent copies of the single dose within the same hidden setting. Allow a nonnegative additive background correlated with that setting but conditionally independent of signal. Compare sums from independent preparations, retaining every reading. Try the bounded score $f(y)=1/(1+y/E_*)$. Can an exact equality characterize a fixed conditional signal law, even for a drifting brightness? What would identify action specifically?

* [66P](blankcurve.md) already uses blank plus double versus two single slots, with positivity from a variance. See its [literature screen](blankcurve-protocol.md) including [Sperling et al., PRL, (3)](https://doi.org/10.1103/PhysRevLett.115.023601). [64C](twoprices.md) warns that two Laplace scores on one pulse can be ambiguous. [35P](../OutcomeGeometry/meter.md) uses the full energy law with different controls.
* [Characteristic Kernels on Groups and Semigroups, NeurIPS 2008, Theorems 13–14, (9)](https://proceedings.neurips.cc/paper_files/paper/2008/file/d07e70efcfab08731a97e7b91be644de-Paper.pdf#page=7) proves that a full-support Laplace mixture of exponentials in the **sum** distinguishes probability laws. This already supplies the key mathematical step.
* [Talkner et al., Phys. Rev. E, (29)–(30)](https://arxiv.org/pdf/0803.2808#page=5), [DOI](https://doi.org/10.1103/PhysRevE.78.011115), give the forced oscillator work characteristic function. Put $n_0=0$ and switch off the force at the end to get the Poisson law. For instrumental context see [microwave thermal detector, pp. 3–4](https://arxiv.org/pdf/2407.05147#page=3), [Nature Communications (2025)](https://doi.org/10.1038/s41467-025-59230-2). That experiment establishes no calibrated readout for this proposed test.
* Screened mixed Poisson and Lévy processes, optical silence, calorimetry and integral transforms. No exhaustive search or priority claim. The remaining question is the particular assignment of pairs with a common conditional background, and what equality implies under the physical drive.

## Before simulation

Take energy in a fixed reference unit, $E_*=.2$, single-dose mean .6, frequency one, nonnegative additive exponential background mean .01. Compare constant action 1 against independently redrawn values .10 and 1.90 equally between launches. Form one block from four separately reset launches at doses 0, 2, 1, 1. Reject the common conditional response if mean blank-plus-double score minus mean two-single score exceeds .025 on 60,000 independent blocks. Require both errors below .001 for this comparison with total absolute bias .004. Verify pulse energy, spectrum, angular frequency, independent reset, dark background, linearity and losses independently. Include zeros and missed shots. Simulate 6,000 and 60,000 blocks with seed 71021, five standard errors plus $10^{-10}$.

Compare direct work sampling against integration and a distinct sum over occupation counts. Refine numerical integration to $10^{-8}$. Retain a poor numerical control, correlated background, a brightness chosen to fool one exponential score, a drift of brightness with fixed scale, setting-dependent response, a broadband case and shared settings across the supposed resets. Only the specified two-point alternative is powered.

## Search log

~~~text
site:arxiv.org mixed compound Poisson process identification random Levy exponent variance Laplace transform at t and 2t stationary independent increments random parameter exponential distribution
site:arxiv.org "mixed Poisson" characterization void probabilities two time points overdispersion log convex Laplace function Jensen mixture intensity Gaussian
site:arxiv.org light photon statistics single detector variable efficiencies on off detector no-click probability mixture log convex signatures classical light correlation two efficiencies
site:arxiv.org nonclassical click probability inequality two detectors on off p00 p0 squared beam splitter classical mixtures Jensen unbalanced splitter quantum optics
site:arxiv.org "click" "covariance" nonclassicality no-click dark counts click counting detector independent loss Jensen divide multiplexing multimode
site:arxiv.org PN click inequality no click statistic mixture coherent intensity noise Jensen detector binomial click counting dark count
site:arxiv.org "Statistics of work" "forced" "Poisson" forced oscillator generating function radiation classical source
site:arxiv.org compound poisson mixed work distribution radiation coherent calorimetric quantum field measurement energy photon hidden scale calibration attenuation
site:arxiv.org "shot noise" "Planck's constant" attenuating photon energy measurements bolometer variable Planck radiation calibration coherent
site:arxiv.org two attenuation levels Laplace transform microwave bolometer resonator calorimetric measurement coherent light quantum mixture photon energy distribution
site:arxiv.org "compound Poisson" "arbitrary" zero point occupation quantum radiation source energy counting statistics emitted energy
site:arxiv.org identification of Poisson mixtures energy measurements coherent radiation common gain Laplace transform independent background Jensen shot noise intensity
site:arxiv.org "no-click" "covariance" inequality multiplexing classical coherent radiation Chebyshev monotonic no-click nonclassicality multiplexing detectors Bohmann
site:arxiv.org optical "no-click" "inequalities" classicality convex hull coherent mixtures arbitrary channels Chebyshev Sperling
site:arxiv.org "log-convexity" "no-click" probabilities nonclassical states classicality efficiency detection
compound Poisson mixture "Laplace" variance intensities random parameter separability random measure test random scale exponential transform Bernstein
site:arxiv.org quantum bolometer optical calorimetry power shot noise determination Planck constant Poisson work light thermal detectors efficiency
site:arxiv.org measurement energy photon number "bolometer" Poisson coherent microwave field work source fluctuations
site:arxiv.org Laplace transform equality mixture poisson processes independent increments mixed levy process random time changed identifiability random Levy measure
"mixed Poisson" squared Laplace transform ratio equality "independent" increments nondegenerate covariance conditional Levy process time thinning infinitely divisible
site:arxiv.org "characteristic" "Laplace transform" kernel maximum mean discrepancy exponential semigroup completely monotonic positive kernels on [0,infty) distributions
"kernel" "Laplace transform" completely monotone kernels on semigroups characteristic distribution embedding maximum mean discrepancy exponential Cauchy kernel sums RKHS
site:arxiv.org completely monotone functions semigroup positive definite additive kernel 1/(x+y) strict integral positive definite Laplace uniqueness condition
site:arxiv.org "conditional independence" "kernel" shared latent variable independent replicates covariance conditional variance two samples MMD identifiability mixing measures
site:arxiv.org "Lévy measure" "Laplace exponent" subordinator uniqueness drift Bernstein functions Poisson compound
site:arxiv.org "conditional" "variance" kernel measure of dependence pairs independent latent functions Laplace mixture shared random effects exponential
site:arxiv.org multivariate "Laplace transform" "goodness of fit" integrated square statistic exponential weight equality distributions tests
site:arxiv.org "subordinator" Bernstein function representation "uniquely determined" Lévy measure compound Poisson jumps Laplace exponent
~~~
