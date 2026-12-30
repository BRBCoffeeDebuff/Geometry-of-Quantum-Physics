# Separate propagation, entropy and decision checks

[Reader](clocklaw.md) · [Proof](clocklaw-proof.md) · [Literature and protocol](clocklaw-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clocklaw.py
OPENBLAS_NUM_THREADS=1 python3 -B clocklaw_plot.py
~~~

[Binary integrals](clocklaw-data.csv) use the periodic sum of the Cauchy kernel, direct two-component imaginary-time evolution and a unitary mixer. Unit visibility gives equality within $4\times10^{-15}$ in the finite-height checks. Classical random flips give slack. Zero visibility reproduces a constant law, also the analytic eigenstate result. An added frequency of two changes the log budget by $4\tau$ without changing the probabilities. The thin integral was tested in twice the units of (2), yielding 0.99999999999949.

[Continuous spectrum](clocklaw-continuum.csv) uses numerical Fourier integrals on the half-line, independent density quadrature for the divergence, then a Cauchy average and a direct thin integral. The largest pointwise discrepancy was below $5\times10^{-15}$. The thin column and cap are again twice (2). Absolute acceptance tolerance $10^{-8}$, integration targets $3\times10^{-12}$ absolute and $2\times10^{-11}$ relative. No seed or sampling.

[Delayed decisions](clocklaw-pair.csv) propagate the two candidate durations separately. The early column is the orthogonal-pair prediction. The program column illustrates one output of an externally switched source with dark intervals. Exact reversed-order failure and the eigenstate are analytic controls. Continuous midpoint decisions were integrated directly. These are deterministic checks of the formulas, with no detector data. A finite laboratory test needs an energy cap and a specified distribution of questions.
