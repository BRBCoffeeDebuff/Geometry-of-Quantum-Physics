# Direct computation and polygon controls

[Reader](bitcut.md) · [Proof](bitcut-proof.md) · [Protocol](bitcut-protocol.md)

Run from OpticalStates in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B bitcut.py
OPENBLAS_NUM_THREADS=1 python3 -B bitcut_plot.py
~~~

The [189 checks](bitcut-data.csv) compare input operators from direct Kraus propagation with the planar formula to $10^{-10}$, test angles and signs including ties, and check positivity of the clipped residual. An exploratory differential evolution search with seed 5004 reached .055159, smaller than the illustrative .058594. No global minimum is claimed.

The [independent linear program](bitcut-lp.csv) allows arbitrary positive per-pattern contributions along the fixed axis with vanishing net vector. It encloses residual positivity between two polygon tests with 64 to 512 sides. At the perpendicular example the last estimates lie between .05855 and .05864. Even the upper relaxation misses .0625. The shared-axis control verifies the trine second moment. Two tables and a figure replayed byte for byte.

The obstruction is structural. It does not identify the early branch of an unknown box by direct inspection of its signs. Both the message accounting and exact attainment of the optimal fraction matter.
