# A shorter trial with higher calibration demands

[Reader](shortclock.md) · [Proof](shortclock-proof.md) · [Literature and protocol](shortclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B shortclock.py
OPENBLAS_NUM_THREADS=1 python3 -B shortclock_plot.py
~~~

[Deterministic comparison](shortclock-data.csv) uses the scalar formula, a two-state matrix exponential and independent Bessel density quadrature with the explicit edge atom. Largest error below $7.8\times10^{-14}$ for $a=.05,.2\pi,1,2,\pi$, including dimensionless frequency 120.25. The registered tolerance was $10^{-9}$. [Sampler](shortclock-draw.csv) uses seed 5220, 80,000 draws per duration and reuses those draws for the frequencies. The largest standardized difference was below 2.80. The rows are correlated. [Response curves](shortclock-curve.csv) and [scaling](shortclock-scale.csv) use the analytic laws.

For $a=\pi/5$ the edge atom is .830584. Removing it and renormalizing the continuous component gives .93632 at the edge, violating the proposed ceiling. Using that atom alone gives one at $x=2\pi$. Rounding the random time to eighths restores a perfect alias at $16\pi$. These are failures of different parts of the construction.

[Alternative designs](shortclock-power.csv) use independent trials, one randomized setting per trial, all missed controls marked as failures after any planned relabeling, and total probability bias at most .0005. Calibrate the maximum common angle, relative phases, visibility and bit assignment independently. A controlled shared change of time scale can be accommodated by designing $a$ for the smallest realized maximum and keeping the same relative setting distribution. A displaced atom is not a small total variation error. Uncorrelated setting jitter, unbounded frequencies and biased relabeling need their own bounds. The following figures assume the stated bias has been achieved.

| One preselected protocol | Reject $w\le.9$ at bright count out of 100,000 | Conditional size | Power at centered pair |
|---|---:|---:|---:|
| Positive sampling | 83,053 | .02481 or less | .9746 |
| Added sign reversal | 53,137 | .02475 or less | .2599 |

These are prospective alternatives with .025 reserved for calibration. Only positive sampling passes the .9 power goal. Both tests retain the background variance of the relative measurement. A separately measured common phase may avoid it.
