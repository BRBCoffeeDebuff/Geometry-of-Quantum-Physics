# 58U · Accuracy, action and energy checks

[Reader](softrecording.md) · [Proof](softrecording-proof.md) · [Literature and protocol](softrecording-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B softrecording.py
OPENBLAS_NUM_THREADS=1 python3 -B softrecording_plot.py
~~~

[234 cases](softrecording-data.csv) · [Code](softrecording.py) · [Figure](softrecording_plot.py)

The main calculation changes measure to a fair walk, obtains the posterior variances, and adds deterministic ramp costs by martingale orthogonality. The independent check enumerates all prefixes through eight bins, multiplies amplitude pairs and constructs the complete signed derivative on half-bin cells. It integrates the logarithmic kernel over every pair of cells and checks mean square error and ordinary energy. Largest absolute difference below $6.3\times10^{-15}$ against tolerance $10^{-8}$. Empty check entries denote larger records. No sampling was used.

In the table, ramp zero means the exact overshooting pulse. Minus one means the constant trace. Additional dephasing strengths 0.25 and 2, zero coupling and two rates of decreasing tolerance check the limits. The plotted drop when the recorder first qualifies for a simple ramp is a change in the chosen construction. The comparison of achieved and required costs leaves a finite gap. The asymptotic theorem does not equate these finite values.

### A possible bench check

Drive one line twice with the same precomputed signs, once with the exact script and once with causal smoothing. Independently calibrate duration, height and line impedance, resolve the reset, integrate signed voltage and compare the normalized bin averages with the stored estimates. Include unmeasured high-frequency action from the energy audit and the low-frequency uncertainty from baseline drift. The dominant risk is that bandwidth loss itself acts as a smoother.

Predeclare 64 bins, $\lambda=1$ and tolerance 0.05. The ramp predicts 0.04320 root mean square error, normalized action 0.43930 and normalized energy 6.3110, compared with 0, 0.65161 and 61.3891 for exact writing. To check an individual launch, calculate the actual predicted values for its word before driving either waveform. A paired discrepancy greater than independently certified simultaneous limits of 0.003 in error and 0.02 in normalized action rejects that implementation for the tested word. Include every missing or clipped trace as unresolved. The ensemble values require averaging over the specified preparation. A check of one script does not establish optimality or a geometry of quantum outcomes.
