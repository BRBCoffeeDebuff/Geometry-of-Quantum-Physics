# Checking real planes and hidden rates

[Reader](signeddisk.md) · [Proof](signeddisk-proof.md) · [Literature and protocol](signeddisk-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B signeddisk.py
OPENBLAS_NUM_THREADS=1 python3 -B signeddisk_plot.py
~~~

[Simulation](signeddisk.py) · [Figure](signeddisk_plot.py) · [73 rows](signeddisk-data.csv)

Use real sine and cosine pairs in a changing orthogonal frame (seed 55519). Compute the cost by a one-dimensional FFT of the actual real loops with more than twice their maximum frequency, and compare with direct expectation over discrete velocities. Enumerate all sign directions for the symmetric null, evaluate opposite points on the curves and transform eight simultaneous probe histories independently. Compare with exact predictions through $10^{-8}$. The chosen finite trigonometric functions are resolved by construction. No interpolation for unknown curves or Monte Carlo inference is intended.

The two-coordinate wave gives price 1.5 at half participation, one at full participation, with two minuses certain for either scheme. A constant is cheaper than both and gives no minus. A 1% component at order 1024 gives price 11.23 at just 0.25% port rate. The two orientations give 60/30/10 at both settings of the handedness. Their quarter-turns send an equal two-plane input to points separated by $\sqrt2$. The real reference projection test changes from one to zero.

## Possible optical comparison

Use a reproducibly phase-referenced vector source. Pick $x,t,\sigma$ independently. Four equal coherent histories give the reference port in the [proof](signeddisk-proof.md) by recombining two opposite shifts with two copies of the original, each multiplied by $-\cos t$. Use a lossless splitter to route the remaining amplitude to a monitored output. Compare to all input power. Measure the vector mean separately by coherent averaging before using the centered minimum. To price the surface by spectral analysis calibrate bandwidth and tail power times frequency, or report a lower bound only.

The two-angle sum gives $Z=5/16$. On 20 independent ideal single-excitation trials, a dark port throughout has probability $(11/16)^{20}<0.0006$ under this alternative. For a separate general comparison the same $16Z$ rule and predeclared two-sample design as in [55R](twogroups-check.md) apply with the new real control and continuous sampling. Add calibration, losses, visibility, angular errors and any multiplicity before making a claim. Electrical or optical wave powers can instead be compared using independent intensity uncertainties. Evidence against the model would challenge the shared controlled preparation or its ideal reading. A nonminimal response only rules out the variational premise when the tested set of admissible alternatives and the mean constraint are independently justified.
