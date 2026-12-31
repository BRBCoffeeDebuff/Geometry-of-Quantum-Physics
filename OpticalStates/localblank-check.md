# Checks of the joint midpoint criterion

[Reader](localblank.md) · [Proof](localblank-proof.md) · [Literature and protocol](localblank-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B localblank.py
OPENBLAS_NUM_THREADS=1 python3 -B localblank_plot.py
~~~

[Code](localblank.py) · [Figure](localblank_plot.py) · [300 rows](localblank-data.csv)

## What breaks the inference?

* **One spacing.** Add a rotation of $2\pi$ per unit depth to the rate-one isotropic two-component Gaussian process. At whole steps it has the same transition as the unrotated process. It passes both tests at spacing one and fails at a quarter. Whole-step samples alone miss this.
* **No continuity.** The stationary two-state sign process flipping at rate $1/2$ has covariance $e^{-|t|}$ and passes every midpoint test. Its marginal fourth moment is one at variance one. The Gaussian's is three. Matrix exponentiation checks the conditional mean at four gaps. See also [56O](phasebridge.md).
* **No ergodicity.** Multiply a stationary Gaussian process by a common positive random constant of squared value 0.25 or 1.75 with equal chances. Both conditional tests hold even if that constant is disclosed. Covariance is unchanged and fourth moments multiply by 1.5625.
* **Only test one frequency at a time.** Drive unit-variance modes at rates $a=1,b=3$ with Brownian increments of correlation 0.9. Each is Gaussian with the correct exponential covariance. Both satisfy the first test even for the joint past. With $C=2\sqrt{ab}\,(0.9)/(a+b)$ the unconditional cross residual is
$$
 E[R_1(t,h)X_2(t+h)]=C e^{-bh}\left(1-\frac{\cosh(bh)}{\cosh(ah)}\right).
$$
This is $O(h^2)$ with nonzero limiting coefficient $C(a^2-b^2)/2$. In fact the conditional product given the past at the left end has this same expectation because the Gaussian innovations are independent of that past. Replacing little-oh by big-oh in the second test allows this counterexample.
* **Different scales.** Independent variances 1 and 0.1 at rates 1 and 3 give inferred scales 4 and 1.2. Correlated pairs at equal rates also pass. The scale rows give the two inferred values and the off-diagonal driving covariance.

## Independent calculations

Use a block matrix exponential to integrate the driving covariance and a continuous Lyapunov solve to check the transition. Build a three-slice covariance by propagating the two noises and the initial draw, compare with the scalar formulas at 13 gaps, and then generate independent stochastic triples. Include a held-out pair at $\sqrt 2,\pi$ with negative noise correlation. Tolerance $10^{-8}$ for deterministic assertions, seed 55616, 12,000 and 180,000 independent triples, six standard errors for stochastic regression checks. At $h=0.6$ the correlated 1 and 3 example gives a sign product of $-0.18473\pm0.00232$ against $-0.18401$ from the Gaussian arcsine formula. The independent pair gives 0.00384 against zero.

## One prospective decision

For the two specified rates and $h=0.6$ use 2,000 independent stationary triples in an emulator. Record the sign of the first midpoint error times the sign of the second right endpoint, including zero as zero. Under the theorem the mean is zero. Independently bound combined gain, timing, initialization, digitization and cross-channel bias by 0.02 with failure probability 0.005. Reject the joint model on the negative side only below $-0.02-\sqrt{2\log(200)/2000}$, about −0.093, for total risk at most 1%. This single diagnostic can reject the model. Passing it cannot establish the continuum hypotheses. The probe measures a programmed surface variable, with no inferred motion in a second physical time.
