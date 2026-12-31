# Independent tests and a separate half-input challenge

[Reader](equalsteps.md) · [Proof](equalsteps-proof.md) · [Literature and protocol](equalsteps-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B equalsteps.py
OPENBLAS_NUM_THREADS=1 python3 -B equalsteps_plot.py
~~~

[120 rows](equalsteps-data.csv) · [Calculation](equalsteps.py) · [Plot](equalsteps_plot.py)

* For 19 positive and nine reversed gaps from 0.10 in steps of 0.05, solve the complex orthogonality condition independently by linear programming on orders $-24$ through 24 with SciPy HiGHS. Compare with the cost of the explicit zero and opposite-order construction. All higher benefits are at most $2/25$, strictly below each computed maximum. Each tested maximizing order allows nonnegative probabilities. Compute the lamp flags by projecting the evolving vectors and enumerating all eight patterns.
* For both half-price readers use 36 triples each, from $(1,0,0)$ to $(.65,.175,.175)$. The two meters give identical wave overlaps. The table gives separately the flag probability at half input. The independent entangled examples use 20 complex four-qubit states, local unitary bases and uneven shares with NumPy seeds 55200 through 55219. Average all 24 assignments without selection.
* Reconstruct the purified response with 64 equally spaced points and check the spectral price by discrete Fourier transform. This resolves every occupied order in these cases. Arbitrary higher orders on a real device can alias. Check the unwrapped extremum by scalar root finding and explicit three-order weights. Absolute tolerance $10^{-8}$ on identities, linear programs and inequalities. The rows are numerical examples, with no sampling intervals.

## A proposed test

Calibrate the increment control, phase reference and total amount independently. Use a finite meter with a verified spectral ceiling or a controlled upper bound on the entire tail of $\sum |k|w_k$. Test sequential increments against their sum on randomly held-out pairs and check the response period interferometrically. A finite set of fringe samples alone cannot upper-bound an unlimited spectrum. In particular a response that rotates a multiple of the number of samples between grid points can be invisible. The [55I meter](pinmeter.md) violates the common-increment premise.

Suppose $B\le0.5$ is independently guaranteed. In 100,000 independent identically prepared launches, a record of zero failed counts gives a one-sided 99.5% upper limit $1-.005^{1/100000}$ on $p$, hence $R\le.017882$. The mean squared fraction missed at the unique lamp is then at most 0.035764 with failures charged one. On another 10,000 launches, interfere the spare's responses to zero and half at zero reference phase. Score bright $+1$ and dark $-1$. The mean should be at most 0.517882. Reject this upper constraint for a sample mean above 0.550435 plus calibrated systematic allowances, by a one-sided 99.5% Hoeffding bound and a union bound. The exact minimum predicts 75% bright. The price limit and duty of a common response need their own uncertainty allowances if estimated. Keep unresolved count trials as errors and unresolved interference outcomes least favorably.

A simpler separate choice is to test the two readout rules with the very same half input and no reference. In 100 independent trials classify a sample fraction above one half as the wider yes space. Hoeffding bounds either error by $\exp(-12.5)$ under the specified ideal examples. A bias of at most 0.05 toward the other model weakens this to $\exp(-8)$. These are alternative predeclared comparisons. Allocate family error again if combining them. Neither would reject quantum physics. The narrow and wide projectors are conventional quantum measurements.
