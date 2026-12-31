# Stopping a feedback experiment before readout

[Reader](lastnoise.md) · [Proof](lastnoise-proof.md) · [Literature and protocol](lastnoise-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B lastnoise.py
OPENBLAS_NUM_THREADS=1 python3 -B lastnoise_plot.py
~~~

[155 rows](lastnoise-data.csv) · [Code](lastnoise.py) · [Plot](lastnoise_plot.py)

## Checks

Seed 55624. Blank/pulse pairs from the unit fixed-phase example, 0.2/0.65 and 0.65/0.88. Zero rows give binary relative entropy, ideal tilt and small-noise coefficient. Curve rows compare the direct optimum to a separate integral. Midpoint spacing 0.005 over ten standard deviations on either side resolves the stopping variable. Column se here is the change from spacing 0.01. Independently use $E e^{t p}=1+t\int_0^1 e^{t a}\Pr(p>a)\,da$ with $a=\Phi(r)$, quadrature on $[-12,12]$ to requested tolerance $10^{-11}$. Check both cost and tilted first moment to $10^{-7}$. Frequency in these rows is the small-noise approximation. Compare rows have the cost of an optimized controller for a symmetric two-sided reader in check and a fixed one-direction push in frequency. Both are more expensive throughout this grid.

Terminal rows sample the tilted stopping distribution by rejection from the blank and add independent final noise for 10,000 and 100,000 trials. Compare to six standard errors. Mistuned rows use the full-feedback tilt in that same stopping-law family. At 25% late noise the unit case then gives 20.03% instead of 56.83% in the larger sample. The correct control gave 56.85%. Separately integrate the causal scalar drift at zero late noise with Euler steps on $s_j=1-(1-j/k)^2$. Euler rows store $k$ in alpha, measured drift cost and its standard error, exact entropy in check and click fraction in frequency. With 30,000 trials each, 16 steps give only 51.42% and 1,024 give 56.84%, with cost 1.165 against 1.174. Last-grid tolerances are 0.015 on rate and 0.04 on cost. These tests resolve one binary example. The all-count statement uses the drift theorem.

## A possible experiment

Use an engineered noisy integrator. Inject independent increments with known covariance, and forbid further drift after 75% of total blank variance. Record every command with an independent monitor and calculate half the integrated squared calibrated drift. The controller can observe earlier motion. The event reader gets only the final vector and cannot retain the earlier state. Interleave known coherent pulses and blanks in 50,000 independent launches of each kind, retain all gates, and use any count as the one primary event. The usual coherent-state prediction with efficiency 0.8 and background 0.04 is 0.03921 versus 0.56829. Calibrate light, command gain, bandwidth, clipping, final noise independence, drift leakage, accidental feedthrough, dark triggers, recovery and gate loss. A detector that receives an early record violates this setup.

Require independent joint calibration, error at most 0.004, establishing final uncontrolled variance at least 25% in each normalized direction under the isotropic model, mean cost at most 2.00, and absolute rate bias budgets 0.0005 on blank and 0.003 on pulse. These are design requirements, not measurements. A mean upper bound needs a calibrated command limit or other tail control. Take exact one-sided binomial bounds with errors 0.003 each, increase the upper blank rate and decrease the lower pulse rate by those budgets. The cost bound increases with pulse rate and decreases with blank rate from its dual formula. It increases with late noise by nesting of controls.

For hypothetical counts 1,961 and 28,414 the corrected rates are 0.042165 and 0.559176. At fixed tilt 5.9 a right endpoint sum on 100,000 equally probable normal bins bounds the increasing moment integrand from above, giving a lower cost of 2.0357 (design row, frequency). The optimized numerical value is 2.0364. Reject only when this conservative lower bound exceeds the calibrated cost ceiling, with at most 1% total error. The conclusion concerns terminal-only reading of this controlled Gaussian system. Ordinary optical counters need not implement it.
