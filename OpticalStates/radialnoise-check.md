# Sampling and testing a variable-variance reader

[Reader](radialnoise.md) · [Proof](radialnoise-proof.md) · [Literature and protocol](radialnoise-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B radialnoise.py
OPENBLAS_NUM_THREADS=1 python3 -B radialnoise_plot.py
~~~

[1,564 rows](radialnoise-data.csv) · [Code](radialnoise.py) · [Plot](radialnoise_plot.py)

## Numerical tests

Seed 55622. Background means 0.04, 0.5 and 0.006. At unit input the first case predicts a one-count probability of 0.362637. Taking just the integer part of the squared radius divided by twice the spacing gives 0.245337 while retaining the correct quiet probability. Rows marked no_conversion test this failure. Curve rows contain the ideal variance in v, the mean actually produced by the tangent linear variance in value and the linear variance in reference. At eight input units that simple variance gives mean 2.758 in place of 6.44. This control uses the same fixed reader throughout.

Sum rows recursively place the largest card uniformly, retaining the record highs before it and adding one. The remaining geometric mass is bounded by $e^{-32}$. All bin differences against direct Poisson probabilities are below $10^{-8}$. Bin 8 combines all counts at least eight. For cycles rows independently simulate two blank components, two added components and a random permutation by deleting uniformly sized cycles. The cycle of the first symbol has length uniform on 1 through $k$ by counting permutations, and the remaining permutation is uniform. This gives the same recursion. Bernoulli rows sample a geometric number directly, then use successive independent record indicators. Late rows use the cycle sample with 37.5% retention plus compensating background. Runs of 8,000 and 100,000 trials check each bin against six standard errors plus five observations. These are dependent numerical diagnostics. The proof covers the full distribution.

## A possible laboratory check

The optimized reader and ordinary counter have identical count laws. Test the cost bound only if an independent instrument can observe the **specified** pair, normalized by calibrated blank noise. Use randomized blank and unit pulses, identical mode, fixed phase reference, stable gated electronics and 50,000 fresh trials per arm, then an independent 50,000 pulse samples for the pair. Keep all launches. Verify Gaussian shape, zero means, equal variance, absence of clipping, independence of records and no other informative route to the reader. Monitor gain drift with interleaved known noise, and dead time, dark triggers, threshold drift and pileup with spaced reference injections. Source intensity fluctuations and stray signal paths would invalidate the interpretation.

One primary inequality uses any-count rates. Take an upper blank bound $x$ and lower pulse bound $y$ by exact one-sided binomial limits of error 0.003 each, widened by 0.0005 and 0.003 respectively. For known zero mean an upper variance bound is $2m\hat v/\chi^2_{2m,0.002}+0.05$, where $\hat v$ is mean squared radius divided by two. Require all systematic allowances including blank normalization independently established with joint failure at most 0.002. Reject the pair-only law if this upper bound is below $\log(x)/\log(y)$ for $0<x<y<1$. The total error bound is 1%. No other count thresholds or backgrounds are primary.

For illustration, 1,961 blank clicks, 28,414 pulse clicks and measured variance 3 give required variance at least 5.447 against an upper bound 3.089 (design row, value and reference). These are **hypothetical**. Rejection concerns the two-component record as the only signal. There is no test of all geometric models here.
