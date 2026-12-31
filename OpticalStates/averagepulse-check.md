# A finite test with a vacuum input

[Reader](averagepulse.md) · [Proof](averagepulse-proof.md) · [Literature and protocol](averagepulse-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B averagepulse.py
OPENBLAS_NUM_THREADS=1 python3 -B averagepulse_plot.py
~~~

[264 rows](averagepulse-data.csv) · [Code](averagepulse.py) · [Figure](averagepulse_plot.py)

## Numerical checks and a corrected failure

Seed 55702. For two real coordinates, integrate the likelihood disk by transverse slicing and an axial normal probability. Both blank and pulse probabilities agree with noncentral chi-squared evaluation to $10^{-7}$ for 2 through 32 copies. In ideal and calibrated rows, value is the full ceiling, reference the auxiliary ball probability, extra the looser density-ratio bound including the variance correction and se the radius. Imperfect rows compare the quantum lower estimate with the calibrated classical ceiling. Inputs rows compare a single one-sided axial threshold for independent and shared draws, with probability parameter in extra.

An initial calculation incorrectly used half the curvature bound, giving 14.17% for eight copies. A one-sided normal tail has smaller maximum curvature than an arbitrary event. The event outside a symmetric interval uses both tails. Curvature rows divide the change for this event by squared shift at offsets 0.1, 0.01 and 0.001 and approach $\phi(1)$, twice the discarded Taylor coefficient. The corrected eight-copy ideal bound is 17.63%. Its calibrated bound is 20.46%, inconclusive against a lower rate of 20.006%. Sixteen copies give 14.71% ideal and 17.19% after allowances. All table and plot results use the corrected expression.

For disk rows simulate two-dimensional normal vectors and classify by Euclidean distance. For non-Gaussian inputs use the two-point law in [57A](copyblank-proof.md) with upper probabilities 0.21, 0.30 or 0.0002 and an independent unit normal second axis. Integrate the axial threshold exactly by a binomial sum and simulate individual coordinates. Independent and rare cases satisfy the bound. At 16 copies a shared draw at probability 0.30 gives 21.51%, and using an ancilla 1.8 times as wide only on pulse gates also violates the model. The bypass row is the counterexample obtained by inspecting the first input directly. Coherent rows independently propagate the passive row, draw the full Poisson input and binomial losses and add dark counts. Sample sizes, rates, comparison probabilities and binomial standard errors are in trials, value, reference and se. Tolerance is six standard errors plus five observations for disk rows, six errors for the other Monte Carlo checks.

## Proposed measurement

The sole primary layout for this version uses 16 independently prepared pulses with a common stable phase reference and unit coherent amplitude. Combine them on a balanced optical network. Keep the symmetric output and attenuate its intensity by 16 with an unused vacuum port. A gate consumes 16 source preparations. Use all other outputs only for separate calibration. Fit nothing on the test data. The reference device resolves at least two marks within a gate at efficiency 0.8 and independent mean background 0.04. Interleave all-blank and all-pulse trials. Keep every launch, including no count, multiphoton records and missed triggers. Verify phase and gain with injected probes, covariance trace and mean norm in separate calibrated quadrature trials, and stability, unwanted modes, timing, dark triggers, dead time and pileup with blocked and paired injections. Independence has to hold for the proposed intermediary, not just the observed mean field.

Assume independent calibration with joint failure probability at most 0.006 establishing $m=2$, $d\le2.02$, $L\le2.2$, the prescribed transfer and fresh blank, and absolute rate biases at most 0.00005 and 0.003. Complete coverage and absence of a bypass are physical premises. If they cannot be supported the test is conditional. For 200,000 independent gates per preparation, use exact one-sided binomial bounds with error 0.002 each. Increase the upper blank limit by its allowance and decrease the lower pulse limit by its allowance. Reject only if the lower pulse limit exceeds the corrected bound evaluated at the upper blank limit. False rejection is bounded by 1% including calibration. All other layouts are exploratory. This specifies a future test and makes no claim of independent preregistration.

At hypothetical event totals 156 and 41,131 the corrected blank bound is 0.0010274 and pulse lower limit is 0.20006. The model permits at most 0.17192. Even the simpler estimate 0.18917 is below that lower limit. This comparison excludes only a reader of the specified positive, passively mixed record. The full calibration may be practical only in an engineered analogue.
