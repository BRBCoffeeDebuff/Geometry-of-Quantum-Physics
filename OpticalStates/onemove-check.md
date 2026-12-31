# Reproducing the first-step ceiling

[Reader](onemove.md) · [Proof](onemove-proof.md) · [Protocol](onemove-protocol.md)

With Python 3.12.14 and [pinned packages](README.md#replay) run `python3 -B onemove.py` and `python3 -B onemove_plot.py` here. [Solver](onemove.py) and [plot](onemove_plot.py). Five tables and a figure reproduced byte for byte. Keep assertions enabled. The small-size certificate uses only Python integers and exact fractions. The independent short loop at the end of the proof also ran successfully, checking all 16,129 strict interior comparisons after reflection symmetry below 256.

* [Maxima](onemove-data.csv) and [profiles](onemove-splits.csv) include every size through 256 and 513. At 32 the maximum is .37373449 and the best interior split reaches .19289522. The plot joins sampled values. No claim about the identity of the best interior split outside the computed range is needed.
* [Independent propagation](onemove-check.csv) uses a matrix exponential and agrees within $10^{-8}$. [Changed mixers](onemove-control.csv) include zero mixing and full swaps. At 31 the full swap gives a certain gain at initial receiver count 15. At 32 a full swap changes the count by an even amount. Probabilities near $10^{-29}$ there are numerical zero. At tied maxima the numerical index can be either member.
* The exact proof permits any input density operator because the initial number projection removes coherence between distinct counts. A coherent clock without that projection is a separate experiment.

## One alternative decision

Use a fixed joint count of 32, two calibrated number readings, fixed intensity fraction $1/32$, no count-dependent changes and no selection of favorable initial splits. A missing reading counts as a miss. Calibrate number resolution, false positives from pileup, efficiency, joint count, mode isolation, mixer accuracy and timing independently. Require absolute combined error at most .005. The mixer misses with probability at least .621265 after allowance, while a proposed 90% success mechanism misses with probability at most .105. In [17 independent starts](onemove-test.csv) six or more misses challenge the high-success model, fewer challenge the calibrated passive model. Worst risks .00595 and .00639 or less. This is a replacement design for the [previous test](twopay-check.md), not two chances to reject on the same data. No laboratory evidence.
