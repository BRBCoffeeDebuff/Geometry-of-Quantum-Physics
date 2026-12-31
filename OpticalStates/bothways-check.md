# Four projected outputs with two local delays

[Reader](bothways.md) · [Protocol](bothways-protocol.md) · [Uniform estimate](bothways-proof.md)

## Trial

Use the [46L trial](threechecks-check.md) and add the conjugate phase on the same balanced input. The expected outputs on the two shifted trials can use the same analyzer with opposite ports accepted. Apply a quarter-cycle relative rotation to either of two bodies when they fully share a sharp energy $E$. Otherwise one needs a sign-reversed controlled evolution on the measured body with no change to the rest. Match timing and reset, and ensure the apparatus does not receive the setting through a second route. A drifting cap, incomplete isolation or an unrotated third energetic body can invalidate the inference. Check phase on independently known levels, verify source, channel stability, projection error, visibility, extra exits and mode matching. Count missing readings and unsuccessful retrievals as failures on every setting.

With 20,000 independent trials per setting and **zero failures in each**, the simultaneous upper bounds on failure probabilities are $1-(.01/4)^{1/20000}$ by Bonferroni and the exact zero-count probability. Adding .0001 absolute probability bias gives $e<.000399529$. The [decision and sensitivity table](bothways-test.csv) implies the following at family confidence at least .99 conditional on those calibrations.

* On the balanced input the probability of receiving between one quarter and three quarters of the energy is at most .05654.
* On the two basis inputs the sum of mean wrong fractions is at most .34362. On every superposition the mean transport bound is .53185. The latter is weak, despite an improvement on the trivial bound in [46L](threechecks-check.md) at the cost of a fourth setting.
* A **separate precision projection** of one million flawless trials per setting with absolute bias .000001 would give .00748 for the balanced middle-half probability and .06959 for the uniform distance. This is a sensitivity forecast. Do not repeat testing until one design passes.

The test is deliberately stringent. Even a true failure probability of .0001 in every setting gives probability $(1-.0001)^{80000}$, about .000335, of passing the first design. A failure to certify is not proof of a split. A calibrated continuous variable calorimeter can be preferable. The mathematical gain is a better exponent under restricted access. Neither the assumed controls nor the impressive optical rates are experimental results.

## Numerical checks

Run the [matrix calculations](bothways.py) and [figure](bothways_plot.py) from the repository root, using [the replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The solver reuses the [46L channel trace](threechecks.py).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/bothways.py
python3 -B OpticalStates/bothways_plot.py
~~~

* [Tilt](bothways-data.csv) compares direct propagation under both phase directions, the complementary rotation and the orthogonal input against the closed formulas at 125 angles. [Phase refinement](bothways-angle.csv) uses 8, 31, 96 and 257 phase directions. Only grids containing the exact worst phase fully resolve the tiny forward error. The minimum worst signed error is already attained by a real tilt.
* [Hidden systems](bothways-grid.csv) use seed 4613, dimensions 2, 4, 8, 12 and 18 and independent capture and recovery perturbations. The joint optical projections after partial trace agree with projections pulled back through the whole apparatus to $10^{-9}$ absolute error. Energy-law distances are evaluated by independent transport calculation on grids of 10 and 26 phases and 6 and 14 population splits. No sampled violations of the complex moment, interior probability or distance bounds. These grids supply no empirical confidence levels.
* An initial analytic estimate used the trace of the positive compression to bound a diagonal term. The final bound uses a single matrix element, reducing the full-plane allowance from .56435 to .53185 in the first design. All tables and the figure use the stronger inequality.
