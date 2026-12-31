# 34B · Can a random calibration replace pointwise equality?

29 December 2026 UTC · [Source 95eda21](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/95eda21d1da52fa45f5c2846719fefaab179bd97)

**Minimal question.** Keep the nonexpanding ray map, physical clock, nonstationary labels and vacuum of [34A](clock-proof.md). Replace exact mean energy at every regular label by exact equality averaged over an input distribution. Try full support on the **outer sphere alone**. State topology, integrability and regularity for finite bands, continuous spectra and unbounded spectra. If exact equality suffices, try to destroy the inference with a small shortfall.

## Prior work and limits

* [Hammerer et al., Quantum benchmark for storage and transmission of coherent states, Eqs. 1–2](https://arxiv.org/pdf/quant-ph/0409109#page=2) use an average fidelity for a Gaussian prior and a measure-and-prepare benchmark. [Sanders, Wallman and Sanders](https://arxiv.org/pdf/1501.04932#page=3) discuss dimension-dependent limitations on going from average gate fidelity to worst-case error. Neither observable is our mean clock shortfall.
* [Życzkowski and Sommers, Appendix A, Eq. A5](https://arxiv.org/pdf/quant-ph/0012101#page=12) recall the uniform simplex law for squared components of a normalized complex Gaussian vector. The cap fraction follows directly. No need to rerun the project's selector. Full support for continuous nonnegative functions, elementary Lipschitz estimates and nonexpansion by projection onto closed convex sets are standard.
* [33U Eq. 4](../ActionScale/height-proof.md#3-proof-including-regularity) controls a deficit along a smoothing path. Check whether paths to interior labels are sufficiently numerous. Searches included energy-constrained continuity, integration of Lipschitz functions in high dimension, nonexpanding sphere maps and optical benchmarks. Selected papers and indexed material, incomplete citation coverage. No priority claim.

## Fixed challenge

Use a unit ball of equal-frequency complex amplitudes in $m=2,4,8,16,32,64$ modes. Track the error at a specified pure mode versus the average on the uniform sphere. Try radial clipping of the first complex component to magnitude $1/\sqrt2$ before ordinary coherent preparation. Require the global bound and covariance. Compare an analytic average, quadrature and independent normalized Gaussian directions with seed 3402001, and separate the probability of missing the affected region. Include a broken expanding map. Give an explicit valid pointwise bound without assuming that the clipping control is extremal. Check an unequal-frequency example with a spectral gap tending to zero.

For the calibrated clipping alternative prefer a directed test at the first mode. Compare two independently specified predictions for a vacuum readout at unit amplitude with systematic bias .005 and .01 one-sided errors. Assess the cost of random energy measurements separately. A null result at one direction cannot certify the full family.

## Search ledger

~~~text
n7479  nonexpansive map Hilbert space preserving boundary norms sphere weak average norm maps unit ball Banach space rigidity linear isometry
n7480  Lipschitz interpolation inequality pointwise estimate L1 norm probability metric measure space small ball averaging continuity worst case calibration concentration dimension
n7481  quantum learning average versus worst case fidelity unitary energy constrained diamond distance continuous variable coherent states ensemble benchmark amplification loss
n7482  coherent state quantum benchmark average fidelity gaussian prior worst case unbounded energy infinite dimensional tomography energy constrained continuity
n7483  positive energy isometry saturation average norm radial sphere contraction preservation Hilbert norm nonexpansive projection deficit Bloch sphere
n7484  site:arxiv.org average gate fidelity to worst case errors lower upper bounds dimension Sanders Wallman Sanders average diamond norm
n7485  site:arxiv.org energy constrained infinite dimensional quantum systems continuity mean energy variance Shirokov Winter trace norm operator expectation
n7486  site:arxiv.org fidelity based energy constrained channel verification average coherent states average fidelity benchmark Hammerer Namiki bosonic state transfer
n7487  site:arxiv.org Haar random pure state single coefficient distribution simplex Dirichlet overlap Beta distribution moments random states
n7488  site:arxiv.org high dimensional Lipschitz functions uniform sphere lower bound worst case recovery integration cap sampling complexity curse dimensionality
n7489  site:arxiv.org nonexpansive norm preserving sphere map unit ball contraction affine proof infinite dimensional bounded norm Hilbert
~~~
