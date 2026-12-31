# 44K · A two-setting preparation test

[Explanation](region.md) · [Proof](region-proof.md) · [Prior work](region-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/region.py
python3 -B OpticalStates/region_plot.py
~~~

[Versions](README.md#replay) · [Code](region.py) · [Plot source](region_plot.py). [Exact chain predictions](region-data.csv) vary the chain from 2 through 64 steps. [Exhaustion](region-sets.csv) tests every nonempty proper subset of the cyclic spaces of even sizes 4 through 16, all shifts through half a turn and chains of 2, 3 and 5. Integer arithmetic gives no violation. [Integration](region-curve.csv) evaluates the moving event by splitting at the moving boundary and agrees with the two exact laws within $10^{-9}$. [Midpoint error](region-refine.csv) at 32,768 points is about .0000113 and .0000044 for the held-out turns. The indicator has a jump, so these grids do not reach the analytic tolerance. [Random trials](region-sampling.csv) use seed 4411 and inverse sampling from the uniform and cosine laws. Errors there are sampling errors only. Each angle uses the same underlying draws within a batch.

## One decision

For fresh balanced one-unit preparations compare unconditional full return at a half turn with loss at a twentieth of a cycle. This can be performed on a controlled rotating dial or a single-excitation two-port interferometer. The null is the explicit invariant region model with uniform share at least .5. The target curve gives $L=R(\pi)+10[1-R(\pi/10)]=.2447174$. This also holds for the ordinary biased dial. Bound phase, preparation drift, missed returns, detector classification and stray events by .003 absolute per rate using independent calibrations. Count only certified full returns as yes. Retain every other trial as no. Use randomized independent groups with recovery time between attempts.

With [2,828 attempts at the half turn and 28,280 at the short turn](region-test.csv), reject the null at empirical $L<.3723587$. The worst allowed expected values are at least .467 under the null and at most .277718 under the alternative. The weighted Hoeffding bound has denominator $1/2828+100/28280$. The size and miss bounds are below .01 with the unrounded threshold in the table. All other angles are diagnostics. The inference depends on the same dynamics and same event across settings. It excludes the specified uniform component, leaving other classical preparations possible.
