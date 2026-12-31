# Finite Fourier readers and coarse phase binning

[Reader](clockbits.md) · [Proof](clockbits-proof.md) · [Literature and protocol](clockbits-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clockbits.py
OPENBLAS_NUM_THREADS=1 python3 -B clockbits_plot.py
~~~

[Two probe families](clockbits-data.csv) · [Finite Fourier measurements](clockbits-fourier.csv) · [High-energy rate bounds](clockbits-rates.csv)

For the first study use sine coefficients and normalized binomial coefficients of $(1+z)^n$. Both have mean $n/2$. Integrate the wrong arc length conditional on a phase displacement using piecewise Gauss–Legendre quadrature. Independently let $r_j=\sum_\ell c_{\ell+j}c_\ell$ and compute
$$
e=1-\frac1m\left(1+2\sum_{j=1}^n r_j\,\mathrm{sinc}(j/m)\mathrm{sinc}(j/k)\right).
$$
This is convolution with a uniform bin and the correct arc. Across the parameter scan discrepancies are below $2.2\times10^{-12}$ versus the absolute $10^{-8}$ target. Use the positive integrals for very small errors because the Fourier sum loses relative precision. At $m=2,B=128$ the two-record sine receiver has error 0.002999 and the three-record binomial one about $1.65\times10^{-11}$. Changing the probe matters. The same binomial family with two records has error 0.02243. These are examples, without finite-budget optimality claims. With one record the binary score stays at chance. Giving the true candidate label directly at zero energy would give zero error and contradict the required angle-independent preparation at zero energy.

The independent finite Fourier measurement uses analytic matrix entries for the penalty and integrates the resulting $n$ measurement probabilities between each change of the decoder. It reproduces the continuous-phase mean error within $10^{-8}$. At 256 records and penalty 3.7637 the mean is 0.4999942 and the error 0.10445485. The [51R certificate](clocktest-proof.md) and the finite-row identity also give a rigorous version using rounded coefficients. The certified excess over the lower bound is below 0.000021, or 0.0021 percentage points.

At three records for two choices, the exponential rate lies between 1.68357 and 4.99617 in the lower and upper limit sense. The unlimited value is $2\pi$. No rate is fitted to a log plot. No randomized trials were used.
