# Two complementary routes and their control lengths

[Reader](pairturn.md) · [Proof](pairturn-proof.md) · [Literature and protocol](pairturn-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pairturn.py
OPENBLAS_NUM_THREADS=1 python3 -B pairturn_plot.py
~~~

[Paths](pairturn-data.csv) · [Propagation](pairturn-checks.csv) · [Hamiltonians](pairturn-spectrum.csv) · [Plane searches](pairturn-search.csv) · [Program](pairturn.py)

The code lifts the input modes into the normalized occupation basis. Probe 250 random passive choices at each of 3, 4, 5, 8 and 12 modes, seed 5206. The best three-mode random angles were 0.96989 and 0.95560. The simplex grids of orders 30, 60 and 120 include the balanced plane and recover 0.9553166181 for each target. A ten-division grid misses both minima. The analytical compression argument covers all finite widths.

Explicit matrix exponentials implement the two endpoints and their intermediate stops. A DOP853 integration with maximum steps 1/4 to 1/32 and relative and absolute tolerances $10^{-8},10^{-10}$ agrees to within $3\times10^{-13}$ for both signs. Reversing the interaction or extending the pulse beyond the optimum fails the exact endpoint. The two spectra differ in multiplicities. The equal cost statement uses spectral width and concurrent control. There is no modeled work cost for maintaining the Hamiltonian.

**Measurement.** Recover the six spatial two-photon probabilities per phase with calibrated number resolution, keeping missed launches. A norm cap $h$ in inverse seconds on the extra angular generator gives a minimum duration $0.9553166/h$ for exact conversion. For finite precision use the worst-input bound with additional probe superpositions spanning the input space. A six-phase average alone does not measure the worst input. For a simple example at a separately certified length ceiling 0.70 the predicted minimum target probability cannot exceed 0.937. Nine probe states suffice to reconstruct a Hermitian three-by-three effect, using the three basis vectors and equal real and imaginary superpositions of each pair. The sample calculation below is independent of the energy monitor in 52C.

Use 500,000 independent trials per probe and a two-sided per-probability tolerance 0.003. By Hoeffding and a union bound over nine, simultaneous failure is at most $18\exp(-9)<0.0023$. Diagonals then err by at most 0.003 and real and imaginary parts of off-diagonals by at most 0.006. The operator error is below 0.020 by the maximum absolute row sum. Reserve a further 0.010 in operator norm for source and readout calibration and require the combined calibration including the length ceiling to fail with probability at most 0.025. Reject the short-control model if the reconstructed least eigenvalue exceeds 0.967. No postselection. This is a conditional precision design. Unknown generator strength, other interacting sectors and leakage at the source could all invalidate the premise. The ideal state rotation is a quantum control prediction.
