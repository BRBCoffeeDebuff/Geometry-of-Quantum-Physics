# Independent checks across dimensions

[Reader](realcircles.md) · [Proof](realcircles-proof.md) · [Literature and protocol](realcircles-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B realcircles.py
OPENBLAS_NUM_THREADS=1 python3 -B realcircles_plot.py
~~~

[Code](realcircles.py) · [Plot](realcircles_plot.py) · [275 rows](realcircles-data.csv)

The table covers 11 real dimensions from 3 to 256 and all degrees 0 through 24. Directly evaluate normalized Gegenbauer polynomials around a full circle and take two independent grid sizes above the finite Nyquist requirement. Compare against beta-binomial weights, costs and bounded residuals within $10^{-8}$. For degree two also evaluate the actual matrix-valued wave on rotated great circles. Sign trials at degrees one and two use fresh real vectors, three mutually perpendicular input blocks and eight histories. Their checks hold for each input separately. Other marker fields are empty. Seed 55520 only affects the frames and input checks. No population estimate comes from the grid points.

At dimension 256, degree two gives 1.00392157 cost, 0.31225490 port rate and unit count error. Degree three gives 1.50588235 cost and 0.06323529 port rate. Both predictions persist in the exact angular calculation. A four-dimensional projection check gives one and zero for the competing phase conventions.

## Predeclared apparatus comparison

Program three or more real input components on a phase-referenced optical or electrical network. Use coherent copies with opposite displacements on a random input circle and two monitored reference branches with transmission amplitude $-\cos t$ as in [55S](signeddisk-check.md). Check reproducibility across control paths and calibrate input lengths, orthogonality, angular uniformity, phase stability and loss independently. For the sign experiment use the same preparation device on a new uniform input and a fixed orthogonal decomposition. No selection of successful events.

For a single ideal comparison in any $d\ge3$, degree two gives port rate at least $1/4$. Zero events in 20 independent single-excitation trials has probability at most $(3/4)^{20}<0.0032$ for this alternative. For a general count comparison use the [two independent samples](twogroups-check.md) with upper multiplier $16(d-1)/(d+2)$. Reallocate the 1% family budget before collecting both comparisons and include systematic uncertainties. With waves alone measure calibrated intensity fractions and propagate meter errors instead. The conventional predictions are direct component addition and squared norm. The project has not measured a minimizing device or derived a physical count from the norm.
