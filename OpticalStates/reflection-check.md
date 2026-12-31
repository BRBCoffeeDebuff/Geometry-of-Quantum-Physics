# 42M · A pair of blanks with identical noise power

[Guide](reflection.md) · [Prior work and predictions](reflection-protocol.md) · [Derivation](reflection-proof.md) · [Code](reflection.py) · [Plot](reflection_plot.py)

## What an instrument would measure

Measure one weighted amplitude of a single traveling channel per independent run, for example by a calibrated phase-sensitive receiver with the same temporal mode on every run. Integrate voltage divided by the square root of the line impedance against a dimensionless triangular weight. Divide by an independently calibrated blank root mean square in $\sqrt{\rm J\,s}$. Denote this dimensionless reading by $Z$. Retain all triggers, record clipping and reject the run design if unmodeled missed triggers invalidate the stated bias bound. An engineered classical noise generator can supply the two alternative blanks. One is Gaussian, the other switches the variance of each whole realization between .5 and 1.5 with equal probability. Both have the same spectrum. This is a test of distribution shape. Neither blank requires real photons to be counted.

Use $C=\cos(2Z)$ with expectations $e^{-2}=.135335$ and $(e^{-1}+e^{-3})/2=.208833$. Above .1720842690 in the sample mean reject the fixed Gaussian in favor of the specified scale mixture, otherwise choose the Gaussian. For independent readings and total mean bias at most .005 either way, the directional error is bounded by $\exp[-n(.03674898-.005)^2/2]$ using the unrounded half-gap in the calculation. **9,138 launches** suffice at .01. No other diagnostic enters rejection. Failure of the mixture here excludes only the stated two scales and weights within calibration. A Gaussian histogram in one mode cannot establish radiality or clustering for all probes.

A scalar gain error $\epsilon$ changes this cosine expectation by at most $2|\epsilon|\mathbb E|Z|\le 2|\epsilon|$. For example, a separately verified relative scale error .001 accounts for .002 of the budget. One ideal Gaussian calibration at that precision would need millions of independent reference readings. For a known zero-mean Gaussian with true variance one, using its mean square, the chi-square tail bound $\Pr(|\widehat v-1|>u)\le 2e^{-nu^2/8}$ for $0<u<1$ gives a sufficient 18 million at $u=.0019$ and failure probability below .001. The inverse square root is then accurate to .001. A traceable reference and transport of that precision to the test source are additional. Check offsets, response linearity, bandwidth, heating, added amplifier noise and long memory separately. The .01 is conditional on the full bias bound. Add independent calibration failure probabilities for an unconditional bound. No apparatus calibration was performed here.

## Numerical checks

* [Gram matrices](reflection-gram.csv) and [refinement](reflection-data.csv). A tent of unit height, center $t$ and half-width $a$ has Laplace transform $e^{-(t-a)k}(1-e^{-ak})^2/(ak^2)$. Compare adaptive spectral quadrature with independent double integration by split Gauss–Legendre panels in time. The held-out tent comes within .01 of the reflection axis. Its inclusion increases the two-node error from $1.8\times10^{-5}$ to .0035. At 64 nodes per half all errors are below $10^{-14}$. The smallest eigenvalue changes from about $+.0000998$ to $-.11468$ under the wrong reflection. Also check the second Wick degree and the kernel of Wick exponentials on these four tests.
* [Frequency cutoff](reflection-cutoff.csv). For the unit tent $(1-|t|)_+$ the variance is $4\log(2)/\pi$ by integrating the squared sinc transform, or by rescaling [42I](localenergy-proof.md). Integrating against the derivative of its translate by .5 gives $5/8$, so the commutator coefficient is $5/4$. The frequency cutoff 8192 leaves errors below $2\times10^{-8}$ in these two numbers. The derivative energy should be two and still misses by .000233. Its tail falls more slowly. These are deterministic cutoff and quadrature effects.
* [Clustering](reflection-cluster.csv). For two standardized Gaussian readings of correlation $\rho$ with common variance multiplier $V$, the conditional product mean of the cosines is $e^{-4V}\cosh(4\rho V)$. Even as $\rho\to0$, the random-scale case keeps covariance .02530. A displayed residual of order $10^{-18}$ at the Gaussian limit is roundoff.
* [Direct simulation](reflection-sampling.csv). Gaussian draws and independent variance choices per realization, seed 4210, 9,138, 100,000 and 1,000,000 fresh samples per alternative. The first sample means are .12519 and .20521. Largest absolute discrepancy across all six runs is 1.40 estimated standard errors rounded upward. Sampling error is distinct from systematic calibration and integration error.

The quantum reconstruction predicts the same single-probe law as the corresponding real process. The commutator test above checks the math of continuation. It is not a measurement of a noncommuting pair.

## Replay

Use the [specified environment](README.md#replay) in a disposable working copy from its root.

~~~bash
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/reflection.py
python3 -B OpticalStates/reflection_plot.py
~~~

Five tables and a figure reproduced byte for byte.
