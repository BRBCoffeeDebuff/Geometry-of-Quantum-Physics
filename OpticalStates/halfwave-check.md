# Harmonic truncation and the reference control

[Reader](halfwave.md) · [Proof](halfwave-proof.md) · [Literature and protocol](halfwave-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B halfwave.py
OPENBLAS_NUM_THREADS=1 python3 -B halfwave_plot.py
~~~

[Truncations](halfwave-data.csv) · [Fourier integrals](halfwave-coeff.csv) · [Dial profiles](halfwave-angle.csv)

Direct quadrature of the positive arch through order 256 agrees with the analytic coefficients to below $1.5\times10^{-15}$. At each cutoff a normalized quadratic form integrates the amplitudes over the wrong semicircle. An independent Gauss–Legendre computation evaluates the actual phase probability. The two answers agree within $10^{-9}$. The finite first moment is checked against the telescoping partial sum. The second moment converges more slowly.

At order 2 the wrong-half probability is .002337. At order 256 it is $3.98\times10^{-9}$ with mean absolute order .702639. Removing negative orders and renormalizing at 256 leaves .10580 error for this particular rule. This is a control, not a general lower bound on one-sided approximate success. Retaining only cross terms with the same total count gives .5 error for every cutoff.

The assumed detector is the full Fourier measurement, including coherence across sectors. These ideal calculations price neither the outside oscillator nor the continuous accuracy of the record. Sending the reference with the pulse and averaging its absolute phase is an independent physical comparison. The exact continuum result requires all angular orders and a continuous reading. No finite set of sampled phases is a proof.
