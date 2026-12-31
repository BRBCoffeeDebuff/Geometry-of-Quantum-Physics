# Efficiency controls, hidden calibration and a late choice

[Reader](lateefficiency.md) · [Proof](lateefficiency-proof.md) · [Literature and protocol](lateefficiency-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B lateefficiency.py
OPENBLAS_NUM_THREADS=1 python3 -B lateefficiency_plot.py
~~~

[Program](lateefficiency.py) · [Figure](lateefficiency_plot.py) · [993 rows](lateefficiency-data.csv)

* At $c=0.99,E=0.8$ compare three feasible quadratic parameter pairs, including $\alpha$ at 70% and 20% of its maximum with positive $\beta$ saturating the higher setting. Verify real convolution by Gauss–Hermite integration at 8, 24 and 64 nodes over six actions and four efficiencies including $E/\sqrt2$. Tolerance $10^{-8}$ at 64 nodes. With $\beta=0$ and $\alpha$ just 1% too large the required off probability at zero is 1.00010, which is impossible.
* Generate independent scalar observations and private uniforms with seed 55620. In an initial regression check an empty bin incorrectly received zero uncertainty. At action 12 and efficiency 0.8 the expected quiet probability is 0.00006705. Zero observations in 10,000 is ordinary. The code uses exact two-sided binomial checks at $10^{-8}$ per regression and prints the theoretical standard error, not the estimated error of an empty bin. These are numerical controls.
* Independently form the auxiliary copies for menus of 1, 2, 5 and 12 settings. At action 0.25 the two-setting example gives quiet fractions 0.89578 and 0.81086 in 160,000 launches, against 0.89579 and 0.81054. Simulation and lattice rows store the ratio in extra. In menu_cost and family_cost the efficiency column indexes menu size or fraction of maximal $\alpha$. They are scans of specified codes and are not confidence intervals.

## A finite proposed rejection

Select the setting after the source pulse has been written. Test the *specified* cheap [single-setting writer](writtenpower.md) tuned to 40% efficiency and 1% blank clicks against a later 80% setting. A conventional coherent pulse at action 0.25 then predicts a click fraction 0.18946. Keep all gates and use 256 signed axes and the [previous calibration and exact risk allocation](writtenpower-check.md). Independently bound the writer shift by its 40% prescription at action 0.26, namely 1.0880, and the input action by 0.26. A bound on the writer is a model premise unless directly monitored. Keep blank tests under the late setting, verify no setting leakage and include background change, recovery, signs and mode overlap in the rate budgets.

In the worked design 200 blank and 3,789 illuminated clicks in 20,000 assigned launches per set give upper blank fraction 0.014095 and lower pulse fraction 0.17989 after allowances. The [signed-axis bound](writtenpower-proof.md) gives at most 0.15825 for any late reader of that specified writer. Reject it if the lower limit exceeds the upper model bound, with total risk at most 1%. The 1,024-axis row is a sensitivity comparison only. No such measurements were supplied. This tests one resource-limited model. An exact identity over continuous powers or an irrational efficiency ratio cannot be established by this experiment.
