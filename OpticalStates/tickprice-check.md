# 59U · Spectral and direct checks

[Reader](tickprice.md) · [Proof](tickprice-proof.md) · [Literature and protocol](tickprice-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B tickprice.py
OPENBLAS_NUM_THREADS=1 python3 -B tickprice_plot.py
~~~

[78 costs](tickprice-data.csv) · [60 independent comparisons](tickprice-checks.csv) · [Code](tickprice.py) · [Plot](tickprice_plot.py)

In units $L=1$ solve for all the eigenangles by monotone bisection of the boundary phase. The table names the all-orders optimum phase “free” and zero phase “fixed”. Both finite costs are exact optima at the specified phase up to numerical error. The leading and ratio columns use the common leading scale and the same-phase infinite cost respectively. For 4, 9, 16, 32 and 64 ticks independently build the shift unitary, diagonalize it and propagate every age probability from the ready vector. Test four phases and three rates, then the zero-rate identity on the ready vector separately. The column after measures return beyond the specified horizon. Integrate the full-circle Poisson density directly as another control.

Maximum unitary or age-law residual below $3.3\times10^{-15}$, direct versus root cost difference below $4.1\times10^{-14}$ in angle units, quadrature error below $2.01\times10^{-13}$ and selected moment residual on the extended grid below $4.58\times10^{-12}$. Deterministic double precision.

For rate one, sixteen ticks and phase $\arccos r$, the finite cost is about 6.10242 in angular frequency units. With 16,384 ticks it is 252.91 versus the leading 256. These are calculations, not instrument readings. The exact moment premise requires phase-sensitive verification. Use a reference arm and coherent control of the evolution to estimate real and imaginary return amplitudes on separate trials, counting every ancilla outcome. A single probability histogram cannot establish those moments.

For a finite noisy comparison fix the phase and $N$ before taking data. Expand the proof's minorant as $T=c_0+2\operatorname{Re}\sum_{k=1}^N c_k e^{-ikx}$. With independent signs for each quadrature and $n$ trials each, all estimates have error at most $\delta=\sqrt{2\log(4N/\alpha)/n}$ simultaneously except with probability $\alpha$. Subtract $2\sqrt2\delta\sum|c_k|$ plus the calibrated systematic allowance from the inferred angle bound. Reject a specified generator budget only if the result exceeds an independent upper limit on $h\langle G\rangle$ with its own confidence allocation. With $N=16$ and $\alpha=0.025$, $\delta=0.01$ requires at least 156,956 signs per quadrature after rounding up conservatively. A common phase drift or reference that supplies part of the unknown evolution invalidates the comparison.
