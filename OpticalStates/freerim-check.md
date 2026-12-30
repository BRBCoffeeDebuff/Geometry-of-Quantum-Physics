# 44S · Computation and a held-out phase

[Explanation](freerim.md) · [Proof](freerim-proof.md) · [Design and sources](freerim-protocol.md)

## Numerical audit

* [Energy and rates](freerim-energy.csv) compare complete and incomplete elliptic integrals with adaptive quadrature of both the derivative and boundary flux. Absolute discrepancies are below $10^{-7}$. At radius 15° the energy is .3553721595 against .5 for a cosine. At .01° the energy is still .09960. The slow collapse makes narrow bands a poor numerical substitute for a proof about points.
* The independent [grid solution](freerim-grid.csv) varies every unconstrained rim height, applying the Fourier multiplier $|n|$ by FFT and solving the free rows by preconditioned conjugate gradients. Only the arc data and spectral cost are supplied. The solver has no prescribed symmetry, range, free-arc shape or fitted coefficient. It recovers the symmetries to $10^{-7}$. At 60° the raw grid prediction for 15° calibration moves from .602729 on 192 points to .601278 on 12,288. The two-finest-grid linear extrapolation gives .601254600 against .601254599 in the formula. The extrapolation is a diagnostic. Convergence near the moving corners is slower. Grid points are not trials.
* Replacing $|n|$ by $n^2$ yields a linear interpolation in phase between the two fixed heights. Its analytic rate is .693185 at 60°. Restricting the original problem to a single harmonic forces the cosine by construction. Neither change explains the true measurement law. The [full curves](freerim-data.csv) include a second band radius of 30°.

## What an apparatus could report

Use a balanced, phase-stable interferometer with a heralded single excitation, calibrated phase in radians and two time-tagging outputs. Record every herald. Define yes as one designated hit alone inside the trial window. Assign zero to everything else and also retain misses, double records and times separately. A coherent intensity measurement independently checks the conventional wave fraction, but binary sampling needs its own model. The optical and quantum predictions agree for the ideal balanced protocol. Establish phase and visibility from separate calibration, with fine scans on the two arcs. Bound the combined error from those calibrations, angular placement, source impurity, loss, dark counts, timing and drift by .005 in probability on each tested prediction. A failure to achieve this stringent budget invalidates the stated precision. The proof bounds how errors in prescribed heights propagate. No finite scan proves a whole arc exact.

At the single reserved 60° position the sheet predicts .6012546 and ideal quantum mechanics .75. Compare with .6756273, the midpoint. In 500 fresh independent trials, 338 or more yes outcomes reject the scalar minimum in favor of the usual prediction. Otherwise the decision favors the scalar minimum in this two-model comparison. The margin after the allowance exceeds .06937. The conditional one-sided Hoeffding error is below .00813 in either direction. [Precision table](freerim-test.csv) retains the insufficient 100-trial bound and other sizes for planning. No sequential testing. Both laws can be wrong. No laboratory trial was run. Ordinary interference is already ample motivation to abandon this proposed derivation.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic, no seed. Four tables and one plot reproduced byte for byte in a temporary directory.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B -W error OpticalStates/freerim.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/freerim_plot.py
~~~
