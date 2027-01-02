# 59J · Two-sided numerical and rational checks

[Reader](pricegap.md) · [Proof](pricegap-proof.md) · [Literature and protocol](pricegap-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pricegap.py
OPENBLAS_NUM_THREADS=1 python3 -B pricegap_plot.py
~~~

[504 search problems](pricegap-data.csv) · [Feasible families](pricegap-probes.csv) · [Solver](pricegap.py) · [Rational certificate](pricegap_exact.py) · [Figure](pricegap_plot.py)

The solver searches mixtures of two-level real states with varying centered norm and integer block sizes. It also permits a uniform diagonal state completely outside the input mode and the signed row of 59I with unrestricted mixing weight below one. A permutation average is understood for every family. The table identifies that special signed row by a flag. Reconstruct optimized rows independently and apply the orthogonal transforms. The first implementation reused the positive uniform component at both signs of the signed row’s mean. The check failed. The corrected code uses the original signed row explicitly. Maximum constraint and price discrepancy was below $2.5\times10^{-12}$ at tolerance $10^{-9}$. The largest width at the finest resolution across the held-out twelve-path grid was below 0.000680. No Monte Carlo seed.

At the specified eight-path point the achievable upper prices using 64, 512 and 4,096 intervals were 0.07058434, 0.07051686 and 0.07051545. The lower certificate was 0.06956895 throughout. The rational witness uses nearby rounded amplitude ratios and resolves its mixture weights exactly. For a standalone check run the following in OpticalStates.

~~~sh
python3 -B pricegap_exact.py
~~~

### Scale of an optical check

Preselect $m=8$, $D=7/8$, $W=0.6$. A price near 0.047 would contradict the stronger certificate for calibrated conditional shares. As a planning calculation set three simultaneous one-sided statistical allowances of 0.001 for $D,W,Q$, then allow an extra 0.001 apiece for independent calibration and losses. With scores in $[0,1]$, 2.05 million independent launches per setting suffice for the statistical allowances by Hoeffding and a union bound at 5%. Use the lower $D$, upper $W$ and upper $Q$. Reject only if the last is below the new formula with those limits, using zero for negative $kD-W$. The formula increases with $D$ on the relevant interval above $1/2$. Keep all launches and independently calibrate the choice probabilities, splitter balance and loss. This design would not resolve the small interval between the best measured constructions and the stronger floor. Both bounds apply inside ordinary quantum theory.
