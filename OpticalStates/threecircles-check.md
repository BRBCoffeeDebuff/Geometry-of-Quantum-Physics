# Cross-checks of the disks, a triangle and individual readers

[Reader](threecircles.md) · [Proof](threecircles-proof.md) · [Literature and protocol](threecircles-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B threecircles.py
OPENBLAS_NUM_THREADS=1 python3 -B threecircles_plot.py
~~~

[166 rows](threecircles-data.csv) · [Code](threecircles.py) · [Plot](threecircles_plot.py) · [Protocol](threecircles-protocol.md)

Seed 55710. Compare disk intersection by center containment or pairwise circle crossings with an independently optimized separating triangle. The latter minimizes the weighted edge length at fixed target pairing one. Fourteen targets include the symmetric trine, the right-angle example and twelve held-out asymmetric triangles. The two critical visibilities agree within $10^{-6}$. The constructed binary rates were evaluated at 1,000 additional random pure inputs per target. A heavy lamp, an absent lamp and collinear slopes were also checked.

For the six inputs indicated by each optimized triangle, integrate the projected cosine density exactly per azimuth cell and fit the largest common visibility by linear programming, freely choosing three probabilities per cell. Use 24, 96 and 384 equal subdivisions, then add all support cuts to 24 cells. The finite programs are restricted-reader lower bounds for the six-input feasibility problem. The continuous score gives the upper bound. Cut grids recover the disk answer to $10^{-6}$ on this sample. Numerical agreement is a check, since the proof handles arbitrary weights and all directions. In separation rows the first two numbers after the index are the two coordinates of $z_i$. The remaining fields describe the edge allocation in order 12, 13, 23 with indices starting at zero.

**Prospective score.** For the right-angle target the auxiliary vectors are approximately $(1.707107,.522933),(.522933,1.707107),(0,0)$. Fix these before data collection. Use edge-length probabilities, the two-path source and all-gate scoring of [57I](sixtrine-check.md). Calibrate axes, preparation choice, isolation, source purity, recovery, labeling and detector errors independently. With 100,000 independent launches and the same .005 adverse score allowance, reject above .265509 for a single prespecified comparison at .005 total error including .001 calibration failure. Rounding the threshold upward is conservative. The nominal score is .283399. Even independent invalid reports at 1% reduce it to .270565. Failure to exceed the line constrains only the calibrated table at this precision. With several target measurements, divide the error budget before collecting any data. These comparisons do not exclude arbitrary classical records or test the action unit.
