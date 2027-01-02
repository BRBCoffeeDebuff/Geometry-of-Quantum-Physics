# Testing the asymmetric scores

[Reader](darkweight.md) · [Proof](darkweight-proof.md) · [Literature and protocol](darkweight-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B darkweight.py
OPENBLAS_NUM_THREADS=1 python3 -B darkweight_plot.py
~~~

[Code](darkweight.py) · [Mixer](splitbit.py) · [Plot](darkweight_plot.py) · [491 rows](darkweight-data.csv)

Compute each compressed click effect from an exponential of the optical rotation generator and detector probabilities. Compare generalized eigenvalues to the analytic sector bounds with absolute tolerance $10^{-8}$ across nine efficiencies from 0.0001 through unity and 28 occupation sectors up to 120. Test 144 arbitrary isometries and 72 sharp examples using explicit output probabilities. The earlier zero-fidelity examples now give nonpositive bounds, including the case at 50% where the marginal score gives $-0.1848$. Nine controls drop the protected bypass constraint. Nine independent simulations draw one million outcomes for ideal transmission at the different efficiencies. Seed 55608.

Rows report both marginals and the coincidence rate. Whole uses the at-least-one statistic. Extra is the maximal generalized ratio for sector rows, the ordinary difference on channel rows and the one-sided sampling allowance on trial rows. Values above one are allowed for noisy estimates or invalid controls, never for the true bound within its assumptions.

## Single prospective comparison

Preselect the marginal score at efficiency 0.50. The ideal quantum prediction is bright with probability 0.50 and otherwise silence. The [coherent comparator](splitbit-check.md) has bright fraction $1-e^{-0.5}$ and otherwise silence. In either case the ideal dark and coincidence rates vanish. Prepare independent split photons with fixed relative phase, stable time bins and an isolated reference. On every launch write down both bits. A missed record cannot be silently deleted. Use independent calibrations for unequal detection probability, spurious counts, mode mismatch, source contamination, gate timing and detector recovery.

For the worked population rates $B=0.495,D=0.002$, the score is 0.97083. At $10^6$ trials the one-sided sampling allowance at error 0.005 is

$$
\frac{1+\lambda}{\eta}\sqrt{\frac{\log(200)}{2\cdot10^6}}<0.01886
$$

by the range of the signed score. If the measurements have those sample means and an additional simultaneous bias bound 0.01 on the normalized score including efficiency uncertainty at error 0.005, the resulting lower limit exceeds 0.94. Reject fidelity at most 0.90 only when the corrected limit exceeds 0.90. For uncertain efficiency take the worst calibration endpoint or optimize over the joint region. The other witness is exploratory.

This sample bound scales as the inverse squared efficiency for fixed precision. It is conservative. A positive mathematical gap at low efficiency gives no automatic experimental sensitivity. Equal independent dark probability $\delta$ per detector changes each marginal $X$ to $\delta+(1-\delta)X$. Independent calibration must also bound asymmetry. The location of the stored information and the mechanism of irreversible measurement remain open.
