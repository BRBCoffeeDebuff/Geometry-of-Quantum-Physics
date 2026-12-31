# A measured variance at a balanced difference port

[Reader](copyblank.md) · [Proof](copyblank-proof.md) · [Literature and protocol](copyblank-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B copyblank.py
OPENBLAS_NUM_THREADS=1 python3 -B copyblank_plot.py
~~~

[937 rows](copyblank-data.csv) · [Code and exact arithmetic](copyblank.py) · [Figure](copyblank_plot.py)

## Checks and failure cases

Seed 55701. For candidate rows the two amplitudes, minimum candidate variance, pulse probability, threshold and upper mixing weight occupy the last six columns. Coefficients rows give $A,B,C$, deterministic pulse ceiling, blank and pulse rates. Curves give amplitude, quadratic, normal ceiling, and ceiling at fixed mean. Grids list spacing, optimized variance, contact prediction and difference. An independent linear program uses a grid of radii from zero to about seven with constraints on mean length and event probability. Refine spacing from 0.08 to 0.001. In the main example the excess over the continuous bound falls from 0.000282 to about $5.5\times10^{-8}$. Probability residuals are checked to $10^{-7}$ or tighter. A first version minimizing squared **length deviations** returned 0.118 on the coarse grid. It allowed the mean length to exceed the length of the mean without charging for it. Replacing that objective with $E R^2-d^2$ restores the correct variance.

The third-count question and the $d=1.5$ example also pass the contact and numerical grid checks. At $d=1$ with means 0.01 and 0.21 on the first-count question the candidate has positive linear coefficient. Reject this extension to unknown directions. A different deterministic mean of about 2.342 also hits the primary event with no excess, violating the independent mean calibration.

For 10,000 and 200,000 trials, compare empirical direct rates and difference powers against six standard errors. In the larger run the simulated pulse rate is 0.20560, the independent excess is 0.7953 with standard error 0.0063, and the shared-shift excess is −0.0031 with error 0.0045. Here value, reference, se and trials report simulated quantity, prediction, error and sample size. Hidden rows show only the unused coordinate. The nonadditive two-point law preserves variance with a non-Gaussian difference.

## Prospective test

Use an engineered two-component analogue with independent Gaussian blanks, a calibrated mean field vector, and matched phase references. Randomly choose either the direct event reader or a balanced subtraction of two fresh copies. Include every launch. Measure the mean squared length of the full difference vector, subtract the corresponding blank-pair mean and propagate the uncertainty. With a coherent optical reference, the standard states at the splitter outputs have amplitudes $(\alpha+\alpha)/\sqrt2$ and zero. A quadrature monitor still has blank noise. The ordinary counting comparator uses a unit input, 80% efficiency and dark mean 0.04, including multiphoton input. Mapping a quadrature monitor to a complete hidden record is an **additional premise**. An optical dark counter alone cannot do it.

One primary joint test uses 200,000 independent direct gates for each input, and separately 200,000 independent paired gates for each difference power. Use one-sided exact binomial limits of error 0.002 each on direct two-or-more rates, increasing the blank bound by 0.00005 and decreasing the pulse bound by 0.003. For 156 and 41,131 hypothetical direct events these give 0.0010274 and 0.20006. Require calibration to guarantee mean norm in $[1.98,2.02]$, variance at most 12 for each squared-length observation, and net difference bias at most 0.05. Then Chebyshev at error 0.002 gives an upper limit on $V$ of observed excess plus $\sqrt{24/(200000\cdot0.002)}+0.05$. At observed zero this is 0.295, below the required 0.421 approximately. Reject only on separated bounds. Give the remaining 0.004 error to joint calibration for a total at most 1%. No inference if the moment cap or coverage is unknown.

Characterize mixer gain, leakage, phase jitter, reference correlations, readout clipping, duty cycle, dark triggers, recovery and coincidence resolution using independent injections. Shared phase noise or unmonitored common control can suppress the signal. The rejection is specific to independent Gaussian-background writes with the stated mean and complete mixer action. All other cases are diagnostic.
