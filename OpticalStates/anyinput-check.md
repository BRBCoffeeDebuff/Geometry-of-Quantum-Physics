# 59E · Checking the worst prior without fitting the meter

[Reader](anyinput.md) · [Proof](anyinput-proof.md) · [Literature and protocol](anyinput-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B anyinput.py
OPENBLAS_NUM_THREADS=1 python3 -B anyinput_plot.py
~~~

[984 bound comparisons](anyinput-data.csv) · [66 grid checks](anyinput-grid.csv) · [Script](anyinput.py) · [Figure](anyinput_plot.py)

A direct likelihood-array calculation checks the symmetric mask criterion using every uniform face size. The maximal discrepancy is below $5\times10^{-16}$ at tolerance $10^{-9}$. Independent simplex grids include unequal priors. Coarse grids can miss the worst uniform face. Each column overlap was checked also for a symmetric noisy meter with unequal positive likelihoods. On balanced pairs this control exceeds the optimal fractional bound at every tested interior setting. Near a pole the normalized cost was checked at minority probability $10^{-6}$ before dividing by vanishing uncertainty. No random seed or repeated-trial claim.

The mask upper and individual-face lower bounds agree for two through four paths. At eight and $C=1/3$, the lower is 0.33333 and the mask gives 0.35979. This **gap between bounds** is neither a numerical error nor a measurement difference. The finite prior grid is a check on one family, without a search over all meters.

### A single held setting

Calibrate path reports and pair fringe factors independently. Use the same three-path mask meter with $C=1/2$ when the third input is dark and the other two are equally illuminated. The posterior is a pair left at balance or a definite path. The squared triple movement is 0 or 0.5 with equal chances, so its mean is 0.25. This is the worst input even though the equal three-path mean is only 1/6. For 2,000 independent launches the two-sided 95% Hoeffding radius for this score is below 0.0152. With 0.01 allowed for imperfect settings, calibration, or missing reports reject the calibrated model at deviation above 0.0252. Use the full possible score range when accounting for a nonzero third input. This check concerns a meter and one specified input. Certifying an unknown device’s entire worst case requires more assumptions.
