# 44Q · Resolving the gap at a withheld angle

[Explanation](endbands.md) · [Proof](endbands-proof.md) · [Frozen choices](endbands-protocol.md)

## Numerical checks

* The [direct integral and integrated slope](endbands-data.csv) use the azimuthal angle and its derivative respectively. For $s=\sin\theta>a$, the latter is $[s^2\arcsin(a/s)+\sqrt{s^2-a^2}]/(\pi s)$ below the equator. For $s\le a$ use $s/2$. The first run triggered an adaptive integration warning when two theoretically identical endpoints differed by roundoff on reflection. Intervals of width at most $10^{-14}$ are now discarded, with bounded kernels at those endpoints. The run passes with warnings treated as errors and with absolute agreement better than $10^{-7}$. [Second Abel integration](endbands-abel.csv) checks the cumulative inverse identity on both sides of the join.
* [Costs](endbands-cost.csv) compare direct entropy quadrature with the closed form. For band width $\pi/k$, the chain column takes the best elementary bound from the integers $k$ through $\max(2k,32)$. It provides no claim of sharpness. The zero-width row fixes only the endpoints. With 15° bands the unrestricted optimum is between 1.060005 and 1.197868 bits to the displayed precision. With the whole sphere calibrated the stronger [44L](bias-proof.md) result applies.
* The [simulation](endbands-sampling.csv) generates the projection by inverse cumulative probability and a fresh uniform azimuth, then tests the Cartesian dot product. At 500,000 launches the 15° model gives $.703844\pm.000646$ at 60°, and $1.19645\pm.00076$ bits from the sampled log density. Errors are one standard error. The predicted values are .70407845 and 1.19786837. Angles within a run share sampled arrows. The unmodified uniform hemisphere gives .666667 at 60° in theory and fails local quadratic calibration. It is retained as the broken control.

## An experimental decision, conditional on calibration

Prepare the same pure polarization on fresh launches. Independently calibrate the Bloch angle with optical polarimetry and verify the near and opposite bands on separate data. For linear polarization a 60° Bloch separation uses 30° separation of the physical transmission axes. On the held-out setting record both analyzer outputs and times. Use as yes only a single positive-port hit inside the window. Keep every other outcome as zero and separately tabulate misses, doubles and dark events. Require independent bounds on preparation purity, alignment, loss, timing errors, multiphoton events, drift and readout. Their total effect on each predicted probability must be at most .005. This stringent condition need not hold for ordinary counters. Finite checks of the end bands cannot establish an exact functional equality.

Compare the two specified laws only. The ideal quantum prediction, also produced by an intensity divider with the assumed binary sampling rule, is .75. The entropy minimizer within the stated radial model predicts .70407845. For 10,000 independent trials reject the radial prediction above .72703923 and reject the ideal prediction below that threshold, with a tie inconclusive. The conditional single-direction Hoeffding error is bounded by .00158 under each specified law. At 5,000 the same bound is .03972 and misses the design target. [Both sizes](endbands-test.csv) are retained. No optional stopping or extra angular comparisons enter the decision. This is a comparison between two predictions, not a goodness-of-fit test that could identify either against all alternatives. A discrepancy might reject both in a separate test. No physical data were taken.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, seed 4417. Five tables and the plot reproduced in a temporary directory.

~~~sh
python3 -B -W error OpticalStates/endbands.py
python3 -B OpticalStates/endbands_plot.py
~~~
