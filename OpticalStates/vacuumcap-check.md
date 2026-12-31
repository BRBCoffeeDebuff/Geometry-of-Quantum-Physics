# Testing the extreme histogram

[Reader](vacuumcap.md) · [Proof](vacuumcap-proof.md) · [Literature and protocol](vacuumcap-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B vacuumcap.py
OPENBLAS_NUM_THREADS=1 python3 -B vacuumcap_plot.py
~~~

[Scan](vacuumcap-data.csv) · [Joint paths](vacuumcap-events.csv) · [Degenerate control](vacuumcap-extra.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic, no random draws.

For every $L=2,\ldots,64$, the circuit amplitudes obey energy selection and sector isometry. The residual Gram matrices are scalar to $10^{-10}$. The paired decoder gives Bell overlap one to $10^{-10}$, falling to one half after dephasing the source. The number histogram is unchanged by this dephasing. A separate linear program using only adjacent probability upper bounds, without optical vectors or a decoder, agrees on the maximum to $10^{-8}$, including held-out 5, 13 and 32. The variance matches to $10^{-9}$. The joint paths list probabilities after projection onto final total and residual energies for the two logical inputs weighted equally. No initial energy collapse is required. A constant one-photon transfer is feasible for the same initial law by the [sorted construction](quietqubit-proof.md). The last table gives the amplitudes breaking nondegeneracy.

### One prospective readout

Compare the specified coherent eight-level encoder with an ordinary deterministic single photon. Use 8,192 independent externally timed launches of an equal input mixture at the extreme setting. Jointly count both modes with a number-resolving detector. Keep empty trials, saturation flags and missed gates. Precalibrate timing, collection, number confusion, backgrounds, dead time and source mixture independently with known inputs through eight photons. Assume each of the two raw event rates for zero and eight has absolute bias bounded by 0.005, a stringent requirement including eight-photon losses. If unsupported, replace the predictions by calibrated forward response intervals before taking data.

Reject this ideal histogram if either rate differs from $7/16,1/16$ respectively by more than $0.005+\sqrt{\log(400)/(2\cdot8192)}<0.0242$. Two-sided Hoeffding bounds and a union bound give family error at most 1% conditional on the bias bounds. The deterministic single-photon comparator predicts both rates zero before imperfections. A failure rejects the specified realization, not the extremal theorem. Even agreement cannot establish recovery. Use a separate randomized set of trials for a phase-sensitive entangled-input check as in [54H](quietqubit-check.md). The source cutoffs, modes and numerical scans are controls, not additional statistical discoveries.
