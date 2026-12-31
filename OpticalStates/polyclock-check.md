# Exact groupings and an independent measurement

[Reader](polyclock.md) · [Proof](polyclock-proof.md) · [Literature and protocol](polyclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B polyclock.py
OPENBLAS_NUM_THREADS=1 python3 -B polyclock_plot.py
~~~

[Three-column receivers](polyclock-data.csv) · [Exhaustive search](polyclock-brute.csv) · [Rotation scan](polyclock-curve.csv)

For each $q=3,\ldots,10$ enumerate all $3^{q-1}$ partitions with the first vertex assigned to the first label, which fixes an irrelevant permutation. Sum complex roots within groups. The optimum agrees with the formula to $10^{-11}$. Separately propagate the three-mode input through the $q$-row matrix, group the probabilities, and integrate them over the decoder's arcs. Sixteen Gaussian nodes per smooth piece suffice for absolute errors below $2\times10^{-15}$, against $10^{-8}$ required. A two-row matrix has Gram defect one and is rejected. The largest checked group has 4096 rows. There is no sampling seed.

At $q=3,4,6$ the errors are 0.110152, 0.167244 and 0.162381. In the fully covariant limit with support on the three orders, error is 0.177598. A second recorded angle can matter if its transformation is unconstrained. If it rotates in common with the first, the difference is invariant and the full-circle comparison above applies. No test of the internal symmetry of a physical detector was performed.
