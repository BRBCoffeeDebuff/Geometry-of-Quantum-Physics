# Power-only and resolved calibration checks

[Reader](gainlaw.md) · [Proof](gainlaw-proof.md) · [Literature and protocol](gainlaw-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B gainlaw.py
OPENBLAS_NUM_THREADS=1 python3 -B gainlaw_plot.py
~~~

[201 inputs](gainlaw-data.csv) · [48 separation tests](gainlaw-close.csv) · [Five linear solves](gainlaw-fit.csv) · [Program](gainlaw.py) · [Plot](gainlaw_plot.py)

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 5810 generates endpoint laws and 25 held-out inputs for each fit. Fractions verify the three-gain counterexample exactly. A separate QR of two actual real components with one stretched row computes the output readings. Fitting the reciprocal linear system for two through six separated gains recovered every component of $d$ to within $7.1\times10^{-14}$ and held-out means within $7\times10^{-16}$ against $10^{-9}$. With half-separation $10^{-7}$ the two-check system had condition number about forty million. Recovery error rose to $7.22\times10^{-9}$ and the aggregate discrepancy fell below $8\times10^{-9}$. The flagged contribution remained above 0.075. These are numerical stability checks, without statistical uncertainty.

**One experimental comparison.** In a controller where the gain label is recorded separately, use half input on one arm and full input on another. Fix the unchanged-gain label before data collection. Under the joint null of affine reports, correct update factors and zero mean bias everywhere, $J_{\rm unit}(1/2)=0$. The three-gain alternative predicts $-0.08$. Independently calibrate the full and half states, gain assignment, output scale and drift. Budget 0.005 total discrepancy from calibration, risk 0.005. With 6,000 independent preparations per arm, score $\mathbf1_{\rm unit} r$ and $\mathbf1_{\rm unit}/2$ respectively, and subtract sample means. The two-sided joint Hoeffding margin is at most $1.5\sqrt{\log(800)/12000}<0.03541$. Use threshold magnitude 0.041. Assign failed trials the possible score range and require rejection for every completion. This single test can reject the joint null at risk below 0.01. Passing one label alone does not establish the full law. The test does not distinguish an equivalent classical feedback implementation from a quantum probe.
