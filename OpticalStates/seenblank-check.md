# Vacuum and four phase settings with inaccessible modes

[Reader](seenblank.md) · [Proof](seenblank-proof.md) · [Literature and protocol](seenblank-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B seenblank.py
OPENBLAS_NUM_THREADS=1 python3 -B seenblank_plot.py
~~~

[Code](seenblank.py) · [Figure](seenblank_plot.py) · [390 rows](seenblank-data.csv)

## Reproduction

Seed 55604, deterministic agreement tolerance $10^{-8}$. Columns give the observed mode count, the two absolute totals, overlap $K$, signed area $c$, direct blank result, vector bound and magnitude-only bound. No Monte Carlo error bars are inferred from the generated devices.

* The first 269 cases construct ordinary Gaussian devices. Real Schur blocks implement auxiliary vacuum inputs. The direct result sums squared creation coefficients. Singular values independently give the fixed-vector bound. Check pure loss, gain, single-quadrature stretch, a missing response, disjoint outputs, partial exchange, two scans and 100 held-out magnitude lists in one through five modes.
* The next 120 cases use independent random isometries to two bosonic modes plus an unobserved register of size three, including outputs biased towards vacuum. Apply the four input states directly. Compute the four quadrature means and the vacuum output photon number by number probabilities. Initial support ends at three photons per mode. Padding to local dimensions five and eight checks that applying a quadrature and taking its squared norm does not drop the top transition. The last case transmits part of the one-photon amplitude to a hidden register with a dark visible blank.
* A fixed 75/25 exchange gives a floor tending to zero as the collected response tends to zero. Inserting normalized profiles into the complete-output formula would instead keep $0.1547$. With $A=B=0.5$ the attainable answer is $0.04340236$. A different test with disjoint unit responses gives $(\sqrt5-1)/2$. Both are possible with unused outputs.

## Preselected measurement

Randomize the four vacuum and single-photon superpositions and a vacuum blank. Use a phase reference locked to the preparation to measure both field quadratures on repeated launches. Estimate differences of unconditional means, including unsuccessful records. On independent vacuum launches measure the total photon mean at the same collection plane by calibrated energy or quadrature second moments, including the subtraction of the two known vacuum variances per mode. Detection loss before that plane can be part of the channel if identical for all measurements. Correct or bound different downstream efficiencies, reference offsets, gain, vacuum calibration, drift and electronic noise. Confirm the source with independent state characterization. Phase-dependent preparation loss, population above one photon or a reference that leaks the setting to the device invalidate the simple four-state model unless their effects are bounded.

For the partial exchange preselect the four squared strengths $(0.375,0.125)$ and $(0.125,0.375)$ with simultaneous absolute uncertainty at most $0.001$ each. Use $M\ge0.498$, $AB\ge0.498^2$, $K\le2\sqrt{0.376\cdot0.126}<1$. These give a conservative floor of $0.04063$ photons per use. Target an absolute blank uncertainty of 0.01. Reject the fixed quantum channel with calibrated preparations if the simultaneous upper bound on the visible blank falls below the conservative floor. Use at least 99% joint coverage including all calibration errors for this one comparison. Use actual certified intervals if the central values differ. Establish finite variance or tail bounds for the selected estimators independently. Saturation cannot be handled by omitting bright trials.

A Gaussian implementation permits an easier comparison using differences of opposite coherent displacements, calibrated to the same input quadrature differences. That inference requires linearity of first moments. For a general channel the four specified superpositions are essential to the finite argument here. A violation first calls for tests of preparation, phase reference, channel stability, optical collection and quadrature units. This is a prediction of conventional quantum mechanics.
