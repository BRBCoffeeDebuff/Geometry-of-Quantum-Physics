# The equalizer works and the intended decision fails

[Reader](darkmode.md) · [Protocol](darkmode-protocol.md) · [Proof](darkmode-proof.md)

Run [darkmode.py](darkmode.py) and [darkmode_plot.py](darkmode_plot.py) as in [Replay](README.md#replay), Python 3.12.14, seed 4819. Import only the [two source recipes](fullclock.py) for the inputs. Four tables and one figure reproduced byte for byte.

* [Transfer](darkmode-bounds.csv). SVD of the rectangular matrix at zero and three independent arbitrary masks per length, 2–8 times, verifies the analytic efficiency and contraction to $10^{-8}$. A zero column forces uniform survival zero. The gap column uses the two specified **number laws** under thinning at each length. The physical three-slot preparations require at least three slots.
* [Direct amplitudes](darkmode-data.csv). A vacuum completion and bosonic creation operators propagate both polarizations separately. All output bins agree with direct binomial thinning through four photons to $10^{-8}$. Before the coherent filter the two total laws agree. [48R](fullclock-proof.md) shows that measuring the times first also erases their difference even if all results are retained.
* [Mismatch](darkmode-control.csv). Vary one delay phase with the sorter held fixed. A .01 radian error gives a general cap-four variation bound about .00295, while these particular preparations change by less than $5\times10^{-7}$. The worst bound is conservative and cannot replace direct calibration.

## Decision

Freeze the link phases and set $\nu=.90$. For three inputs $\eta=.13180195$. The [earlier input difference](fullclock-proof.md) gives a gap $4\eta^4/30=.000040237$ in the frequency of exactly one registered photon, .282271 for A versus .282311 for B. With .001 residual absolute error each, the allowed intervals overlap. **There is no valid test using this single rate at that allowance**, even with unlimited launches.

For scale only, with no bias and independent trials, the first passing power-of-two sample size in the [midpoint design](darkmode-test.csv) is 4,294,967,296. At least 1,212,430,399 one-count events favor B. Both nominal risks are below .002. This is neither an optimal design nor a recommended experiment. The more informative [combined total](fullclock-check.md) needs 310 starts under its assumptions. No trials were run. Check any proposed substitute against the same phase stability, vacuum, recovery, preparation, gate and loss requirements with no omitted pulses.
