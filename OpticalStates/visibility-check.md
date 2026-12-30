# Verifying setting counts and the role of the marker

[Reader](visibility.md) · [Proof](visibility-proof.md) · [Protocol](visibility-protocol.md)

[visibility.py](visibility.py) and [visibility_plot.py](visibility_plot.py) as in [Replay](README.md#replay). Python 3.12.14. Four tables and a figure reproduced byte for byte.

* [Ranks](visibility-data.csv). Use the optical permutation polynomial for every two-polarization occupation up to four, 110 patterns at three times and 511 at five. The balanced-only clock misses one number direction. At overlaps 1 and .5 both full timing and odd/even resolve it, but totals still miss one. Add .75 and totals suffice. Replacing .5 by the matching asymmetric splitter works here. Do not generalize this last observation to other caps. Threshold $10^{-9}$ for absolute rank and $10^{-11}$ relative cutoff for linear inversion. Check all columns and ten held-out Dirichlet mixtures per setting family with seed 4822. Maximum errors below $10^{-8}$ where the rank test passes. The gain column is a Euclidean weight norm, not a variance.
* [Exact witnesses](visibility-exact.csv). Multiply signed source laws at rational overlaps $1/2,2/3,1$ using rational arithmetic. Every probability difference before normalization vanishes at all selected settings. The one- and two-setting products remain observable at a held-out overlap. Degree reaches 12 in this check.
* [Direct propagation](visibility-clicks.csv) uses creation operators with a second auxiliary submode for the delayed copy and a loss completion. It reproduces the analytic gap, the equivalent total counts from an asymmetric splitter and the failure with common phase noise to $10^{-8}$. Forty-one overlap values are deterministic controls. The marker must be fresh per particle in the one-body transfer, with no coherent dependence on the unknown input polarization.

## One proposed decision

Use the [48R preparations](fullclock-input.csv), $\rho=1/2$, .90 efficiency and the single-count event. A and B predict .38091416 and .38501479. In [2,097,152 iid launches](visibility-test.csv), at least 803,135 single registrations favor B. Fewer favor A. Both worst binomial errors below .00089 at .001 absolute bias per source, using the first successful midpoint design on powers of two. This one design compares the specified preparations. It does not estimate a full probability table to the same precision.

Check relative amplitude and mode overlap using separate short pulses. A measured one-photon fringe alone cannot certify the marker. Include known adjacent pairs, a common phase control, blind tests of both polarization responses, complete gate coverage including coincident arrivals, dark events, recovery and preparation errors. If these do not bound the net error, the test is inconclusive. A counter on each exit remains much simpler if available. No laboratory data.
