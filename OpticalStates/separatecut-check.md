# Testing the equalities used in the chain

[Reader](separatecut.md) · [Argument](separatecut-proof.md) · [Protocol](separatecut-protocol.md)

Run from OpticalStates using the [replay environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B separatecut.py
OPENBLAS_NUM_THREADS=1 python3 -B separatecut_plot.py
~~~

The [linear programs](separatecut-boxes.csv) vary all 64 entries of a table with two settings at each of three readers. Normalization, nonnegativity, pair marginal constraints and agreement at the two common nodes suffice. All six paired-event probability differences have maximum absolute value zero. Dropping agreement or marginal consistency lets each reach one. This is a check of the local step only.

The [direct calculation](separatecut-data.csv) evaluates the two mixed rates with complex channel matrices for three moving-site choices, two signs and three independent orientations per step count, seed 5005. Across 11 depths the error stays below $10^{-14}$ against a $10^{-10}$ tolerance. At 2,880 links the allowed early share is at most 0.00005358. Two tables and a figure replayed byte for byte.

The bound presumes the whole target family, including exact zeros, and a suitable origin. These are deterministic checks. A finite protocol must budget for unlucky choices of origin, positive forbidden rates, statistical error and preparation calibration.
