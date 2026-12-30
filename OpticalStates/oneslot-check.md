# Checking the unseen coordinate

[Reader](oneslot.md) · [Derivation](oneslot-proof.md) · [Registration](oneslot-protocol.md)

From OpticalStates under the [replay environment](README.md#replay)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B oneslot.py
OPENBLAS_NUM_THREADS=1 python3 -B oneslot_plot.py
~~~

[Angular intervals](oneslot-data.csv) · [Two mixture comparisons](oneslot-mixtures.csv)

The code finds the middle generalized roots of $4S+yYY$ and checks positivity at both endpoints and the midpoint and failure just beyond either endpoint. Convexity of the feasible interval makes these checks useful. The proof uses simpler inequalities independent of root sorting. The scan covers 361 angles. Direct normalized conditional probabilities agree to below $10^{-9}$, seed 5015. The two rotated inputs give the same interval by conjugating both output qubits with $Z$. An ordinary channel transmitting the input to one reader and giving the other a blank admits $y=0$ throughout.

For the first comparison, the ranges overlap from zero to about 0.02566. For the centered comparison the $Z$ range is about $[-0.31126,-0.04796]$ and the $X$ range $[0.16804,0.29032]$. Two tables and a figure replayed byte for byte. The latter interval separation is inferred from trusted measurements and positivity. No $Y$ observation was simulated.
