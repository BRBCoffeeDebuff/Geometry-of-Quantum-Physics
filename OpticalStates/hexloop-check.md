# Timing, winding and background controls

[Reader](hexloop.md) · [Proof](hexloop-proof.md) · [Literature and protocol](hexloop-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B hexloop.py
OPENBLAS_NUM_THREADS=1 python3 -B hexloop_plot.py
~~~

[Traversal tests](hexloop-data.csv) · [Contamination scan](hexloop-noise.csv) · [Measured loop](hexloop-path.csv)

For each grid the code constructs the first probability vector, reads its opposite by shifting the recorded samples by half a turn and measures winding from consecutive phase increments of their difference. Error uses the actual overlap of the probability vectors. Projective speed uses derivatives and independently approximates length increments by spherical chords. For exact segmented cases the squared speed matches $9w^2/8$ within $10^{-8}$ for windings 1, −1 and 3. The chord estimate remains low at corners, giving 1.12490625 on 36,000 points at winding one. Even traversal twice produces identical antipodal laws, so error is .5 and measured winding undefined.

Change the timing to $t+.3\sin(2t)$, which preserves the swap. The derivative $1+.6\cos(2t)$ gives the same total length but raises the mean squared speed to 1.3275. At 10% uniform contamination the error is .05, winding remains one and the speed cost falls to .690637. The 101-level noise scan checks the derivative average against independent arc integration within $10^{-8}$. The endpoints 0 and 1 separate exact exclusion from vanishing contrast.

The simulation knows the probabilities. A physical test would have to bound small nonzero probabilities with finite samples. Winding alone does not certify a dark port. No assumptions about quantized light or a photon reference enter the construction.
