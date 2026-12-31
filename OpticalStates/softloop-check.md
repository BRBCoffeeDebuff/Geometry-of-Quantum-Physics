# Sensitivity to narrow failures

[Reader](softloop.md) · [Proof](softloop-proof.md) · [Literature and protocol](softloop-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B softloop.py
OPENBLAS_NUM_THREADS=1 python3 -B softloop_plot.py
~~~

[Error sweep](softloop-data.csv) · [Critical rates](softloop-trials.csv) · [Narrow disturbances](softloop-narrow.csv)

The scalar minimum uses derivative bracketing and a separate bounded objective search, agreeing within $10^{-8}$. At 161 logarithmic mean errors the values decrease and fall between the weaker certificate and the one requiring a uniform bound. Arc integration of [51J's background control](hexloop-check.md) above $10^{-6}$ satisfies the uniform bound. Another control uses an uneven traversal and a Gaussian-shaped admixture of a random lamp repeated every half turn. At width .005 radians its mean error is about .000353 and its peak nearly .125. Its mean squared speed rises to 11.06. Costs are computed from the derivatives of the probabilities on a 72,000-point grid. This is a numerical stress test rather than a continuous upper guarantee.

For the sole proposed test take independent uniform continuous directions, immutable three-label observations, fair signs and exact calibration. Under the null $E\le1$ the average error is at least $e_c=2.365344915\ldots\times10^{-6}$ from the full certificate. Reject only for zero mistakes in 1,266,509 trials, since $(1-e_c)^N\le.05$. No mistaken or missing trial may be ignored. The weaker calculation would require 99,504,727 trials. These are alternative bounds on the same risk. The stronger per-axis criterion $\epsilon<.000545134287\ldots$ cannot be verified from the average alone. For a true error $10^{-6}$ the zero-mistake design has power only about .282. It has power one at exact perfection.

A finite angular grid can be perfect at the sampled points without controlling the intervening angles. Unverified preparation regularity, a stored setting acting as another outcome or a mislabeled orientation invalidates the use of this test. It does not distinguish classical and quantum realizations of the same probability curve.
