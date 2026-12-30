# Variance test with two different tail assumptions

[Guide](depth.md) · [Proof](depth-proof.md) · [Protocol](depth-protocol.md)

On unmarked starts measure $Y=\sqrt{2/N}\sum_i P_i$ with calibrated, phase-aligned homodyne channels. Calibrate both local variance budgets and local means independently using separate settings, with simultaneous upper bound $x\le2.005$. The null depth at most five implies $\mathbb E Y^2\ge .13504947$ even with offset. The 16-mode alternative is centered and has $\mathbb E Y^2=.125$. Phase errors, gain, hidden loss and electronic contributions must be controlled. Use **one** of these designs, assuming independent identically prepared starts. Listed 1% errors are conditional on the calibration and preparation assumptions. Budget calibration failures separately for a combined claim.

1. If the measured collective law is centered Gaussian with variance bias at most .001, take 11,300 starts. Reject the null for mean squared reading below .12993237. [Chi-square tails](depth-test.csv) use the least favorable variances .13404947 and .126, with about .01 errors. Use the full quantile in [code](depth.py). Testing Gaussianity with a few input histograms is insufficient.
2. Under exact centered local thermal laws but arbitrary dependencies, clip $Y^2$ at $L=802$ and allow .001 total bias in the resulting mean. Here $Y^2\le\sum_i 2P_i^2$. Convexity gives
$$
 \mathbb E(Y^2-L)_+\le Nx\,\mathbb E(Z^2-25)_+\le .00003555
$$
at $x=2.005$ with $Z$ standard normal, by averaging the positive parts of $2NP_i^2-L$. Standardize the clipped readings to $[0,1]$. Their moment generating function is bounded by that of Bernoulli variables with the same mean by convexity. Thus the two error bounds are $\exp[-m\,{\rm KL}(t/L\,\|\,u/L)]$ at threshold $t=.1300069651438$, using the corresponding least favorable clipped means $u$ in [the calculation](depth.py). Reject for sample mean below $t$. This sufficient bound takes 61,027,390 starts. It is deliberately conservative. Unknown marginal tails can invalidate it. Include every start and independently bound clipping, dropouts and readout bias.

Agreement with the prepared alternative alone cannot identify the state. Both tests are within quantum mechanics.

## Replay

Run `python3 -B depth.py` and `python3 -B depth_plot.py` under the [pinned setup](README.md#replay) in this directory. Python 3.12.14, no simulation randomness. Four CSVs and the [plot](depth.png) reproduced byte for byte. [Bounds](depth-data.csv) solve a scalar equation. [Independent optimizer](depth-partitions.csv) enumerates 83 partitions across five cases, giving SLSQP each pair of noise budgets and individual product inequalities separately. All best values agree within $10^{-6}$. The first run on 4/2/2/1/1 returned a failure flag at tight tolerance. Restarting from relative variance 1.05 with tolerance $10^{-9}$ succeeded and changed the objective by under $10^{-10}$. Both values are retained. [Number mixture](depth-number.csv) uses 24 terms, with absolute omitted weight below $1.3\times10^{-23}$ since each displacement is unitary. [Plot code](depth_plot.py). No physical trials.
