# 42B · A failed sensitivity test

[Explanation](randtime.md) · [Proof](randtime-proof.md) · [Protocol](randtime-protocol.md)

## Instrument and predeclared failure

Use the [42A sources](pairblind-proof.md), chamber pitch 1.5 and amplitude decay .2 in inverse $2\tau$ units. On each independent trigger choose the **physical** stopping time uniformly from $[-.25,.25]$ in $2\tau$ units. Release just that stored mode onto the [42A balanced splitter and counters](pairblind-check.md). Gate on the complete release after the stop and retain all launches including no counts, late arrivals, multiple records and lost transfers. Assume .70 and .60 detection efficiencies with independent .001 dark probabilities per window. Separate repeated launches beyond the gate and recovery time.

Write $\mu$ for mean stored number and $p_2$ for two stored. For these two sources there are at most two photons. With $u=.35,v=.30,d=.001$ the conditional no-click generating function evaluated at $1-\alpha$ is $1-\alpha\mu+\alpha^2p_2$ before dark events. Inclusion and exclusion gives

$$
 p_{11}=d^2+d(1-d)(u+v)\mu+2(1-d)^2uv\,p_2 .
$$

The common mean is .0726664. A has $p_2=0$, B has $p_2=.000025375$. Their [coincidences](randtime-test.csv) are 48.19 and 53.50 per million respectively. The difference is 5.32 per million. With the planned systematic allowance of ten per million **per prediction**, no number of launches gives the stated robust classification. Reject the proposed diagnostic at that precision. Uncontrolled gate correlations, response dispersion, source impurity, transferred mode loss, dark counts, recovery and unequal acceptance all need independent calibration. Noise added only to the timestamp leaves the cancellation intact.

A sensitivity calculation ignoring systematic errors gives a sufficient 68,529,623 launches, choosing B for at least 3,485 coincidences. The bound is the exponential of minus sample size times the smaller Bernoulli relative entropy from midpoint to hypothesis. The simulation uses 100,000 batches with seed 4202. The [broader windows](randtime-window.csv) are diagnostic. For these specified sources [whole-pulse counting](pairblind-check.md) gives a much larger signal with 1,028 launches under its assumptions. None of these tests uses a measured data set. Conventional quantum optics gives exactly the predictions here. Classical field propagation gives the same linear filter and requires an additional model for number records.

## Checks, including the failed approximation

* Direct integration in both frequencies uses the polynomial kernel. [Independent propagation](randtime-data.csv) drives each Legendre mode through the causal oscillator in time using spherical Bessel functions and contracts the resulting amplitudes. For a three-time source the direct double probabilities vanish to roundoff at −1, 0 and 1. The original one-time source gives about .00120 at −1 and .000789 at 1 at pitch 1.5 and decay .2.
* The first nine-mode implementation failed. The factor after six differentiations contains degree ten, and the pair polynomial adds two. The corrected expansion retains degrees zero through twelve. [Truncation controls](randtime-ode.csv) retain the nine-mode error of $6.83\times10^{-5}$ in mean occupation. With the full basis, start at −160, DOP853 relative tolerance $10^{-11}$ and absolute $10^{-13}$, all cases agree to $2.1\times10^{-12}$ against $10^{-8}$.
* [Quadrature](randtime-grid.csv) at 96 timing nodes reduces the spectral integration error from .000704 to below $3\times10^{-14}$ as the order rises from 12 to 96. At spectral order 192, increasing the timing order from two to 16 takes the discrepancy below $10^{-12}$. [Plot samples](randtime-time.csv) have no statistical interpretation. Exact zeros are clipped at $10^{-18}$ before logarithmic plotting and lie below the displayed scale.

Run [randtime.py](randtime.py) and [randtime_plot.py](randtime_plot.py) under [Replay](README.md#replay). Six tables and the figure reproduced exactly.
