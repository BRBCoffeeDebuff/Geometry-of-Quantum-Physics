# How the false return was checked

[Guide](anchorpaths.md) · [Protocol](anchorpaths-protocol.md) · [Construction and theorem](anchorpaths-proof.md)

## Instrument

The [equally spaced counterexample](anchorpaths-levels.csv) has uniform mean .9994457961 at 32 paths, while changing only the energy calibration weights gives 1.0062618512. These means are properties of the model. They must be measured independently of the phase comparison. No amount of repetition of the original three ideal optical projections can separate these two implementations.

For a direct check on the specified pair, send the **second** path on its own. Before decoding, measure the local energy there relative to the known ground with a calibrated threshold at $.6E$. The ideal device gives $E$. In the other model it is $.174472E$ or $.307854E$ with equal weights. The closest margin to the threshold is over $.29E$. [One binary readout](anchorpaths-test.csv) below threshold rejects the ideal model. A higher reading rejects this particular substitution. The conditional directional errors are each at most .002 **if** the absolute misclassification probability including preparation, energy leakage, gate time and missed readout is independently established below .002 for both hypotheses. One trial is the mathematical consequence of disjoint supports with this assumption. It says nothing about the trials needed to establish the calibration.

Calibrate with known injections at the two sides of threshold, include heat flow before sampling and count missing observations as errors in the calibration budget. The path for this targeted follow-up was selected from the theoretical design. This is a single proposed comparison, not a discovery in a multi-path experimental scan. A calorimeter may destroy the returned light. Use separate launches for the optical comparisons. The discrepancy concerns hidden instruments within conventional quantum mechanics.

## Reproducible checks

Run the [calculations](anchorpaths.py) and [plot](anchorpaths_plot.py) from the repository root in the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/anchorpaths.py
python3 -B OpticalStates/anchorpaths_plot.py
~~~

* The [array results](anchorpaths-data.csv) test one two-level family against the mean condition. For 3, 4 and held-out 5 paths, the offset prescription is infeasible. At 8, 12 and 15 it exceeds the mean. At 16, held-out 17 and 32 and the additional displayed larger sizes it passes. These results are not a threshold theorem about all possible devices. The independent linear programs minimize the sum of nonnegative energies at each prescribed effective coordinate and agree with direct two-neighbor solves within $10^{-6}$. The [level table](anchorpaths-levels.csv) is zero indexed and lists the two nonzero candidate coordinates, their fractions and the amount at the intended receiver. A direct block unitary retrieves the output from the two components. The phase-corrected output environment agrees across labels within $10^{-9}$ on every tested setting.
* The separate [clustered example](anchorpaths-cluster.csv) uses the two axis receivers and exact extra whole turns. A common offset independent of path makes all optical projections agree. The 16-path mean is .6617171. We retain this example because it gives a shorter failure case with a different choice of positions.
* The [moving checks](anchorpaths-moving.csv) test the two positive designs with changing energy eigenbases on five levels, seed 4621. In each of three time segments all local fractions are simultaneously diagonalizable, with a possible missing fraction. Compare direct spectral products against matrix exponentiation to $10^{-9}$ and check the supporting inequalities, including the zero-coordinate credit. The arrays meet their strict ratio conditions. Finite trials are not used to certify the ideal implication.
* The omitted-axis and scalar controls are analytic in the proof. The [earlier rounding check](arcaddress-vertices.csv) includes duplicate 17-path labels after quarter-range rounding. A different reference phase, duration or input response of the memory would need its own control. No uniform finite-error estimate for the new multipath theorem is claimed.
