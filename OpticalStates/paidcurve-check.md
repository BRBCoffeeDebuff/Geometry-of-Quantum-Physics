# Sector calculations and a failed numerical shortcut

[Reader](paidcurve.md) · [Proof](paidcurve-proof.md) · [Literature and protocol](paidcurve-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B paidcurve.py
OPENBLAS_NUM_THREADS=1 python3 -B paidcurve_plot.py
~~~

[Fixed counts](paidcurve-data.csv) · [Moment disk](paidcurve-disk.csv) · [Mean budgets](paidcurve-budget.csv)

A complex Fourier basis gives a real symmetric matrix of semicircle integrals. Independently, integrate powers of $x=\cos\theta$ against the arcsine weight on each half. Cholesky reduction of the resulting even-polynomial generalized eigenproblem uses 65 decimal digits. The two methods agree to $10^{-9}$ absolute for counts 0–16. Double precision becomes misleading in relative terms. At 16 photons it returns a **negative** smallest eigenvalue near $-1.5\times10^{-17}$. The moment computation gives a positive value near $2.58\times10^{-24}$. These higher-count values are numerical, without a rigorous interval certificate.

At two photons a separate 128-node angular quadrature gives .002331431112 error. A disconnected decoder based on the sign of $\cos(3\theta)$ yields .1816901 even with its own optimized coefficients. Sampling 256 phases at each of 101 radii tests the maximization in the moment disk. The proof controls unsampled partitions.

A linear program across the tabulated sectors tests the adjacent-count interpolation at 101 budgets up to five, to $10^{-9}$. At 1.5 the attainable error is .02608664. A Poisson number distribution using the same optimized sectors gives about .12884. The plotted Poisson control assigns chance beyond count 16. This is one preparation strategy with that number law. It does not assume a coherent pulse can implement independently optimized states in each sector. No outcome is removed.
