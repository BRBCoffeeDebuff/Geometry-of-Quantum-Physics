# Five settings on the bench, 223 on paper

[Reader](finitecollision.md) · [Proof](finitecollision-proof.md) · [Literature and protocol](finitecollision-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B finitecollision.py
OPENBLAS_NUM_THREADS=1 python3 -B finitecollision_plot.py
~~~

[Results](finitecollision-data.csv) · [All detector rows](finitecollision-frames.csv) · [Generator and optimization](finitecollision.py) · [Diagram](finitecollision_plot.py)

**Program.** For each measured ordered pair of rays create one nonnegative probability variable for the event A is at the first and B at the second. A repeated ray is a collision. Share the variable across settings. Sum the rows and columns into shared one-tag probabilities for each ray. These variables suffice for local two-detector laws because every remaining possibility is a difference of marginals and ordered events or the complementary event. Bound the sum of the diagonal entries in every basis by a common variable and minimize it. The field minimum is this optimum for the five and full families. Variant −1 uses all listed settings, and each nonnegative five-setting variant removes that setting number. The ordinary product law is independently checked for feasibility. For reproducibility, rows are grouped into bases of four. Coordinates are rounded for storage. Rebuild from the analytic generator before precision studies.

* The standard real Peres family consists of the coordinate rays and the rays with exactly two or four nonzero components equal to ±1 before normalization. We tested its 24 bases with aligned inputs and five independent real frame rotations, seed 55723. All six feasibility problems passed with the diagonal fixed to zero and prescribed one-tag rates. For these rows the minimum field is zero by feasibility. There is no general statement about all rotations or other uses of these rays.
* With all five calibrated settings, the solver returns .01471862576, agreeing with $q/2$. All five possible single deletions give zero, an arithmetic check of this particular design rather than global minimality. The product law's largest rate is .18080759. A first implementation of the larger chain fed a negative inner product into a square root when a Hadamard component was negative. Choosing the sign representative of the same input-plane ray as in the proof fixes the issue. All stored frames now pass an independent orthonormality check.
* With just straight-through alignment and 223 settings the numerical optimum is .0009765625, compared with the elementary bound $1/1025$. The latter is sufficient to exclude perfect avoidance. We have no proof here that the numerical optimum is exact. Feasibility residuals in all checks were below $10^{-8}$. No trials were involved in the optimization.

### One prospective score

Use only the five settings, not a search over settings after measurement. Record both local tags at every start, following the [resolution criterion](tagcollision-check.md) and verifying identical mode transfer for the two tags. In E score the indicator that B is at $w$. Subtract from its mean the two C means of the indicators that A is at the respective $r$ and the two D means of $1-N_y+1_{\rm collision}$, with $N_y$ the number of tags at $y$. This last variable is in $[0,2]$. The resulting contrast estimates the left side of the boxed inequality. For invalid trials take zero in E, one in C and two in D, conservatively against detection of a violation.

Specify the tested consistency tolerance as $\epsilon=.0005$ per comparison. Independently calibrate the realized modes, tag recovery, interference, input independence across trials, timing, saturation, cross talk, missed starts and biases in the total contrast. Require a bound of .003 in that contrast with calibration failure probability at most .001. Protocol deviations on undetected runs must fit that bound. An arbitrary hidden response need not be continuous in ray misalignment. Without an instrument-level guarantee use the comparison as a test of realized settings only.

Fix 300,000 independent starts per setting in randomized order. Reject the joint consistency package above .017. Under it, the contrast before bias is at most .0035. The five independent ranges squared sum to 11. Hoeffding bounds false rejection by $.001+\exp[-2(300000)(.0105)^2/11]<.0035$. A hypothetical routing with the calibrated single rates and no collisions, allowed to depend on the whole setting, would give .02944 before errors. With the same bidirectional bias bound including failure rates, its miss probability conditional on calibration is below .008. This is a design to catch context dependence. The ordinary independent-tag calculation respects the inequality and predicts no violation. Passing it would not prove that a single action quantum exists.
