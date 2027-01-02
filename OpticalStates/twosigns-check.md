# 58Z · Three reports, one sealed number and a failure case

[Reader](twosigns.md) · [Proof](twosigns-proof.md) · [Literature and protocol](twosigns-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twosigns.py
OPENBLAS_NUM_THREADS=1 python3 -B twosigns_plot.py
~~~

[204 comparisons](twosigns-data.csv) · [16 elementary cases](twosigns-control.csv) · [Calculation](twosigns.py) · [Plot](twosigns_plot.py)

Direct diagonal amplitude multiplication enumerates all three signs. For a noisy hint integrate the joint density of the signs and Gaussian clue and compare with conditioning on the first sign and using the variance of the estimated last sign. Discarded Gaussian tail probability is below $4\times10^{-33}$ for truncation at twelve standard deviations beyond the outermost mean. Integration targets $10^{-13}$ absolute and $10^{-12}$ relative error. The two calculations differ by less than $7\times10^{-17}$ at tolerance $10^{-8}$. Control rows check positivity, both calibrated means, all eight sign probabilities, zero difference and the nonzero product residual. These are expectations, without experimental sampling.

### A short bench protocol

Predeclare a balanced preparation, $c=0.6$ and a single comparison of fresh probes versus the complete list. Use 5,000 independent launches. Keep the first report, seal the signed line height with a separate timestamp, then retain both subsequent labels and that height. In 33G units the centered height is the calibrated bin average of the integrated voltage divided by $H$. The score lies in $[-1,1]$. With probability at least 0.995 its sample mean differs from its expectation by at most $\sqrt{2\log(400)/5000}<0.0490$.

Independently bound total systematic shifts of each prediction by 0.015 with simultaneous failure probability at most 0.005. For example a certified 0.0025 error on $M$ contributes at most 0.005. The remaining budget includes unequal yes rates, later disturbance, feedthrough into the sealed file, saturation and preparation error. Calibrate both endpoints, insert known intermediate loads, randomize the assignment of physical probe units and verify that the line is isolated before either label. A contrast quoted only from the first probe is insufficient.

Above 0.0706 reject the fresh model, below it reject the specified complete list, only if the conclusion holds under every completion of missing or invalid launches. This discriminator may fail to flag data inconsistent with both. The noisy hint and symmetric hidden bit are exploratory controls. No claims of significance across the plotted settings. No initial single photon is required to build this wave analogue. Access to an extra physical record of the stated share is required.
