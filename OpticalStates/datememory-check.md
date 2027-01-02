# 59W · Building a clock with no spare dimensions

[Reader](datememory.md) · [Proof](datememory-proof.md) · [Literature and protocol](datememory-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B datememory.py
OPENBLAS_NUM_THREADS=1 python3 -B datememory_plot.py
~~~

[72 constructed clocks](datememory-data.csv) · [15 support tests](datememory-support.csv) · [Code](datememory.py) · [Figure](datememory_plot.py)

Compute the largest feasible common overlap by bisection, factor the Gram matrix and solve for the action on the live basis. Complete the remaining columns by QR. Check the propagated states and record masses without intermediate reading and separately follow every new mark through every subsequent check. Evaluate the generator by complex Schur decomposition. For a fixed completion the best phase shift occurs when an eigenangle reaches zero because the folded mean is piecewise increasing between downward jumps.

Use uniform, exponential and very rare first dates, with totals 0.25, $1-e^{-1}$ and 1. Through 24 ticks the maximum matrix and propagation error was below $8.01\times10^{-14}$. The largest live input condition number was below 54. A zero first-date mass removes a whole row of the necessary triangle. The support table reports a lower bound only when a date is missing. The selection of an extremely rare date in place of the missing date is a check of sensitivity to the exact support assumption.

At sixteen ticks with the exponential law the 152-dimensional construction has mean angle 1.94616 or less after shifting, versus 3.13207 or less for the unshifted version. [59V](lastingdate-check.md) has a larger construction with a smaller finite energy. This is consistent with simultaneous **leading** optimality.

A possible calibration test supplies a fixed clock, reads the display on every tick and separately omits intermediate checks. Unknown environments add dimensions. With all date masses at least 0.01, the union bound for missing any of sixteen dates in 575 independent launches is at most $16e^{-5.75}<0.051$. Use 577 for a bound below 0.05. Never seeing a date cannot certify that it is impossible. One failure of persistence refutes exact retention for that trajectory under trusted readout. Finite observations cannot certify perfect retention. The dimension theorem is a conditional design constraint and requires no claim of experimental exclusion.
