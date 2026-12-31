# Gain trajectories and controls

[Reader](fairplane.md) · [Proof](fairplane-proof.md) · [Literature and protocol](fairplane-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fairplane.py
OPENBLAS_NUM_THREADS=1 python3 -B fairplane_plot.py
~~~

[85 round summaries](fairplane-data.csv) · [Exact short trees](fairplane-tree.csv) · [Record comparisons](fairplane-records.csv) · [Program](fairplane.py) · [Plot](fairplane_plot.py)

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 5809. The simulator uses only individual row norms for random choices, modifies actual complex matrices and computes a fresh QR. Determinants are diagnostic only. A second solver recursively changes the two groups of weights and enumerates every sign history through 8 or 10 steps. The largest disagreement on any branch is below $2.2\times10^{-15}$ against $10^{-9}$. With independent unbiased coins the tetrahedral mean still passes the two-round check by symmetry, but the tilted plane has total variation error 0.04312 and the rank-three plane 0.14887. The simultaneous control verifies $257/321$ directly.

Each simulated variant uses 8,192 launches. In the three feedback cases the maximum drift of a sample mean minor over 32 subsets and 17 times is 0.00928 rounded up. The simultaneous 99% Hoeffding allowance is 0.02661 by union bound, allowing correlation between times on one launch. After 16 rounds the mean remaining action outside the top pair for the tetrahedron was 0.000426 versus the conservative 0.02815 bound. Querying just the first row instead left 0.66965. Neither a small sample mean nor a rounded pair is evidence for exact finite delivery. Finite precision can eventually erase tiny components.

**One proposed controller check.** Prepare the symmetric plane and randomize launches between two arms. Apply the simultaneous gain control in the first arm and skip it in the second. Then run 20 fair rounds on each launch. Score the two largest readings being 12 or 34 at the end. Count invalid records adversarially when testing a predicted separation. The ideal difference is $257/321-1/3=0.46729$ up to rounding in both arms of at most $2(0.8)^{20}<0.0231$. Budget 0.04 additional absolute contrast error for input, conditional biases, tie resolution, losses and readout, independently calibrated at risk 0.005. For 600 independent launches per arm the simultaneous two-sided sampling margin for the difference is $2\sqrt{\log(800)/1200}<0.150$. Reject the predicted separation if the measured contrast is below 0.25 at combined risk below 0.01. This is a proposal to check an engineered update. A quantum occupation probe with the same single-row operations makes the same conditional predictions. The joint randomized operation needs its own physical implementation.
