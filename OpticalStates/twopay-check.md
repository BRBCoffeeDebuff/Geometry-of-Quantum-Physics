# How to observe two kinds of transfer error

[Guide](twopay.md) · [Proof](twopay-proof.md) · [Protocol](twopay-protocol.md)

Use Python 3.12.14 and [pinned dependencies](README.md#replay). Run `python3 -B twopay.py` and `python3 -B twopay_plot.py` here. [Code](twopay.py) · [Figure](twopay_plot.py). Four tables and a figure reproduced byte for byte.

* [Minima](twopay-data.csv). Build the two spin differences and diagonalize the five-diagonal squared sum, checking dense eigenvalues through $N=64$. For initial and final counting use the least diagonal entry. At 2048 the coherent and counted optima at unequal angles 1 and 2.5 and targets .125 and 2 are 2.49791 and 5.02113. The limits are 2.5 and 5.03125. With opposite signs, the predicted coherent limit remains 2.5. With only one active setting, the minimum falls toward zero. The balanced classical mixture of the poles has zero mean population difference yet costs about six in the unit case.
* [Interferometer](twopay-phase.csv). Exponentiate each mixer independently and compute both arm amplitudes. A one-sided quotient at step .00002 **failed** the $10^{-6}$ target with worst discrepancy .000159. It is retained in the table. Averaging equal positive and negative steps gives worst discrepancies .08441, .000845, .00000845 and .000000085 as the step decreases by factors of ten from .02. This is a finite-difference test. Inferring small curvatures from rare dark events in hardware would need a separate precision budget.
* For the 32-excitation balanced spin coherent input the $U$ mean is 5.56776 before the first number measurement and zero after dephasing. On the other control the coherent squared miss is 2 and the two-count squared miss 17.015625. The [count table](twopay-counts.csv) instead concerns an initially filled store, with no coherence to destroy.

## A single primary test with actual counts

Independently prepare 32 excitations in the store and vacuum in the receiver. Use either of the two calibrated equal-strength settings with intensity transfer $1/32$. Count the receiver excitations and check energy accounting in both ports. Compare with a mechanism promising exactly one transfer on each launch. Count a missing reading, zero or a multiple as a miss. Characterize number preparation, loss, contamination, mixer strength, saturation, dark counts, recovery and acquisition windows separately. The combined absolute allowance .005 on the miss probability is ambitious and essential. A thresholded click cannot distinguish multiple transfers.

The passive model predicts .62627 misses. In [eight independent starts](twopay-test.csv), two or more misses challenge the fixed-unit specification, fewer challenge this calibrated passive model. Worst risks .000687 and .00598 or less. Only this contrast is inferential. It can reject a chosen implementation of a one-unit law. It cannot establish that a more general passive preparation always fails. No events observed.
