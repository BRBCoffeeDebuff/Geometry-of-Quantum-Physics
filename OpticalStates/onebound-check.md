# Checking the equality curve and the full parent

[Summary](onebound.md) · [Proof](onebound-proof.md) · [Search](onebound-protocol.md)

From the repository root in the [pinned environment](README.md#replay) use the first command for Notes 49U–49Z, or just the last two for this theorem.

~~~sh
python3 -B OpticalStates/verify_early.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onebound.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/onebound_plot.py
~~~

The clean six-note replay reproduced **17 tables and six figures** byte for byte with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Matplotlib 3.10.8.

1. The function brackets uses 30-digit outward intervals to verify the signs used in the proof and the tighter bracket $.6655393306<e_0<.6655393307$. The other displayed roots use the analytic equation with a bracketed scalar root finder.
2. [Parent tests](onebound-data.csv) use seven designated cases including zero, $e_0$ and one, plus 80 fresh efficiencies at seed 4926. At both the boundary and a lower visibility, construct the scalar and both vector components of all $27^2$ parent effects. For lower efficiencies apply a second independent thinning to both hypothetical outcomes. Check positivity and both full marginals to $10^{-10}$. The largest marginal or normalization discrepancy was below $9\cdot10^{-16}$. The pattern rates come from the [independent Kraus sums](partialsigns.py). The full-registration endpoint matches [49W](splitvote-proof.md).
3. [51 comparisons](onebound-compare.csv) check the analytic threshold against the earlier independent disk optimizations with 96 segments per quadrant. Every value is between the polygon estimates within $10^{-9}$. At registration .80, .90 and .98 the exact equation gives visibility thresholds .950372, .923212 and .905546 approximately. The two-flag counterexample outside the family passes the scalar inequality yet fails the disk criterion.
4. For an actual experiment retain the [fixed weights and score](fivescores-check.md). The nonlinear curve concerns a model family and does not license choosing reporting weights after looking at outcomes. The .80 and .995 forecast is above the compatibility boundary. The two competing physical descriptions here are a specified quantum channel and its early classical replacement. This says nothing about a discrepancy between that channel and standard quantum theory.
