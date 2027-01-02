# Tests of the harmonic and measurement conditions

[Reader](onlyclock.md) · [Proof](onlyclock-proof.md) · [Literature and protocol](onlyclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onlyclock.py
OPENBLAS_NUM_THREADS=1 python3 -B onlyclock_plot.py
~~~

[Eigenvectors and refinement](onlyclock-data.csv) · [Coefficient tails](onlyclock-tail.csv) · [Receiver controls](onlyclock-controls.csv)

Diagonalize the real symmetric positive-order operator in 128 through 1024 components. Check the two-edge formula on orders from a quarter to half the truncation. For $m=2,t=3.7637$ the maximum absolute difference in the scaled coefficient decreases from 0.06853 to 0.01292. This slow approach is a check of the sign and prefactor. No finite check establishes an infinite difference set. Through lag 50 each sampled eigenvector has at least one nonzero product for every lag.

A deliberate readout bias multiplies uniform angle measure by $1+0.6\cos(h\phi)$. Direct uniform quadrature over 1024 nodes gives Gram defects of 0.3 at differences $h$ and zero elsewhere within $10^{-8}$ for the 256-order controls. For an even-only basis this perturbation is invisible at odd $h$, so the same angle law cannot be inferred from orthogonality on that restricted basis. An optimum has no such missing differences.

A matched change of phases of the source and measurement basis preserves all intensities. An unmatched analytic inner factor $(z-0.4)/(1-0.4z)$ preserves the intensities too, but adds positive energy, about 1.517 units in the binary example at $t=3.7637$. All tests are deterministic. These checks are separate from the exact equality proof. Finite precision does not turn its conclusion into a certification of the oscillator hardware.
