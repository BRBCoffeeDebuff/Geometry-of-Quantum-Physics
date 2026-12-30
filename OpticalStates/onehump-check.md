# An independent certificate and a failed sign check

[Reader](onehump.md) · [Proof](onehump-proof.md) · [Literature and protocol](onehump-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onehump.py
OPENBLAS_NUM_THREADS=1 python3 -B onehump_plot.py
~~~

To bypass the entire search run **python3 -B onehump_exact.py** in this directory with the stored [integer witness](onehump-trial.csv). [Bounds](onehump-data.csv) are rounded outward for the interval. The previous one-parameter estimate was about .06055. The new width .0001554563 passes the .00025 target. The transfer is at least .5000065173 and speed squared about .249995046. The Taylor error allowance is below .000001754. The physical transfer requirement is an inequality. Dilution with the zero profile also gives an exactly half-transfer competitor at no greater cost.

* [Search](onehump_search.py) uses a Krylov root search for stationary finite cosine angles with the value at zero subtracted. The target margins .50001 and .249995 pay for rounding. The potential comes from the real projection of the Euler equation onto the column, with the constant removed. A .0003 reduction in the transfer multiplier balances the two matrix tests. These choices followed exploratory trials. The exact inequalities are independent of their selection.
* **Discarded sign.** An early floating point calculation used $1-\sum_j C_{jk}/d_j$ in the pinned sum with the potential sign used here. At cutoff eight it suggested .08019 for nearby search settings, above a realizable cost. Expanding the square shows the required plus sign. The wrong estimate has no standing. At the corrected sign, [twelve harmonics fail](onehump-minors.csv) to certify both matrices at the chosen constant, 24 succeed. Removing the pin fails even at 24. Indeed a constant in path two violates the proposed scalar bound without that constraint.
* [Finite search refinement](onehump-cutoff.csv) separates increasing the angle basis from doubling the wave grid. [Direct propagation](onehump-propagate.csv) composes real rotations from the independent cosine increments. The full pairwise chord sum includes the limiting diagonal. Errors are below $5\times10^{-15}$ at both smooth test cutoffs. The [two other cutoffs mixed in intensity](onehump-mix.csv) lower both costs at weight .37. These deterministic checks carry no sampling interpretation.
* [Time series](onehump-profile.csv) shows what calibrated fast power meters would see for these **programmed** trials, after dividing by incident intensity. For single photons the same curves describe conditional probabilities given the time under flat illumination and ideal common detection. A reproducible asymmetry beyond calibrated errors would disqualify exact minimization only with the pin, flat input, budget and loss model independently established. No laboratory claim or new quantum prediction is made.
