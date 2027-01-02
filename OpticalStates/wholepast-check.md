# Direct optimization of possible meter laws

[Reader](wholepast.md) · [Proof](wholepast-proof.md) · [Literature and protocol](wholepast-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B wholepast.py
OPENBLAS_NUM_THREADS=1 python3 -B wholepast_plot.py
~~~

[44 linear programs](wholepast-data.csv) · [Example extremal laws](wholepast-laws.csv) · [Stability curve](wholepast-curve.csv) · [Solver](wholepast.py) · [Plot](wholepast_plot.py)

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. No random sampling. A linear program assigns all probabilities on five or nine meter values independently at every starting share. It constrains normalization, means and the sum of positive excesses of the law over its one-step mixture. A second method solves the absorbing Markov chain for each possible symmetric stopping boundary. A third starts with the tent function and iterates the scalar decision recursion. The largest difference between direct optimization and stopped risk on the finite grids was below $5.1\times10^{-15}$ against $10^{-8}$. An initial check mistakenly compared the full absolute sum with the TV tolerance. The two probability laws have equal mass so the appropriate quantity is half that sum. The separate positive-part optimization did not require a change.

At zero allowed discrepancy, restricting checks to the interiors of $|j|\le4,8,12$ allows central scores 0.00778210, 0.00003052 and 0.0000001192. These are real finite-coverage effects. With a 1% allowance all three extents give 0.07392996. The curve uses boundaries through 20, sufficient over the plotted range since cost increases with $k$ and the subsequent possible decreases in terminal loss are smaller. An incomplete test at the midpoint alone allows score 0.4 using the three-point laws with midpoint weight $\min(0.4,H(x))$. This rule misses the comparison at a neighboring share by 0.192. The log-odds ripple checks the failure without boundary control.

**One proposed calibration challenge.** Preselect the seven interior shares through $|j|=3$. Use actual late routing and measure $H(Z)$ on all launches. In a separate arm randomize the preparation to $x_{j-1}$ or $x_{j+1}$ with the calibrated sign weights, and measure $H$ without the late probe. The difference of means is predicted zero by exact consistency. This is a necessary consequence, insufficient for conditional identification. For each of the 14 means take 30,000 independent trials. A two-sided simultaneous Hoeffding margin per difference is $2\sqrt{\log(5600)/60000}<0.0240$ at family risk 0.005. Allow 0.005 absolute systematic error per difference, with aggregate calibration risk 0.005. Any difference of magnitude above 0.029 after all possible assignments of missing data challenges exact consistency. Calibrate response bounds, means, timing, the two gain laws, input shares and switch independence separately. The 0.192 failure is resolvable under these assumptions. This design does not certify 1% TV, and all trial counts are proposals.
