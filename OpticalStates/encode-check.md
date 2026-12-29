# 39N · An instrument with two memories

[Reader](encode.md) · [Definitions](encode-proof.md) · [Proof of accuracy](encode-bounds.md)

## Program the temporal filters

Use a calibrated one-way electrical mode as in [39L](ending-check.md). Read the signed field, scaled so a unit constant field lasting one interval has energy one. The accepted past has zero integral and energy at most one. A zero-mean past may still have a large instantaneous field. The subsequent unit window is available for a zero-mean return. Fix energy price one eighth of a window in physical units. Read the spectra of the full wave and the energy of the return separately. Verify both signed areas and the support using an independent gate and calibrated source. Use the same low- and high-frequency controls as in 39L. A spurious DC term invalidates the unrestricted action comparison.

Use the $n=512$ rows of [the rational arrays](encode-rational.csv). Divide all entries by $10^9$. Within past age bin $j$ of width $1/512$, multiply the input by $\sqrt{512}\,U_{ji}$ for reading $i$. Integrate across the whole past and keep the two resulting numbers. The **newest** samples are in bin zero, so acquire the past in descending index order. Play the future in ascending order, with field $\sqrt{512}\sum_i W_{ji}c_i$ in bin $j$ when the retained numbers are $c_i$. The [plot data](encode-pulse.csv) give the floating-point field shapes, including the square-root factor, before rounding the certified arrays.

This operation uses two changing real coordinates at the cut, fixed filters, a clock, a powered emitter with two fixed response templates and a reset. It is a prescription for a classical processor. It does not represent a unitary absorber or an autonomous law for selecting one click.

## Nonideal readings

The [proof](encode-bounds.md) gives an ideal excess below 0.000031. If each stored coordinate has absolute error at most 0.01, the output error is below $\sqrt2(0.01)/5$ in $L^2$, since $\|W\|_F<1/5$. Also $\|H\|\le\sqrt{7/2}/\pi<1$ by direct integration of the squared self kernel. Hence
$$
\sqrt{\text{excess}}<\sqrt{0.000031}+\sqrt{1+1/8}\sqrt2(0.01)/5
<0.00857 .
$$
This leaves more than 0.0014 of margin in the $A$ norm for additional waveform error before the squared tolerance 0.0001 is reached. Include jitter, calibration, saturation, gain drift and settling. Require independent evidence for the input domain. The guarantee is worst case and deterministic. It does not quantify the cost of verifying arbitrarily fine waveform structure.

For an analogue check use independent unit combinations in the two-column $n=32$ input plane, normalized in field norm, and the held-out negative signs. Compare to the predicted minimum using calibrated synthesis and the measured signed traces. A feasible alternative with cost below the controller's by more than 0.0001 plus measurement uncertainty refutes the performance guarantee **for that implementation**. A finite set of successes cannot verify the universal statement. If a power or bandwidth restriction prevents producing those histories, report a restricted test. To test inversion use [the degree-ten pair](encode-proof.md) and record the whole return. A zero reading can be consistent with either sign at field resolution 0.00000458. This ambiguity concerns the specified worst-case error model.

## Independent checks and failures

* Run [encode.py](encode.py) and [encode_plot.py](encode_plot.py) as in [Replay](README.md#replay). Run [encode_cert.py](encode_cert.py) on its own to check the rational arrays without the numerical optimizer. Deterministic. The two operator blocks use integrated log kernels. An initial sign error in the within-interval second difference produced a negative eigenvalue and the square-root test failed. The corrected diagonal has positive self cost. Opposite intervals use the sum of the two ages. The final script checks positivity before accepting the spectrum.
* [Spectral controls](encode-check.csv) compare projected diagonalization with a direct saddle-point solve imposing zero integral by a multiplier, then compute the matrix of attainable gains. The squared singular values and first four responses agree within $10^{-8}$ through 128 cells. [Grid refinement](encode-grid.csv) covers 16 to 512 cells and three energy prices. The primary [spectrum](encode-data.csv) at 512 cells gives worst excess 0.009257 for no memory, 0.0002260 for one reading, 0.00001161 for two and about $6.1\times10^{-8}$ for four on that grid. Discarding the second singular direction fails the target. The separate [continuum check](encode-proof.csv) proves one reading insufficient even with arbitrary continuous nonlinear encoding. The other prices and [precision scan](encode-noise.csv) are diagnostics only.
* [Hidden input data](encode-hidden.csv) integrate the input analytically against the return bins in the return coordinate and by 96-point Gauss quadrature in past age. At degree ten the 512-cell computed response norm is about $4.92\times10^{-10}$. The rigorous upper bound in the proof is deliberately looser and does not depend on resolving a small singular value. No estimate of a physical detector noise floor was measured.

**Decision.** Exact encoding and accurate recovery diverge here. A small set of readings suffices to act almost optimally, but each real reading can carry unlimited information in principle. Count distinguishable settings before assigning any finite information capacity to this boundary.
