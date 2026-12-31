# Finite bounds for one attenuator with no mode count

[Reader](movecost.md) · [Proof](movecost-proof.md) · [Literature and protocol](movecost-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B movecost.py
OPENBLAS_NUM_THREADS=1 python3 -B movecost_plot.py
~~~

[1,349 rows](movecost-data.csv) · [Code and rational verification](movecost.py) · [Plot](movecost_plot.py)

## Checks

For six weights solve the tangent equation by a bracketed root, maximize the ratio separately by bounded scalar optimization and integrate the two weighted normal densities directly. Tolerance $10^{-7}$. Slope rows contain the two rates at tangency, analytic and integrated slopes. In profile rows value is the single-pair excess, reference the tangent bound clipped at one and extra the concave envelope. Estimate rows scan weights for the optical comparison. Exact gives the weight, shift, supremum and mixture weight for a fixed blank level. This is a numerical evaluation of the scalar formula. The conservative coefficient at weight five also has a rational certificate independent of floating point.

The atoms rows compare increasingly separated two-point preparations with the limiting envelope for three budgets. Columns extra, se and trials store shared distance, active fraction and normalized squared budget. At shared distance eight all three are within $10^{-7}$ of their limits. Sample rows use actual independent normal vectors in dimensions one and twelve with 12,000 and 120,000 trials per arm (seed 55704). Extra gives dimension. Compare weighted differences to six sampling standard errors plus five observations. Couplings in the proof do not require correlated experimental gates.

In the comparison row, ordinary binary relative entropy is 0.39519, below the available Gaussian relative entropy bound $U/2=0.57143$ obtained by averaging over coupled pairs. Thus that simpler argument cannot exclude the example. The weighted test does. This example uses the specified blank false alarm and efficiency, independent of choosing the most favorable weight.

## Prospective test

Use a single incident pulse of coherent mean photon number two, a splitter transmitting one eighth, 80% detection efficiency and 1% independent background probability. Keep the phase fixed. Interleave 200,000 independent blank and 200,000 pulse gates, recording any count including multiple arrivals. Keep all launches. Conventional photon counting gives $1-0.99e^{-0.2}$ by thinning. A classical intensity meter with an assumed Poisson law gives the same. Test only the weight five inequality. The continuous weight scan is descriptive.

Calibrate transmission, phase, leakage, gate loss, recovery, accidental events, afterpulsing and the independence and Gaussian law at the unused port. In a monitored analogue, bound $B$ by the average squared difference from matched noise replays normalized to the actual unused-port variance. Include every informative output and control rare changes with a known tail bound. This is a bound on the input laws. Drawing unrelated blank and pulse states can give an arbitrarily loose coupling. The test cannot establish its own transport budget from two click rates.

For an illustrative design require $t\le0.126$ and $B\le8.5$, and joint error at most 0.006 on calibration including upward blank correction 0.0002 and downward pulse correction 0.002. Use one-sided exact binomial rate bounds with error 0.002 each. Reject only if the corrected pulse lower bound exceeds five times the corrected blank upper bound plus $0.1(8.5)(0.126)/(1-0.126)$. False rejection is bounded by 1% under the premises. At hypothetical totals 2,000 and 37,891, corrected rates are 0.010857 and 0.184940, against a ceiling of 0.176827. The required squared transport is then at least 9.063 approximately. Without an independently bounded budget this remains a conditional analysis. No experimental counts were collected.
