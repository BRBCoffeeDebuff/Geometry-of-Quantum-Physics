# Aligning unrelated assignments

[Reader](phasecompletion.md) · [Proof](phasecompletion-proof.md) · [Registration](phasecompletion-protocol.md)

From OpticalStates using the [pinned versions](README.md#replay)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B phasecompletion.py
OPENBLAS_NUM_THREADS=1 python3 -B phasecompletion_plot.py
~~~

[Rotation errors](phasecompletion-data.csv) · [Fourier norms](phasecompletion-harmonics.csv)

Twenty random complex isometries, seed 5014, are mixed with a known positive background. The individual completions are then changed by invisible terms proportional to $\cos(2t)YYZ$ and $\sin(4t+0.41)XYY$. They remain positive by the norm bound and are no longer affine as full matrices. An exploratory third-harmonic term canceled in the sampled frame. The fourth harmonic deliberately leaves a nonzero hidden term after sampling.

The five-angle frame matches a direct 32-angle reference without the changes in all 27 observable Pauli coefficients at every tested rotation. Errors are below $10^{-9}$. A four-point frame fails for these examples. This shows aliasing of the naive quadrature. The three-site orbit has no higher harmonics to tolerance, while the four-site control has second Fourier norm 0.075. Two tables and a figure replayed byte for byte. The inference of complete positivity uses a prior theorem, independent of the numerical tests.
