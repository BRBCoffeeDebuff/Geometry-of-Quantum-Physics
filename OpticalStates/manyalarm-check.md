# Phase averaging and the preparation cost of hiding arrivals

[Reader](manyalarm.md) · [Derivation](manyalarm-proof.md) · [Protocol](manyalarm-protocol.md)

Run `python3 -B manyalarm.py` and `python3 -B manyalarm_plot.py` with Python 3.12.14 and [pinned dependencies](README.md#replay). [Solver](manyalarm.py) · [Figure](manyalarm_plot.py). Four tables and one figure reproduced byte for byte.

* [Three-body check](manyalarm-check.csv) uses seed 4813, four arbitrary complex symmetric amplitude arrays at each of 2, 3, 5, 8 slots. Apply the rectangular map on all three time indices. Four settings reproduce 31 within $10^{-8}$. This is exact integration of a finite trigonometric polynomial. The phase grid does not count as independent observations.
* [Finite packets](manyalarm-data.csv) propagate individual waves with disjoint outputs. Test widths 2 to 512, offsets 0 and .23, and orders 2, 3, 4, 8. The $k+1$ rule agrees with a $4k+1$ rule and a separate polynomial calculation within $10^{-8}$. With three unrotated packets of width 32, three choices give .001270 and four give .032097. At 512 they give .00000527 and .031254. If told the actual setting first, the source could use three lowest-transmission waves and reduce this further.
* [Cost](manyalarm-cost.csv) counts independent starts needed for a 99% chance of **one** alarm with a clean background. At .90 efficiency the bound for eight photons needs 350,553 starts. A .001 absolute bias on either prediction already overlaps at $k=5$. Simply repeating trials cannot remove that systematic ambiguity.

## One proposed comparison

To distinguish an input always below three photons from one always having at least three, draw equally from four phases for each launch. Monitor one full output with at least .90 independent detection efficiency per quantum and number resolution through three or more. Allow .001 residual absolute bias after calibration, including false multiples, missing readings, input contamination, phase setting errors, detector recovery across the entire aperture and dead times. The chosen phase must not reach the source before emission. Count all pulses. Over [383 independent starts](manyalarm-test.csv), at least three alarms challenge the lower-count model, fewer challenge the higher-count model. Worst binomial risks .00701 and .00995 or less. This design tests the two stated extremes. Neither a low alarm rate nor a high one gives a complete occupation distribution. No data collected.
