# What five turns would test

[Reader](clockwindow.md) · [Proof](clockwindow-proof.md) · [Literature and protocol](clockwindow-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clockwindow.py
OPENBLAS_NUM_THREADS=1 python3 -B clockwindow_plot.py
~~~

The [response table](clockwindow-data.csv) compares the closed form with direct oscillatory quadrature through held-out mismatch 2000.125 in units of $d$. It uses the stable expression $(\pi/2)^2(1-|x|)\mathrm{sinc}^2((1-|x|)/2)/(1+|x|)$, with normalized sinc. Maximum error was below $3.4\times10^{-16}$ against $10^{-9}$. [Independent node refinement](clockwindow-refine.csv) shows a high detuning needs more angular resolution. [Finite phase menus](clockwindow-grid.csv) reproduce the center at $x=2M$ for an $M$-step grid. Shortening the allowed support by 10% with the same normalized density makes the boundary positive.

[Simulated launches](clockwindow-sample.csv) use seed 5219 and 60,000 randomized bits per row. The continuous-band calculations integrate in two orders, agreeing to $2.3\times10^{-16}$. The exact target simulation fell 2.75 binomial standard errors below the analytic prediction, the largest absolute discrepancy of eight checks. This fluctuation is retained. It is separate from the quadrature error and does not set a calibration.

For $d=.1$ combine the [relative control](spinread-check.md) with up to five calibrated common turns. Use the actual unwrapped angle for compensation. Calibrate the common and relative setting distribution, control contrast, phase errors, missing and false bits separately and justify a combined absolute probability budget of .003. For example, allow .001 total variation in the joint sampling distribution, .002 radians total reference-phase error at the actual applied settings, and .001 residual bit error. Correlated preparation and setting choices invalidate this comparison. A common timing offset cannot simply be multiplied by a known maximum order when none is assumed.

Use **one** test of $w\le.9$. Keep all launches with misses as failures. The same [binomial threshold](spinread-power.csv) of 4,879 bright out of 6,000 applies since the null upper rate is .803. Conditional size is below .02423 plus .025 for joint calibration failure. [Power by detuning](clockwindow-power.csv) exceeds .9997 at the exact center but falls to .346 or less at a total error of .02, well **inside** the interval. Failure to reject does not exclude a concentrated source. These are conditional predictions for a programmable apparatus, without evidence that optical turns measure physical action.
