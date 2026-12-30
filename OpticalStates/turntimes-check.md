# Comparing timing errors with actual power changes

[Reader](turntimes.md) · [Proof](turntimes-proof.md) · [Literature and protocol](turntimes-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B turntimes.py
OPENBLAS_NUM_THREADS=1 python3 -B turntimes_plot.py
~~~

[Code](turntimes.py) · [Plot](turntimes_plot.py) · [27 rows](turntimes-data.csv)

The code evaluates matrix exponentials by diagonalization, checks selected times by a direct exponential, compares power commutators to the off-diagonal block formula and verifies the maximum angular modulation with actual powers at three angles. Tolerance $10^{-8}$ on algebraic comparisons. No random seed. The grids exclude the duplicate right endpoint. Reported maxima are sampled values except where the proof gives exact alternatives. The slope column for the nonautonomous control refers only to the matrix in its pulse, not a constant generator.

For 64 quarter exchanges, every matching digital tick passes. With 1024, 4096 and 16384 samples, the fractions passing with a fitted sign are 0.0625, 0.015625 and 0.00390625. The last is still visibly affected by alignment with the grid. These are not error bars. For the two-plane tilt the smallest generator disagreement rises from about 0.00628 to 6283 in inverse time units while the largest sampled Frobenius displacement of the first turn stays near 0.002. The absolute change is also bounded independently of sampling by the proof. A pulse with half-width 0.001 in the broken control passes over 99% of the grid.

## How to use the result

Preselect one convention on independent calibration data. On 20 new independent uniformly timed tests, if every certified residual is at most $\delta=0.01$, the hypothesis that at most three quarters of the window passes has probability of this observation at most $0.75^{20}<0.0032$. Include simultaneous uncertainty on all fitted residuals with failure probability at most 0.005, giving combined risk under 1%. The resulting bound on power modulation is 0.02. For a different prespecified campaign accepting any sign on each test, four paths and the conservative fraction 0.75 give $b=0.42667$ and a bound of 0.21334 for at least one common sign. Those campaigns cannot both use the same error budget. An observed halfway contrast exceeding the bound challenges the implementation only if the same sign was fixed or every candidate failed the held-out test.

Each timing requires $d(d+1)/2$ calibrated input settings for $d=2m$ and all output powers. For four paths use 36 inputs. The simultaneous per-power absolute error $\epsilon$ must allow adding $4d\sqrt m\,\epsilon=64\epsilon$ to the fitted residual by [55X](twotimes-check.md). Even at zero fitted residual this requires $\epsilon\le0.00015625$. For independent bounded trials per power a sufficient count is $\log(2\cdot20\cdot36\cdot4/0.005)/(2\epsilon^2)$ rounded up. The large cost favors precision wave measurements. Clock drift, calibration of the true distribution of times, omitted modes, missing readings and changes of drive must be included. Repeating the same actual time over preparations is a substantial assumption when the rate is unbounded.

Conventional real orthogonal dynamics predicts the simulated results. Complex unitary dynamics with the given phase convention predicts zero residual. There is no inferred absolute scale of action.
