# Independent rotations, angular sampling and a return experiment

[Reader](orbitreturn.md) · [Proof](orbitreturn-proof.md) · [Literature and protocol](orbitreturn-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B orbitreturn.py
OPENBLAS_NUM_THREADS=1 python3 -B orbitreturn_plot.py
~~~

[Envelopes](orbitreturn-data.csv) · [Matrix checks](orbitreturn-checks.csv) · [Conjugate powers](orbitreturn-conjugate.csv) · [Sample rule](orbitreturn-power.csv)

The [script](orbitreturn.py) directly exponentiates angular momentum rotations and compares their diagonal element with $t^{n/2}P_k^{(0,n)}(2t-1)$ for transmission $t$, the standard Jacobi form of the rotation matrix. It constructs every signed output probability as well. The largest amplitude error was below $1.1\times10^{-13}$. At 24 Gauss nodes all integrated values match the analytic formulas to $9\times10^{-15}$ or better, including order five and twelve spins. No sampling or random seed is used.

One node gave 0.000338 for the order-two twelve-spin return instead of 0.008780. For the [52K](weakline-proof.md) single conjugate term the true return is $1/(3+2k)$, whereas a mixer stuck in identity returns one. A 1% chance of remaining stuck can overwhelm a tiny return. A finite grid need not approximate the Haar average uniformly over arbitrary bandwidths. Draw the actual transmission from a calibrated continuous law. Total variation of its distribution controls bias for this bounded response, whereas an angle displacement alone gives no such argument. A discrete design would need a separate proof.

### One proposed experiment

Measure the entire initial ray after a fresh random mixer on each launch, for fixed $n=2$. A verified inverse preparation and test of its unique blank is one possible implementation. A projector accepting any state with the two initial diagonal orders has Haar mean $\sum_k p_k/(3+2k)$ in two modes and obeys a different bound. For example the 90/10 mixture of spins one and two gives 0.32 under the count projector and 0.272 under the full-ray test. A classical mixture prepared with an accessible label and verified conditionally can also give 0.32. The purity and readout premises are essential.

Independently establish combined expectation error at most 0.005 for the pure-state model, including transmission distribution, drift, ancillary modes, initial weight and blank calibration, verifier response and dark events, with failure probability at most 0.025. Keep misses as failed returns. Against $\delta\ge0.10$ the measured return is at most 0.277. In **2,500 independent launches** reject at **738 or more returns**. The binomial size before calibration is 0.022676 or less. Power at $1/3-0.005$ exceeds 0.9998. These are design values, contingent on a demanding independent calibration. Other contamination fractions and sizes in the table are sensitivities only. This distinguishes representations of the mixer under trusted assumptions. It is not a test of quantum theory as a whole.
