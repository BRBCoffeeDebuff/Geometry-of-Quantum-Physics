# Independent check of the split-vote threshold

[Reader](splitvote.md) · [Proof](splitvote-proof.md) · [Search](splitvote-protocol.md)

Run from OpticalStates in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B splitvote.py
OPENBLAS_NUM_THREADS=1 python3 -B splitvote_plot.py
~~~

[The positive parent](splitvote-data.csv) is summed in both orders, expanded to eight patterns per axis and compared with effects directly pulled through the three Kraus operators. Marginal errors are below $2\cdot10^{-16}$. At and below the claimed threshold, positivity holds within $10^{-10}$. Extending the same formula above threshold gives a negative eigenvalue. It is the independent upper bound in the proof that excludes *other* parents there.

[Independent polygon optimizations](splitvote-polygon.csv) use every ordered pair of four outcomes and every direction on a regular polygon. They impose the full linear marginal constraints with no restriction on how the flags are paired. The inscribed polygon is feasible inside the unit disk. Scaling its vertices by $\sec(\pi/m)$ for $m$ sides contains the disk, giving a relaxation. For 1,024 sides the numerical bracket is .90155669 to .90156094. The fair weak-sign control attains the agreement-only threshold with eight directions. The floating optimizations support the proof and are not rigorous interval certificates. Two tables and a figure reproduced byte for byte.

The interval separating the tests is small. At .903 visibility the refined score excess at the specified flag rates is about .000880. It is below the .005 per-hypothesis error allowances in [49V](unanimous-check.md). The exact mathematical distinction does not justify a new experiment at that precision.
