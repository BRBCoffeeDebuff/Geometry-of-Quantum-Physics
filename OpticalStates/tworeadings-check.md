# Checking the sparse design

[Reader](tworeadings.md) · [Proof](tworeadings-proof.md) · [Literature and protocol](tworeadings-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B tworeadings.py
OPENBLAS_NUM_THREADS=1 python3 -B tworeadings_plot.py
~~~

[582 rows](tworeadings-design.csv) · [Held-out tests](tworeadings-data.csv) · [Reversal](tworeadings-witness.csv) · [Geometry](tworeadings-bounds.csv) · [Open family](tworeadings-margin.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seeds 54002 and 54012.

* Simulate each station in a different translated, rotated and scaled affine chart, then use only the sparse means to reconstruct operations in the two reader coordinates. Compare with direct sequential composition for all remaining four-station settings and 12,001 held-out ten-station settings including the reversal string. Across exact and systematically shifted devices the reconstruction error stayed below $3.3\,10^{-15}$. A common extra angle of 0.005 radians per nonzero interior step moved a held-out mean by 0.03884 or less in the sample. The conservative analytic cap for mean calibration errors of 0.005 is 0.28988.
* The three-coordinate device agrees to $10^{-10}$ on every training row. The four displayed comparisons use identical endpoint ticks 11, 11. They are extra diagnostic examples. The last is the predeclared challenge.
* Reconstruct 30 independently perturbed sets of 582 means up to radius 0.0001. Check strict vertex inequalities in nested polygons and re-predict every perturbed input. The smallest observed slack exceeded 0.00317. Maximum reconstruction error was below $1.5\,10^{-15}$. These are numerical checks of an open-set proof, not samples of apparatus noise.

## A conservative all-settings proposal

Use the same coherent source and two-port normalized signed energy readout as [53Z](freshphase-check.md). Measure all launches, including loss. Randomize the schedule and monitor source, phase reference and drift independently. Side channels or nonstationary rules defeat the inference. The 582 calibration inputs and one challenge are fixed before data collection. Reconstructing the entire table is expensive.

For illustration take one million independent bounded readings in $[-1,1]$ per setting. A union bound over 583 two-sided Hoeffding intervals gives simultaneous 99% radius 0.004831 rounded up. Add a deterministic independently justified readout bias allowance of 0.0001. Let $e$ be the largest absolute difference of a calibration sample mean from the ideal plus that combined radius. For $e<1/2$ reject the two-dimensional affine chain description if the challenge deviation **minus** the combined radius exceeds the stability formula at $e$ and $k=2$. If $e$ is large the result can be inconclusive. This rule uses no fit on the challenge. At true design agreement, the simultaneous event gives $e\le0.009862$. Even this is far too small to account for the 1.93185 reversal. The procedure has at least 99% power against the displayed device under those assumptions.

The claim tested is a dimension and composition restriction, given stable calibrated controls. Normalized coherent optics and an ideal qubit give identical means. A null neither proves roundness nor excludes other hidden coordinates. A dedicated local rank test could require far fewer settings when the aim is only to expose extra memory.
