# Replaying the counterexample

[Overview](allcuts.md) · [Proof](allcuts-proof.md) · [Screen](allcuts-protocol.md)

Run from OpticalStates with the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B allcuts.py
OPENBLAS_NUM_THREADS=1 python3 -B allcuts_plot.py
~~~

The [168 direct tests](allcuts-data.csv) include seed 5002, 16 global rotations, 128 independent triples and 24 permutations and antipodal changes of the perpendicular example. The complex moment formula agrees with the input effects pulled back through the Kraus operators within $2.3\cdot10^{-16}$ at tolerance $10^{-10}$. The [grid](allcuts-grid.csv) at 12 to 96 angular divisions recovers the failed example. This does not prove global minimality. The [finite rotation table](allcuts-choices.csv) checks the attaining mixture including one setting. Three tables and a figure reproduced byte for byte.

An exploratory search over two reduced angles with seed 5002 also reached the perpendicular configuration. The proof only needs one explicit failure. For direct experimental access one could reconstruct the qubit effects using calibrated phase probes. Observations cannot distinguish two implementations that realize the same effects. The calculation excludes the specified discard rate, subject to calibrated uncertainties on the small eigenvalues.
