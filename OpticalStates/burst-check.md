# 41H · The cost of removing the grade cap

[Reader](burst.md) · [Proof](burst-proof.md) · [Fixed design](burst-protocol.md)

## A very demanding count-only test

Use the same two first-harmonic differences and number swaps as [41G](fewpairs-check.md). Keep all triggers. Use exact single, multiple, and everything else as the three score classes. Preserve invalid data flags. Require the same pure preparation each time, independent trials and a known response for all relevant numbers. There is no measured phase and no assumption on the mean input energy. The response must still guarantee at least .9 probability of reporting a multiple conditional on a true multiple, **including bright overloads**. A saturated meter that can return a false single for a bright burst may invalidate the test. A uniform .01 absolute bias on single probabilities must also be independently checked.

On the null, true singles below .90 imply observed single probability at most .91. Otherwise the guaranteed observed multiple probability is at least $3.0091\,10^{-6}$. The alternative is a separately prepared single randomly omitted with probability .02. It has observed single probability at least .97 and no true multiples. The [previous false-multiple budget](fewpairs-test.csv) of .0002 exceeds the guaranteed rate by a factor of about 66. **This comparison fails with that instrument specification.**

For one predeclared threshold rule and a conditional design with false multiple probability at most $10^{-6}$, the [decision table](burst-test.csv) gives the following.

* 13,900,000 independent trials. Reject the local source only with at least 13,066,000 singles and at most 27 reported multiples. The single fraction cut is .94 and the multiple fraction cut is the midpoint between the false rate and the guaranteed observed floor.
* The maximum of the two null binomial tails is below .00974. The sum of the two alternative miss tails is below .00058. Sample sizes were searched in steps of 100,000. The quoted design is sufficient, with no claim of optimality.
* Even the false-multiple certification alone needs at least 4,605,168 independent reference trials with zero such events for a one-sided 99% upper bound of $10^{-6}$. Calibration of efficiency over unknown bright counts could be harder. These conditional errors do not include failures of calibration, thermal preparation or stationarity.
* With an extra phase calibration $\|\gamma\|^2\le.01$, 700,000 trials suffice under the same improved false rate. This is a diagnostic sensitivity calculation. No multiple comparisons were used to select an observed result.

The alternative, a simple orbital promotion with occasional omission, changes the source. It is allowed by ordinary quantum theory, as are the mixer predictions. A conditionally Poisson model has single probability at most $1/e$. A phase-driven coherent state can have many quanta and has $F_3/F_2=\mu$ for $\mu>0$, consistent with the bounds. No observation has yet been made. The earlier grade-limited design is preferable when its preparation can be verified.

## Attempts to break the proof

Place probability .90 at one, $.1/[K(K-1)]$ at $K$ and the rest at zero. This is a perfectly good number mixture. It keeps $F_2=.1$ and has $F_3/F_2=K-2$ while the mean tends to .90. At $K=100$ the ratio is 98 against an upper limit below 41 for the specified pure mixer. This [control](burst-broken.csv) demonstrates why the physical restriction matters. See also the [coherent control](burst-coherent.csv).

[Code](burst.py) independently compares repeated fermionic hops with the determinant coefficients of [41D](resolved-check.md). The latter need only the first three derivatives in each variable. [36 inputs](burst-accuracy.csv) use shifts up to four, three harmonics, complex phases and several analyzer angles. At radius one the largest absolute discrepancy is below $1.3\,10^{-13}$. Depth $d$ and $d+1$ agree. Radii .6 and 1.8 control numerical scaling. [72 moment checks](burst-data.csv) include two independent copies in four channels. For independent identical sources the second factorial moment becomes $2F_2+2\mu^2$ and the third becomes $2F_3+6\mu F_2$, by expansion of the generating function. The [large-mean check](burst-stress.csv) and [curves](burst-curve.csv) evaluate the bounds directly. Plotted curves are drawn only where the calculated floor is positive. [Plot code](burst_plot.py).

Reproduce from the root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random seed is needed.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/burst.py
python3 -B OpticalStates/burst_plot.py
~~~
