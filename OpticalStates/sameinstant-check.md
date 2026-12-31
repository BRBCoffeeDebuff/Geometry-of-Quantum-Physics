# Independent gate calculation and proposed meter test

[Reader](sameinstant.md) · [Proof](sameinstant-proof.md) · [Literature and protocol](sameinstant-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sameinstant.py
OPENBLAS_NUM_THREADS=1 python3 -B sameinstant_plot.py
~~~

[105 comparisons](sameinstant-data.csv) · [Code](sameinstant.py) · [Figure script](sameinstant_plot.py)

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 5805 fixes the held-out complex rotation. Four-port fields were squared and integrated directly. Ordered two-time amplitudes for all sixteen port combinations were accumulated including equal time. Separate checks use a coherency matrix, complex inner products, a unit norm and a sharp extremum. The maximum change from 32 to 64 midpoint samples per time was $1.34\times10^{-15}$ rounded up against $10^{-10}$. The half steps are aligned and the winding is periodic, so this tests exact integration on the chosen profiles. No statistical error bars attach to these grid points. The parallel splitter control conserves power but separates the inputs into disjoint sets of outputs. Its same-port probability vanishes for either exchange sign and its local wave cost for flat inputs is 1 instead of 4/3.

**One primary analogue test.** Send total action two over a gate, with the entire pulse inside. Record all four integrated linear readings before any threshold. Preselect the pair of high meters by the programmed input direction. A smaller sum on the other pair than 0.4226497 challenges the fixed transfer and meter assumptions. Independently measure response with each path blocked, then phase-scan both paths over the occupied bandwidth, include input scale uncertainty and check linearity and gate losses. Budget at most 0.02 absolute systematic shift including calibration failure probability at most 0.005. If the remaining mean-zero independent errors on the pair sum lie in $[-0.1,0.1]$, 300 launches give a one-sided Hoeffding margin below 0.019 at risk 0.005. Reject below 0.383 for that one mean. Count any invalid run as two, the maximal true pair sum. Uncontrolled errors invalidate the test. This is an engineered wave check. The particle calculations are ideal comparators only. No photon counting test or new data are claimed.
