# The boundary sum and the coefficient sum

[Reader](edgeclock.md) · [Proof](edgeclock-proof.md) · [Literature and protocol](edgeclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B edgeclock.py
OPENBLAS_NUM_THREADS=1 python3 -B edgeclock_plot.py
~~~

[Energy and convergence](edgeclock-data.csv) · [Two waves](edgeclock-angles.csv) · [Contrast](edgeclock-contrast.csv)

For 32 to 1024 boundary points, sum the two-point integral from brightness samples. Its removable diagonal has limit $4(p')^2/p$ for the positive smooth examples, before multiplying by $1/8$. Dropping it is a deliberately biased control. Independently reconstruct an analytic wave from the Fourier series of the log brightness and weigh its coefficients by harmonic number. Compare also to direct propagation of known wave coefficients. No seed. For 512 or more points the largest discrepancy between the boundary and outer estimates is below $4\times10^{-15}$, against an absolute $10^{-8}$ target. The missing diagonal still costs about 0.00534 on the held-out wave at 1024 points.

The hidden phase factor $(z-0.3)/(1-0.3z)$ raises 0.58942 to 1.61656 without changing brightness. An incoherent combination of two normalized patterns spends 0.80342 while the same sliding likelihood can be obtained for 0.51456. The flat shift spends three units for a minimum of zero. The contrast scan includes the point zero by direct coefficients. Zero arcs are excluded analytically.

These are quadrature tests of an exact identity. Empirical logs of empty bins are unreliable. Coarsening the output can only reduce the divergence in (1). A pointwise density fit between a finite set of times requires separate control.
