# Joint-state and detector checks

[Reader](gateclock.md) · [Proof](gateclock-proof.md) · [Literature and protocol](gateclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B gateclock.py
OPENBLAS_NUM_THREADS=1 python3 -B gateclock_plot.py
~~~

Requires [the 53M trial](onehump-trial.csv). The selected coefficients omit .00155223 of the initial norm squared before rounding. [Exact integer amplitudes and provenance](gateclock-target.csv). The 53N optimality interval is a useful scale only. The two-level value .3046075 is inside that broad interval even though it cannot reach the new target. For the common coupling, four levels first reach that interval and five first reach the target within the .01291 absolute error scale of 53N. No optimizer conclusion transfers to this new waveform.

[Data](gateclock-data.csv) report full illumination as the denominator. Each shift experiment builds an optical and driver amplitude tensor. The variable-coupling construction verifies energy labels, basis orthogonality, the partial trace and all bin masses. Comparing a discrete 64-phase propagation to matrix moments is exact quadrature up to rounding for these finite polynomials. Errors are asserted below $10^{-10}$. The sharp two-level comparison uses the integer amplitudes, squared weight products as fractions and upward integer square roots. The three-level mixture coefficient test uses exact squares. Without adjacent drive coherence the first reading falls to $P/2$ even if the drive carries large mean energy.

### A targeted challenge

Hold the nine-tone distribution fixed, validate it with independent frequency sorting on fresh pulses, and send the rest to **one** prechosen second gate with a shared external timing reference. Compare the explicit three-level construction (.24363) with the target (.27659). Use threshold .2601 and absolute total bias at most .004 including timing jitter, backgrounds, losses, finite resolution, source impurities and uncertainty of the prepared target. At 16,000 independent bounded trials per tested preparation the worst one-sided error per hypothesis is below .008 by Hoeffding, using separation from the threshold at least .0124 after bias. In the single-photon version record nonacceptance and no detection as zero and retain every trial. Check for recovery correlations separately. The first gate is a preparation check in this comparison, with no second significance claim. This test separates the two examples. Attributing a clock width to an unknown device would also require bounding all accessible references and alternative couplings. A random phase distribution already gives the shift-coupled records in ordinary wave theory.
