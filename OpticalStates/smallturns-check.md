# Comparing separate control runs without a frequency cutoff

[Reader](smallturns.md) · [Proof](smallturns-proof.md) · [Literature and protocol](smallturns-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B smallturns.py
OPENBLAS_NUM_THREADS=1 python3 -B smallturns_plot.py
~~~

[77 rows](smallturns-data.csv) · [Code](smallturns.py) · [Figure](smallturns_plot.py)

The operational computation rotates the signal basis with a complex Fourier matrix, exponentiates the generator for each coherent branch and calculates the control outcome amplitudes. Compare to the simultaneous spectral formulas for the two short tests and the full record. Include unit and sevenfold rates, a blank, three simultaneous turns, 41 gain drifts, 19 false dark-exit successes, 12 random seven-atom real spectra, and the all-or-none example. Check all nine phase patterns for the ideal and aliased cases. Stress the pointwise inequality with another 100,000 real triples at four scales. NumPy seed 55515, absolute tolerance $10^{-8}$ on finite claims. No sampled point is an experimental trial.

## A held-out count test

Use known commuting controls with coherent inverse access and a reference. Use **the same elementary gate** on each repetition to remove any need to extrapolate a fitted continuous-frequency law. The lossless seven-way test depends on relative phases. A branch-dependent scalar offset is physically observable there. Independently bound failure to repeat, phase drift, mode mismatch, readout errors, cross-talk and missing launches. If separate analog angles are substituted, an arbitrarily high hidden frequency can amplify a small angular error. In that case a uniform implementation error needs independent justification.

For an ideal single-arm response the two short-event probabilities are zero. In 60,000 independent trials of each type with no events, separate one-sided upper limits at tail $1/300$ are each $1-(1/300)^{1/60000}$. The full count bound is then 0.048956 rounded up. In 2,000 independent full trials the one-sided Hoeffding allowance at the same tail is 0.037762. At least 174 confirmed wrong counts rejects the three-way relation at family error at most 1% before systematic allowances. Treat missing short records as possible events and missing long records as possible successes. Additional hypotheses need a new allocation. The large coefficients amplify systematic errors, especially reference leakage at the nominally dark output. The count relation tests this apparatus model, without assigning joule seconds to any mark.
