# Auditing one source over 27 boxes

[Reader](threeregions.md) · [Frozen protocol](threeregions-protocol.md) · [Proof](threeregions-proof.md)

Run [threeregions.py](threeregions.py) and [threeregions_plot.py](threeregions_plot.py) per [Replay](README.md#replay). Python 3.12.14, seed 4914. Four tables and the plot reproduced byte for byte from a clean directory. An earlier duplicate of the all-rows table under a preliminary filename caused the file inventory check to fail. The two files compared equal and the duplicate was moved out of the research tree before replay.

For a certificate-only check run from OpticalStates

~~~sh
python3 -B -c 'from threeregions import verify_laws,costs; verify_laws(); print(costs())'
~~~

A bit string is three character triples in receiver order. Each triple lists the minus indicators at 0°, +60°, −60°, with one meaning minus. The [full positive reserve](threeregions-all.csv) and [sparse reserve](threeregions-sparse.csv) use all 265 allowed strings in the same order. The second solution may use zero weights. A linear program suggested the rows, followed by exact rational verification. Floats are unnecessary for either certificate or the [comparison of costs](threeregions-budget.csv). The CSV of costs displays rounded figures.

The [numerical table](threeregions-data.csv) compares six choices of offsets per combination, including a center, a corner, a deep scale and three held-out triples. The code expands local responses for every regular replacement, groups inactive seven-row distributions by the identity in [49M](darkcube-proof.md) and evaluates active spline terms. The independent reference uses complex matrix propagation. Maximum discrepancy over the 162 configurations and eight signs below $1.1\times10^{-15}$. All 27 records after independent .90 erasure agreed within $8\times10^{-16}$. Absolute tolerance $10^{-9}$. Relative error near the six dark combinations was below $2.1\times10^{-15}$ against the stable polynomial. At exact centers the zero is checked by fractions.

A broken control opens only the one dark permutation with categories 1,2,0. It misses the other five triple probabilities even at the first tested corner. For example the 0,1,2 corner has probability about $8.68\times10^{-12}$ in both complete models, against zero in the control. The difference is mathematical and far below ordinary experimental resolution. There is no sample size that separates the full models on these sign and independent miss records. Use the [49I test](dialrate-check.md) only for the narrower angular hypothesis. No detector data were collected.
