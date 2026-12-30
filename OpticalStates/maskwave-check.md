# Checks on the minimum and the signs

[Reader](maskwave.md) · [Proof](maskwave-proof.md) · [Literature and protocol](maskwave-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B maskwave.py
OPENBLAS_NUM_THREADS=1 python3 -B maskwave_plot.py
~~~

[Gain tests](maskwave-data.csv) · [Phase scan](maskwave-turns.csv)

In units with $F=0.74$, the disk integral from the radial and tangential gradients agrees with a Fourier calculation on 64 boundary samples and the closed formula to $10^{-9}$. The constant radial integrand after angular averaging makes midpoint quadrature exact here. The sweep uses 181 phases.

For eight gain pairs and 96 random configurations per pair, seed 5018, direct products of input effects and Bell projectors give the analytic sign rates within $10^{-9}$. The independent Bell mixture at a known label stays positive throughout the local square. At unit gains the affine zero-correlation extension has an eigenvalue $-0.1035534$ for a diagonal input. The two-diameter argument excludes every other affine extension. A gain of 1.001 makes even a local sign probability negative. The identities concern probabilities, with no finite sample claim.
