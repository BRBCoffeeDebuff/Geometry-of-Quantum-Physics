# Numerical recipes and independent launches

[Reader](tworules.md) · [Proof](tworules-proof.md) · [Literature and protocol](tworules-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B tworules.py
OPENBLAS_NUM_THREADS=1 python3 -B tworules_plot.py
~~~

[129 test rows](tworules-data.csv) · [35 recipe rows](tworules-library.csv) · [Code](tworules.py) · [Plot](tworules_plot.py) · [Screen](tworules-protocol.md)

Run in OpticalStates as shown above. Branch numbers and label indices start at zero. Choose a branch once with the indicated weight, which is repeated for its four vectors in a rank branch. A binary branch gives label i for a positive dot product with the listed axis and j otherwise. A rank branch uses vector numbers as output labels, choosing by two highest projections and a fresh coin. Ties have zero probability. A fixed branch returns i. Use full-precision code to avoid rounding stored probabilities.

Each table has one row per label comprising an intercept and three slopes. The target rows store these in value, reference, extra and se. A linear program combines fixed answers, binary tests along pair differences and, for four labels, the ranked input axes as a candidate configuration. In the four-label branch the exact slope of label $i$ is a sum over $j\ne i$ of the unit vector from mark $j$ to mark $i$ times the internal dihedral angle at that edge divided by $4\pi$, by the [uniform-weight derivative](fourforces-check.md). Here marks form nonsingular tetrahedra.

All four initial pools worked at visibility $\sqrt3/2$. They used 3, 5, 10 and 8 active branches respectively with maximum coefficient residual below $10^{-7}$. Larger tests expand the pools to 3,054 or 7,123 candidate recipes. Fits rows contain success flags for binary only, both kinds and full visibility respectively. Binary-only pools failed on the three four-output examples. All full-visibility pools failed. These are finite searches. The [trine](sixtrine-proof.md) and [tetrahedron](fourcorners-proof.md) have independent impossibility proofs for the perfect target.

Seed 55714. For each analyzer generate six fresh random pure inputs and 120,000 independent directions per input. Rank the actual projections or ask the binary questions directly. No predicted rates drive these draws. All 90 measured fractions in simulation fall within six binomial standard errors plus five counts of their targets. Reusing the same launch for the label frequencies correlates their errors. Any successful recipe has zero theoretical difference from the noisy quantum table for this experiment. The comparison with an ideal apparatus uses the independent launch and calibration criteria of [57I](sixtrine-check.md).
