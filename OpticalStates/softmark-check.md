# Branching checks, a vacuum attack and a coherent failure

[Reader](softmark.md) · [Proof](softmark-proof.md) · [Literature and protocol](softmark-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B softmark.py
OPENBLAS_NUM_THREADS=1 python3 -B softmark_plot.py
~~~

[Exact weight counts](softmark-weights.csv) recursively count 347 irreducible cases by interlacing. They check the light-orbit and zero-weight bounds without raising operators. [Bounds](softmark-data.csv) tabulate equal calibration error and cost excess. The plotted upper bounds are deliberately conservative.

[Scalar and opposite pair](softmark-zero.csv). With $J=I/\sqrt m$ prepare $\sqrt p J+\sqrt{(1-p)m/(m-1)}(e_1e_1^\dagger-I/m)$ in the conjugation representation. Measure diagonal positions, declaring the other subspace a miss. Direct Fourier rotation gives maximum cost $2(1-p)$ since equal mixing minimizes the surviving diagonal norm. At $m=3,p=.5$ the cost is one and the calibrated error is about .0286. The uniform budget alone does not identify the fundamental wave.

[Size-dependent fault](softmark-faults.csv). For even $m$ take normalized uniform columns $a,b$ on the first and second halves. Precede an ordinary reader by $H=I-2ww^*$ where $w=(a-b)/\sqrt2$. Each single-path input has failure $4(m-1)/m^2$, uniformly in its phase. Yet $Ha=b$. This refutes an array-size independent output guarantee from just these two errors. The source and the ideal representation are unchanged. Matrix checks include $m=128$ and use tolerance $10^{-9}$.

[Diagnostic](softmark-test.csv). Prepare $a$ in a calibrated 128-path network with relative phases locked. Count reports in the second group. With the two pure alternatives, an independent combined rate error at most .01, and misses counted in the first group, at least 10 of 20 reports in the second rejects the ideal device at size below $1.7\times10^{-15}$. Power for the exact reflection with the same allowance exceeds $1-1.6\times10^{-17}$. Reserve .025 for joint calibration failure. A wrong input wave or phase drift could also cause the discrepancy. Seed 5301 tests the decision logic on 10,000 simulated batches at each rate. The binomial tails are analytic and were not estimated from the absence of rare errors.
