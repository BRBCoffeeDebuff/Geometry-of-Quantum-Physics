# Separate number counting and coherent recovery

[Reader](silentletter.md) · [Proof](silentletter-proof.md) · [Literature and protocol](silentletter-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B silentletter.py
OPENBLAS_NUM_THREADS=1 python3 -B silentletter_plot.py
~~~

[Emission and Bell results](silentletter-data.csv) · [Random geometric checks](silentletter-geometry.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. NumPy seed 54010.

For $d=2,\ldots,7$ build the complex shifted Fourier rows of an entire Bell basis. Determine the two weights from the sector projections. Complete and check unitaries on each occupied transfer subspace, using separate input and output bases. Unused energy-matched directions may be completed arbitrarily. Propagate half of an entangled pair. The reference and residual store are a product and the decoder restores the pair at every dimension to $10^{-9}$. The source conditioned on vacuum also restores the pair. The last two checks are incompatible experiments. With the number coherences removed the same decoder reduces to

$$
\rho\mapsto(1-2/d^2)\rho+(2/d^2)I/d .
$$

This follows by removing the cross terms of $\rho\otimes I/d$ against the Bell projector and tracing out the auxiliary coordinate. Its Bell overlap is $1-2/d^2+2/d^4$, giving 0.625 for the qubit. The computation agrees within $10^{-9}$. This is for the specified inverse. It does not optimize the decoder after damage.

Separately, 14,848 random projection tests use arbitrary complex vacuum rows, unequal store weights, reduced and enlarged ranks, and zero or three additional directions. Direct eigenvalues and singular values satisfy the inequalities to $10^{-8}$. Rank below $d$ always leaves a direction with zero vacuum probability to numerical precision. These are checks on the geometry, not 14,848 physical encoders.

### A possible qubit test

With a trusted entangled input, independently time every trial. Compare the specified three-mode encoder with and without randomized number dephasing before the same phase-locked inverse. A random sign on the one-photon sector suffices here. Predeclare one difference of recovered Bell success rates, predicted 0.375. Count loss, missed gates and failed inversions as failures. Use separate trials for number diagnostics (vacuum 0.25, one photon 0.75) and to calibrate mode leakage, dephaser loss, phase wander, multiphoton inputs and the Bell analyzer. A deterministic one-photon encoding has zero ideal difference. Conventional quantum optics predicts the same change as the model.

With 2,048 independent trials per arm and externally supported absolute bias at most 0.02 per arm, reject the specified coherent plus dephased pair if the observed difference differs from 0.375 by more than $2(0.02+\sqrt{\log(400)/(2\cdot2048)})<0.117$. The joint error is at most 1% conditional on calibration. No selection on the measured photon number. No inference about a universal quantum of action follows. The proposed tests across notes are alternatives. Simultaneous use requires a new family error allocation.
