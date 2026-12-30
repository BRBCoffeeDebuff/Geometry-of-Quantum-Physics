# 44D · How much would the indirect calibration cost?

[Explanation](halfturns.md) · [Proof](halfturns-proof.md) · [Screen and commitments](halfturns-protocol.md)

## Reproduction

From the repository root use the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/halfturns.py
python3 -B OpticalStates/halfturns_plot.py
~~~

[Code](halfturns.py) · [Plot source](halfturns_plot.py) · [Figure](halfturns.png). Seed 4404. Synthetic trials only.

* [60,000 rotated pairs per target](halfturns-data.csv) at cosines .4, .2 and −.6 give a point interval under the qubit law. Twisting azimuth by $1.2z^2$ retains antipodes and triangles. At .4 the interval widens to [.65493,.74175], covering the simulated mean .68179 (standard error .00039). The localized bump fools both arms and gives .8 outside the point interval. Variants share the same rotations. A negative worst violation means slack.
* [Constrained optimization](halfturns-opt.csv) independently maximizes the two cosines over angles with a prescribed sum lower bound by SLSQP. It includes slack .02 radians. Resolved values agree within $10^{-8}$. [Opposite errors](halfturns-opposite.csv) matter. An opposite yes probability of .0001 alone moves the .7 upper endpoint to .709125.
* Compare [200,000 independent pairs of directions](halfturns-joint.csv), [12–3072 Gauss nodes](halfturns-quadrature.csv) for isotropic laws, and [1,000–500,000 independent binary trials](halfturns-sample.csv) with cosine the cube root of a uniform variate. For the linear law the final binary estimate is .125474 with standard error .000468 against .125 exactly. Corners converge more slowly in quadrature. Nodes carry no trial uncertainty. The bump gives about .12113 by quadrature, violating the bound. Negative reported upper bounds flag a failed premise. The obtuse-only distortion gives .125 exactly while the mean squared error is about .000225. Agreement on this statistic would not establish triangles.

## One prospective comparison

Use one fresh two-level system per attempt. Randomly rotate the whole preparation and analyzer pair. Record the setting and a binary answer, scoring missed records as no. Use a reference source and independent controls to bound misalignment, preparation error, drift, loss and electronic error together by .0002 absolute per arm. Require stationarity, independent trials, no transmission of setting labels outside the system and perfect opposite calibration for the underlying law. These are design requirements. With a finite opposite guarantee recompute the bound before trials. The physical comparator is a qubit with a projective analyzer. Classical normalized polarization intensities also give the same mean.

Under these assumptions use the [one-sided exact binomial design](halfturns-sampling.csv). Require at least 562,260 yes in 613,000 trials for the first half and 407,708 in 528,000 for the second. The critical underlying rates are $(1+\sqrt{.7-.008})/2$ and $(1+\sqrt{.3-.008})/2$. At the critical rate plus worst bias each false qualification probability is below .001. At the ideal rate minus bias each miss probability is below .005. Together the two tests license [.692,.708] with at most .002 false qualification probability. Failure to qualify is inconclusive. The 1,141,000 trials are a sufficient design. The counts exclude independent calibration work.

On **independent** target trials apply the [previously specified rule](seventyrate-sampling.csv). Allow .002 absolute reading error. At least 494 yes out of 656 challenges the qualified band's upper end in the direction of the .8 alternative. Against .71 the size is .007805, against .79 the miss probability is .009841 conditional on qualification. Total false challenge probability is below .01 by a union bound. This one decision excludes all exploratory variants and the sphere statistic. Rejection challenges the combination of geometry, preparation and calibration. A direct measurement of the target is cheaper if its value alone is wanted.
