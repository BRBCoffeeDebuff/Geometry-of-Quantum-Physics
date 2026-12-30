# Testing time, orientation and hidden motion

[Reader](twotimes.md) · [Proof](twotimes-proof.md) · [Literature and protocol](twotimes-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twotimes.py
OPENBLAS_NUM_THREADS=1 python3 -B twotimes_plot.py
~~~

[Program](twotimes.py) · [Plot](twotimes_plot.py) · [96 cases](twotimes-data.csv)

Seed 55524. Reconstruct all path forms from squared real amplitudes of coordinate vectors and normalized pair sums. For every relative sign evaluate three angular powers on an extremizing vector for each port and compare with the spectral modulation. Check direct propagation by matrix exponential against an independent eigendecomposition of $-iK$ and the analytic formula for the four-path control. Tolerance $10^{-8}$. The code tests the estimate for all signs and reports a minimizer of the endpoint power amplitude, with residual and half-time error for that choice. The minimum generator commutator is reported separately. Abrupt jumps on the left plot reflect switching the fitted sign as the interval changes.

For the four-path reflected device, the endpoint amplitude at $\pi/2$ vanishes while the half-time amplitude is 0.5. One step before this on the displayed grid, the endpoint amplitude is 0.06526 and the intermediate one is 0.49893. For a different four-path perturbation of size $10^{-6}$ at interval 0.7 the held-out amplitude is $3.29\times10^{-7}$ with cap $1.09\times10^{-6}$. No sampling uncertainty is assigned to deterministic timing grids.

## Apparatus and decision

Use a lossless real signal network driven by one calibrated generator. Repeat the initial preparation for each readout. Measure the power fraction in all paths and determine the signed input angles and generator rate ceiling independently of the power fit. Verify the time composition law against separate increments. Unknown fast modes invalidate a small-interval inference. With dimension $d=2m$, simultaneous errors $\epsilon$ on the $d(d+1)/2$ power probes per path give Frobenius error at most $2d\epsilon$ per form, hence add $4d\sqrt m\,\epsilon$ to $D_J$ before checking the condition and the bound. This can be very conservative. Reject the model if a held-out lower modulation exceeds this cap after rate, loss and calibration allowances. Use independent amplitude uncertainty for the held-out three readings as in [55U](flatports-check.md).

A smaller experiment contrasts the specified reflected example against the **specified positive** common turn. Use its two fixed inputs halfway through the exchange. At 100 independent binary trials per input the two observed fractions have simultaneous error $\sqrt{\log(400)/200}<0.174$ each with at least 99% coverage. A difference above twice that allowance rejects equal powers, before systematic corrections. Keep all missing paths against the exclusion. A different proposed sign or additional time comparison needs separate coverage. This half-time contrast demonstrates ambiguity at the limiting interval. It is not a violation of the strict small-interval theorem.

Standard complex unitary evolution preserves the common phase. A more general real orthogonal model supplies the counterexample. The comparison concerns controlled wave dynamics. No evidence for a new photon law is obtained.
