# Checking Gaussian indicators and the information cost

[Reader](manymarks.md) · [Proof](manymarks-proof.md) · [Literature and protocol](manymarks-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B manymarks.py
OPENBLAS_NUM_THREADS=1 python3 -B manymarks_plot.py
~~~

[1,501 rows](manymarks-data.csv) · [Calculation and simulator](manymarks.py) · [Plot](manymarks_plot.py)

## Exact finite display and independent sampling

Seed 55623. Three backgrounds 0.04, 0.7 and 2.4, signal means 0, 0.002, 0.8 and 3.2 above blank and caps 1, 3 and 12. Source rows list threshold, shift, and selection probability in value, reference, extra. The blank selection index is immaterial. Analytic rows enumerate which coordinate is written and propagate the normal tail probabilities from the largest index down. All display probabilities agree with the capped Poisson law to $10^{-8}$. Extra gives the broken control, shifting only to the nonnegative part of the threshold with no correction for misses. It differs by over 0.01 in at least one bin in every test with excess mean 0.8 or 3.2. Sample rows instead draw the index, independent normal coordinates and return the greatest active index. For 12,000 and 120,000 launches the bound per bin is six binomial standard errors plus five observations. Value, reference, extra are frequency, prediction and standard error. Neither the reader nor the sampled Gaussian background uses a sampled target count. The **writer** uses the target cumulative probabilities explicitly.

Finite rows compare actual mean cost, relative entropy of the capped output and full relative entropy. At mean 3.24 against 0.04, caps 1, 3 and 12 require at least 2.948, 8.096 and 11.038 units respectively. The full-output lower bound cannot be used on a saturated display without further assumptions.

## Unbounded display

In full rows, index is the upper summation limit $n$ without merging the remaining Poisson tail. Value, reference, extra are cost, lower bound and truncation bound. With $N\sim\Pi_\lambda$, use $d_i^2/2\le2(L_i+\lambda)$, $i\log i\le i^2$, the stochastic order in the proof and Poisson factorial moments to bound omitted cost by

$$
 \frac{2}{\rho}\big[(b+\lambda)\Pr(N>n)+(1+|\log b|)\lambda\Pr(N\ge n)+\lambda^2\Pr(N\ge n-1)\big].
$$

This is below $10^{-8}$ on the grid. It excludes floating-point error. Log tail inversion handles rare blank flags. Envelope rows give analytic upper bound, computed cost and lower bound. At mean 10,000.04 the constructed cost 191,879 still exceeds the bound 114,293 by about 68%. The leading coefficient comes from the limit proof.

## A finite test with no assumption about the blank count law

Suppose a recording apparatus has independently bounded the total average squared shift divided by two at **2.25 or less** for the test pulse. This requires a model of the accessible modes, blank whitening, noise independence and an external upper bound on unmonitored writing. Observing a few coordinates gives only a lower bound on that cost. If the total bound is unavailable the test is conditional. Use 50,000 randomized gates per arm, blank and unit coherent pulse, with conventional mean background 0.001 and efficiency 80%. Direct Poisson prediction for any count is about 0.0010 and 0.5511. Include every gate, also when there are multiple marks. Calibrate optical power, dark rates, jitter, leakage and recovery separately, verify no afterpulsing between gates, and disallow direct knowledge of preparation at the reader.

The only primary event is any count. Take exact one-sided binomial upper blank and lower pulse limits, error 0.003 each, and widen by 0.0002 and 0.003. Require joint failure of these bias budgets and the independent writing bound at most 0.004. When corrected rates obey $0<x<y<1$, reject only if the binary relative entropy in the proof exceeds 2.25. Its monotonicity in this region and the union bound control false rejection at 1%. The design row illustrates 50 blank and 27,556 pulse events, giving 2.782 units required with corrected bounds 0.001656 and 0.541993. These are planning numbers. Such a result would exclude this additive independent recording model under the calibrated budget. It would not distinguish ordinary Poisson emission from coherent-state counting.
