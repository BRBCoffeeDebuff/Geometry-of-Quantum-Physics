# Feasibility checked from both sides

[Reader](tilted.md) · [Proof](tilted-proof.md) · [Literature and protocol](tilted-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B tilted.py
OPENBLAS_NUM_THREADS=1 python3 -B tilted_plot.py
~~~

[Full grid](tilted-data.csv) · [Threshold and controls](tilted-checks.csv)

Direct occupation vectors give the six-state Gram matrix and, by Fourier projection, the five sector weights. In the feasible region the code stacks the rotated seed responses, recovers their amplitude map from a pseudoinverse on the actual occupied span, verifies that it is isometric there and scores both ends of all three axes. In the infeasible region it independently constructs the eight null spaces of the wrong-symbol matrices by singular value decomposition and tests the diagonal witness on each one. The sign of its target value is checked against the cubic.

Across 801 grid values and 11 tests including both boundary signs and offsets of $10^{-6}$ the largest reconstruction or completeness residual was below $1.7\times10^{-14}$. Witness eigenvalues are checked to $10^{-10}$, other defects to $10^{-8}$. At $h=.75$ the weaker edge lacks .0097281 of the required weight, giving uniform error at least .00001296. This is a lower bound, not a measured error estimate.

A count of polynomial zeros alone allows two photons at any strictly interior imbalance. It fails as a sufficient criterion above the cubic root. No claim about a laboratory transition follows without preparing the stated two-photon mode and establishing a sufficiently accurate joint measurement.
