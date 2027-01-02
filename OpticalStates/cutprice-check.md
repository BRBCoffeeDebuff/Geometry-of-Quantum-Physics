# Verifying the product weights

[Overview](cutprice.md) · [Proof](cutprice-proof.md) · [Search](cutprice-protocol.md)

Run from OpticalStates in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B cutprice.py
OPENBLAS_NUM_THREADS=1 python3 -B cutprice_plot.py
~~~

* [Cost](cutprice-cost.csv) gives the individual parts. With .0016 the shortfall is .000281962 per row. With .002 the remaining room would be .000118038 per row.
* [Rates](cutprice-data.csv) use 125 fixed triples including the origin and faces, and 128 random triples with seed 4919. The dyadic product calculation with the last diagonal squares integrated exactly agreed with the independently expanded polynomial within $3.8\cdot10^{-19}$ and the complex three-minus projection within $2.8\cdot10^{-17}$ in the sign-table check. Here the other signs use the quantum lower moments. This is a test of the correction alone. The algebra applies to all permutations and antipodes by relabeling. The complete simulation still needs its own check of those cases.
* [Depth](cutprice-depth.csv) checks 49 pairs at eleven truncations. Dropping the residual squares misses the endpoint value by exactly the predicted bound. Restoring them agrees within $6\cdot10^{-16}$. The tolerance was $10^{-10}$. All four outputs were reproduced in a fresh directory.

Changing one outside answer on the last exterior label for the first group gave no certificate when applied to every reserve at .002 or .0025. In exploratory floating projections, mixing in this choice only 22% of the time at .00195 or 33% at .002 reached the target. That search used the previous dual to choose the label. A fresh verification must include reflected and unreflected versions of both choices. No confidence level is assigned to selecting a feasible construction.
