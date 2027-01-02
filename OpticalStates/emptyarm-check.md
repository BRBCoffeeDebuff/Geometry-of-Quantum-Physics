# Offset sectors and a bounded blank monitor

[Reader](emptyarm.md) · [Proof](emptyarm-proof.md) · [Literature and protocol](emptyarm-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B emptyarm.py
OPENBLAS_NUM_THREADS=1 python3 -B emptyarm_plot.py
~~~

[Loop controls](emptyarm-data.csv) · [Continuous offset](emptyarm-bands.csv) · [Allocation check](emptyarm-lp.csv) · [Sensitivity](emptyarm-tail.csv) · [Program](emptyarm.py)

Seed 5209. Exponentiate shifted path projectors, compare coherent bypass and ray return and conjugate by complex random mixers. The unequal-shift case violates swap covariance by exactly the mismatch in operator norm. The held-out four-mode and 0.037 cases obey the corresponding formulas. Integrate the continuous offset by Gauss–Legendre rules with 4 through 32 nodes. Errors at 16 and 32 are below $10^{-9}$. The independent positive-weight linear program varies the blank value on the offending part of the distribution, including its mean value in the grid. Its 60 cases match the bound to $8\times10^{-15}$ or better. These are deterministic probability calculations.

### A possible calibration experiment

Use a controlled opposite turn on two commuting calibrated phase generators, with a coherent bypass. On randomly assigned copies check the reference with a bounded monitor returning a flag of conditional probability $\min(Q_b,0.1)/0.1$. Such a monitor needs a separate calibration, including small nonzero values. A photon counter calibrated only on integer orders would assume away the main question. Missing outcomes count as flags. Confirm common preparation, coherent loop implementation and phase zero, stable dark port, detector response, loss and absence of input labels.

Test whether at least 10% of the signal orders are at distance 0.1 or more from an integer. Either the blank clipped mean exceeds 0.002 or the relative dark probability is at least 0.00618466599 by the bound, increasing in $p$ where positive. Require independent calibration with failure probability at most 0.025 that downward shifts of monitor and dark probabilities are at most 0.002 and 0.001 respectively. Under the null at least one measured probability is then at least 0.018 or 0.00518466599 respectively. Take 242 monitor and 843 loop launches. Reject only if **both** flag totals are zero. Each relevant zero-count probability is at most 0.0125 by the binomial law. With true independent flag rates 0.0001 in both arms power is about 89.7%. This is a sensitivity study. It cannot derive the value of an action unit or certify exact spectral support.
