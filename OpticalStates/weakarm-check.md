# Worst-case tests and finite precision

[Reader](weakarm.md) · [Proof](weakarm-proof.md) · [Literature and protocol](weakarm-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B weakarm.py
OPENBLAS_NUM_THREADS=1 python3 -B weakarm_plot.py
~~~

[351 rows](weakarm-data.csv) use 27 priors, four rotation angles, two phases, six arbitrary local Haar gates per preparation and a deliberately nonlocal control. Seed 54025. The script propagates every input column, forms the entire positive error matrix from the outgoing occupations and diagonalizes it for the worst input. It checks a probe with an orthogonal external record by tracing that matrix. No optimizer uses the proposed bound. Absolute violation tolerance $10^{-9}$. The forbidden central operation leaves the matched wave intact and sends a known orthogonal wave to silence. Independent phase errors can leave every count total unchanged. The near-dark experiment has reference failure $0.0000099999$ and worst-case failure $0.50158$ at the smallest weight. No grid point is an independent launch.

### A possible all-trial test

Choose the equal three-arm source, three isolated binary meters and a held-out signal chosen in advance. Under identical independent launches, zero unusual totals in 40,000 reference trials gives a one-sided 99.5% upper confidence bound of $1-0.005^{1/40000}$ on the failure probability. Multiplying by four for the maximum possible squared error and nine for the theorem gives an upper bound about 0.00477 on the held-out failure probability. Use a one-sided 99.5% exact binomial lower bound from a separate 40,000 launches there. Reject at combined size at most 1% if the lower bound exceeds the propagated upper one after all calibration allowances. For nonzero errors use the exact binomial upper bound as well. This example spends the error budget on one contrast.

Characterize independently the input weights and coherence, single-excitation contamination, isolation of the sites, trial definition, time windows, meter loss, background and dead time. With uncertain weights maximize the multiplier over the calibrated confidence region. With additive absolute uncertainty in the true reference failure, add it **before** multiplying by 36. Subtract held-out bias from the lower limit. Treat unresolved calibration trials as failed and unresolved test trials as successful for conservative rejection. An unstable apparatus or source leakage can invalidate the comparison. No experiment or independent evidence against quantum mechanics is claimed.
