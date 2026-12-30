# Exhaustive modes, independent wave propagation and proposed readout

[Reader](twogroups.md) · [Proof](twogroups-proof.md) · [Literature and protocol](twogroups-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twogroups.py
OPENBLAS_NUM_THREADS=1 python3 -B twogroups_plot.py
~~~

[Code](twogroups.py) · [Plot](twogroups_plot.py) · [59 rows](twogroups-data.csv)

The first rows give minima of the measured port over all unwanted individual harmonics for each dial and arm count. Each is checked by evaluating the polynomial at every pair of shifts and every partition. The remaining rows propagate whole complex vectors at every starting point. Four histories interfere at the reference port, and eight histories are combined by a Hadamard transform for the three-arm probes. An independent multidimensional FFT predicts both probabilities. Deterministic enumeration, tolerance $10^{-8}$, no random seed or continuous quadrature. Empty fields are inapplicable. The plotted analog bounds are analytic. The finite arrays test only the indicated grids.

* The binary example gives zero reference rate and unit wrong count. The four-setting example attains $Z=0.0625,q=1$.
* On 16 positions the sign defect gives $Z=0.0002389$, $q=0.0006104$, and fixed-start error 0.3125.
* At interaction parameter three on the six-position dial, about 85.46% of the Fourier weight lies outside the intended modes with zero count error. The implication works only in the stated direction.

## A single predeclared comparison

Use three four-position switches. For the port comparison, split a coherent control equally into four paths. Set the dials as specified in the [proof](twogroups-proof.md), put the indicated signs and phases in the reference paths and project back on the equal combination. Keep all trials. For the held-out measurement, multiplex the same preparations on the eight binary histories and retain every joint output. Normalize intensity to all incident power for an ideal wave network. With independent single-excitation launches and trusted probes these are trial probabilities. Ordinary unitary theory gives the same result. A missing record cannot establish success.

For 10,000 independent port trials with zero events, the one-sided upper probability $1-0.005^{1/10000}$ gives a cap of 0.00848 on the wrong-count rate. In 10,000 fresh control trials subtract $\sqrt{\log(200)/20000}=0.01628$ from the observed wrong fraction. Reject compatibility if this exceeds the computed cap, giving at most 1% family error before calibration. Use an exact binomial upper limit for nonzero port counts. Include missing port trials as possible events and missing final trials as possible successes. Check coherent branch phases, context independence of preparation, losses and uniform randomization against independent controls. Widen both limits for systematic errors and budget additional coverage. Repeating across several dials requires advance multiplicity adjustment. This is a design calculation, without observed trials.

The [earlier pooled receiver test](randomgroups.md) priced physical storage under separate assumptions. Here the port tests the setting dependence of the coherent output. Neither the number of photons nor a delivered energy follows from the mathematics alone.
