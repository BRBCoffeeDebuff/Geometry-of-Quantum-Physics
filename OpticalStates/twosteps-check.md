# Rotation, optimization and measurement precision

[Reader](twosteps.md) · [Proof](twosteps-proof.md) · [Literature and protocol](twosteps-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twosteps.py
OPENBLAS_NUM_THREADS=1 python3 -B twosteps_plot.py
~~~

[112 rows](twosteps-data.csv) · [Calculation](twosteps.py) · [Figure](twosteps_plot.py)

At 97 unequal or equal gap ratios, find the minimum by solving the derivative condition, including both boundary cases. Compare to independent bounded scalar minimization with explicit endpoint trials. Compute flags from two rotated qubits in separate sectors of a shared classical instruction. Combine their amplitudes in orthogonal sectors for interference. Direct bright and dark probabilities give the real fringe, checked against the inner product. Here known real positive phases make a second quadrature unnecessary. An apparatus with unknown phases needs both quadratures for the magnitudes.

There are five tied-low cases, including whole transfer, and one tied-high case in which an empty site reports. The latter costs 2. On nine successively refined grids over the equal-gap example, cost rises from $8/3$ to 2.9999952937 with 256 subintervals per gap. The analytic limit is 3. The error is discretization, not a confidence interval. Require absolute error below $10^{-5}$ at the finest mesh for that limit. Finite tests and optimization comparisons have tolerance $10^{-8}$. A separate omitted-middle control must give zero endpoint cost and full cost 6. No random seeds or trial counts enter these computations.

## Prospective comparison

On a held-out $(0,1/3,2/3)$ split, a uniform hidden assignment and independent identically prepared meters, keep all original flags. Use independent calibration launches to interfere the actual spare responses at adjacent input levels. Randomize settings within the study and choose both phase origins in advance. A fixed signed contrast is a lower bound on the magnitude, so the following rejection needs only one quadrature per pair.

Use 12,000 trials per condition. Allocate a one-sided error of $1/300$ to each of the three bounds. Zero count errors gives $p_U=1-(1/300)^{1/12000}=0.00047521$ rounded up. Then the cost must exceed 1.2341 by the finite-error span test. If each interferometer gives 92% bright, subtract $\sqrt{2\log(300)/12000}=0.030833$ rounded up from each signed estimate of 0.84. The resulting upper cost is below 0.960. These hypothetical records would reject the joint model at family error at most 1% before systematic allowances. In a real comparison enlarge uncertainty for known split bias, missing references, control mismatch and visibility calibration. Use the largest compatible span and the smallest compatible positive gaps when giving conservative bounds. Additional variants require their own error budget.

For rejection the [direct visibility test](sparefringe-proof.md) is stronger. The geometric cost buys an explanation of which division is least demanding under an explicit choice of metric. Both tests are ordinary quantum interference with the same assumed detector operations. Neither is evidence of an experimental discrepancy.
