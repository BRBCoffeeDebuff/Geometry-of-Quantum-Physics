# Three probabilities can be too fragile in practice

[Reader](threechecks.md) · [Design](threechecks-protocol.md) · [Calculation](threechecks-proof.md)

## Trial design and failure of the broad certificate

Test optical paths with equal incoming energy. Use the three settings in the [table](threechecks.md). A phase-calibrated mixer brings each expected ray to its own test port. The event requires the entire target state, including absence of extra excitations. Count misses, other outputs, multiple pulses, retrieval loss and inconsistent flags as failures. Independently calibrate phase, input purity, output projectors, clock selectivity on stored energy levels and source bandwidth. Match gate timing and isolate the setting controller from retrieval. These are strong assumptions. A device responding to a known setting label invalidates the test.

Use 20,000 independent launches per setting. With zero failures in all three, simultaneous one-sided binomial bounds at family error .01 give an upper limit $1-(.01/3)^{1/20000}$ per failure probability. Adding .0001 absolute bias gives $e\le.000385149$ rounded up. The probability of a middle-half deposit on the balanced preparation is then below .18108. The [full-plane estimate](threechecks-test.csv) is **one**, the trivial limit. The explicit tilted model at this allowed error can have a worst mean error of .14009. A smaller error upper limit would require more precise controls and data. The specific tilted examples demonstrate limitations of the rate bound, without claiming likely occurrence of an all-pass sample at that bound.

A separate, narrow comparison is much easier. With the same correct baseline retrieval and either exact orientation, the quarter-turn projection gives probability one or zero. With at most .0001 absolute bias, a predesignated **single** shifted launch separates just these two descriptions at the .5 midpoint, with directional error at most .0001. This is a design alternative. Do not combine its risk with the full-plane decision on the same data. An unknown device outside those two possibilities needs the fuller analysis.

## Reproduction

Use [the replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/threechecks.py
python3 -B OpticalStates/threechecks_plot.py
~~~

The [generator](threechecks.py) propagates the input through the storage matrix, modulates each stored energy amplitude, applies a separate retrieval and traces out hidden labels. Direct projection on the orthogonal optical state avoids subtracting near-unit probabilities. The [two-level family](threechecks-data.csv) compares the miss amplitudes and the spectral norm of a projector difference to the trigonometric formulas. The [plot](threechecks_plot.py) reports a maximum mean error on that family, alongside the uniform bound on arbitrary systems.

[Other devices](threechecks-grid.csv) use seed 4612, with independent small generator perturbations, optical phase grids of 8, 24 and 40 settings and hidden dimensions 2, 4, 8 and 12. The last cases include a mixture of opposite storage perturbations and a separate retrieval. The averaged statistics from the explicit branch register agree with probabilistic mixing to $10^{-9}$. Direct spectral measures on the input grids respect the uniform bounds. Grid points are calculations, never empirical trials. [Controls](threechecks-control.csv) retain a reversed assignment, a half turn, a constant deposit, a cap violation and a phase unrelated to energy. All results are predictions within conventional theory.
