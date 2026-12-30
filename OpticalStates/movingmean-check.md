# Testing conservation during a local delay

[Reader](movingmean.md) · [Literature](movingmean-protocol.md) · [Proof](movingmean-proof.md)

## Decision with a fluctuating total

Prepare a two-path reference state and record the optical target projection following a quarter turn applied to the first body. Use $E$ as the target energy and $q=\pi/2$. Compare ideal storage to a mixture of 10% blank storage, 80% correct energy and 10% double energy, maintaining the path tag coherently in each case. The mean is $E$. The comparison treats the visible labels as energy-degenerate quantum information. A physical implementation must supply any energy for carrying or retrieving them separately from the quantity under test. A literal empty optical input cannot carry the path state without an additional tag.

In the double sector the two labels exchange receivers for a fraction $h$ of the hold and return. The actual local phase on the first label is $2q(1-h)$ and on the second $2qh$. Subtract the target difference $q$. A balanced phase test then has conditional failure $\sin^2(q(1-4h)/2)$. The blank sector fails half the time. Hence the total failure is $.05+.1\sin^2(q(1-4h)/2)$, giving .10 for stationary storage and .05 at a quarter-interval visit. The movement can **reduce** the error. All are ordinary quantum predictions.

Use the less favorable .05 floor for **one test** against either specified mixture. The [binomial calculation](movingmean-test.csv) gives **131 independent launches** at absolute probability bias .0002. At least two failures reject ideal storage, fewer reject the stated alternatives. Directional errors are below .000335 and .009762. The other table rows are design sensitivities. Count all losses and missed responses after the start. This test of two fault models does not certify all the assumptions of the theorem.

Calibrate the input mean, energy zero, phases on known levels, swapping duration, optical visibility, reset and readout independently. Validate the energy conservation of the physical phase coupling, for example through its known commutation with an independently checked total generator, supported by time-resolved power accounting. Agreement at the end alone cannot prove the commutation. In the [driven example](movingmean-drive.csv) the peak energy can exceed a thousand target units while the final phase is perfect. This is a mathematical failure mode with an unbounded control resource as the initial mean tends to zero. No physical trial is reported.

## Verification

Run the [solver and rational certificate](movingmean.py) and [figure](movingmean_plot.py) in the [replay environment](README.md#replay) with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/movingmean.py
python3 -B OpticalStates/movingmean_plot.py
~~~

* [Four corners](movingmean-corners.csv) use rational arithmetic up to final display. Bounds on the arctangents use alternating truncations and $\pi=16\arctan(1/5)-4\arctan(1/239)$. The analytic small- and large-angle arguments and those four enclosures prove the continuum claim.
* [Displayed relaxation](movingmean-data.csv) scans the shared mean fraction on 501 grid points. The graph shows a numerical estimate of the upper envelope in Eq. (2), not the exact maximum over physical devices. Optimizing each fraction independently gives 3.60754 at $t=3.5$, above the required 3.5. This failed proof would spend the entire energy twice. At $t=q$ the all-active case gives equality, as does energy zero. Separate arc bounds alone are insufficient.
* [Random controls](movingmean-random.csv) cover 1,728 piecewise-constant examples at eight total budgets, two spectral types and dimensions 2, 3 and held-out 5, seed 4620. Compare ordered matrix exponentials with direct basis changes and diagonal phase updates to $10^{-9}$ in norm. Check the sector bound, cost and mean misplacement separately. Grid points and random draws are numerical checks only.
* [Broken conservation](movingmean-drive.csv) compares a rotating-frame solution to DOP853 on the original complex differential equation at relative tolerance $10^{-13}$ and absolute $10^{-14}$. The optical vector residual is below $10^{-9}$ even at initial fraction .01. The analytic construction, not the integrator tolerance, establishes the exact failure.
