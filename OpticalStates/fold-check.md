# 38R · A momentum test and independent checks

[Reader](fold.md) · [Kinetic audit](fold-proof.md) · [High-accuracy theorem](fold-price.md) · [Prior comparisons](fold-protocol.md)

## Instrument

Prepare the uniform rotor ground mode and an independently verified number-one input. Compare the piecewise-linear profile with return fraction 0.1 and a reference operation that sends the rotor to the positive first momentum eigenstate. Only the reference endpoint is specified. An ideal angular momentum shift can be calibrated independently, for instance by preparing the reference mode directly. The discontinuous ramp is not a proposed finite-energy implementation. An optical analogue can use angular modes on a ring, a phase mask and a calibrated mode sorter. The Fourier powers are the same, while the rotor kinetic energy need not be the energy of an optical beam.

Record the presence of momentum $+\hbar$ on **every** launch, including failures, with the other channels resolved as far as possible. Both ideal models predict zero probability of return to the ground state. Consequently using just the blank as a test fails. The skewed imprint predicts $p=0.79961257$, the reference predicts 1. This is an ordinary diffraction and measurement comparison. Classical phase modulation gives the same relative intensities. A single rotor momentum outcome assumes the quantum readout rule.

The [predeclared test](fold-test.csv) uses 284 independent launches at the unknown setting. Above 0.89980628 challenge the specified fold. Below it challenge the pure shift. Require agreement under both assignments of unresolved events. Conditional on at most 0.01 adverse bias per hypothesis, the one-sided Hoeffding bound is $\exp[-2N((1-p)/2-0.01)^2]<0.01$. Do not tune the decision using other profiles, input numbers or momentum bins. Verify alignment, initial momentum purity, edge rounding, free evolution, unwanted radial modes and momentum sorting on separate controls. For example allow 0.004 for preparation and sorting, 0.003 for phase error and 0.003 for drift and residual motion. A uniform phase error $\xi$ shifts a mode probability by at most $2\xi$ for $n=1$, so the phase allocation alone requires $\xi\le0.0015$ rad under that conservative estimate. This precision is unverified. Calibrations have their own risk.

A signed mean estimated from a cutoff can be misleading. If a separate bound $K$ on the mean kinetic energy in rotor units is available, the magnitude omitted beyond $|k|=M$ is at most $K/(M+1)$. Without a moment bound, low missing probability gives no such guarantee. The finite test is for one specified outcome, not for infinite kinetic energy.

## Reproduction

Use the [pinned environment](README.md#replay). The [solver](fold.py) and [plot](fold_plot.py) use no randomness.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/fold.py
python3 -B OpticalStates/fold_plot.py
~~~

* [Exact table](fold-data.csv) and [spectral orders](fold-orders.csv) compare analytic branch integration with FFT propagation on a uniform angular grid. [Grid tests](fold-grid.csv) refine 200 through 819,200 angles. Report the kinetic expectation independently by finite differences. At half imprint the sharp ramp's discrete cost grows to 83,003, while the 0.1 return gives 2.77778.
* The raw left-endpoint Fourier quadrature misses the $10^{-9}$ amplitude goal at the discontinuous half ramp even on the finest grid (error $1.22\times10^{-6}$). A midpoint rule for each integrand restores agreement. In the loop in raw(), for $d=0,r=0.5$, replace the sampled coefficients spec[k] by $\exp(i(0.5-k)\pi/N)$ times spec[k]. This is exactly a shift by half a mesh on the open ramp. The maximum error over $|k|\le16$ at $N=12800,204800,819200$ becomes $5.27\times10^{-8},2.06\times10^{-10},1.29\times10^{-11}$. The table deliberately retains the raw errors. The continuous folds meet the resolved target at the finest grid. No such convergence removes the singular energy.
* [Momentum cutoffs](fold-trunc.csv) are separate from the spatial grid. With $\delta=0.1$ and $n=1$ the range $|k|\le4$ contributes 0.84894 signed units. At 64 it contributes 0.000293 and at 16,384 less than $2\times10^{-11}$. At the discontinuous half ramp the truncated mean approaches a symmetric principal value but the absolute first moment keeps growing.
* [Smoothed triangle](fold-smooth.csv) multiplies each cosine coefficient by $e^{-\sigma^2k^2/2}$. At $\sigma=0.1$ the first false blank is about $9.04\times10^{-7}$, no longer zero. A [nonuniform preparation](fold-ready.csv) instead permits a smooth profile with exact cancellation. Check its overlaps by adaptive spatial quadrature for $n=1,2,3,11$.
* [Sharp coefficient](fold-price.csv) and [independent integration](fold-ode.csv) compare DOP853 with piecewise Legendre quadrature at four orders on a dyadic mesh. The former accumulates the return length, complex overlap and kinetic integral together. The latter integrates the return weight analytically using $\tan(x/4)$ and then integrates each observable separately. At $\epsilon=10^{-6}$ the two losses agree within $10^{-14}$ and the normalized costs within $10^{-9}$ relative. The $10^{-9}$ absolute target applies to bounded probabilities. The simple and shaped folds in each row have the same return length but different loss.

## Assessment

One scalar profile determines the clock overlap, and its gradient gives the mean kinetic cost. The calculation does not supply the action scale, a force-free implementation, a binary record or a physical reason for suspending the rotor. The next issue is whether a kinetic term left on throughout the gate permits a less costly directed record.
