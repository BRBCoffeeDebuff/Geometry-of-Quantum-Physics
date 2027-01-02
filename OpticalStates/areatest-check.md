# Feasibility, controls and independent checks

[Reader](areatest.md) · [Proof](areatest-proof.md) · [Literature and protocol](areatest-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B areatest.py
OPENBLAS_NUM_THREADS=1 python3 -B areatest_plot.py
~~~

[Exact tails](areatest-data.csv) · [All patterns](areatest-patterns.csv) · [Efficiency scan](areatest-eff.csv) · [Calibration counts](areatest-cal.csv)

Use equal-frequency pulses with mean signal energy $n\hbar\omega$ and a stable independent phase reference. Auxiliary displacements alone supply roughly one **detected** photon per gate across both arms. Send fresh random symbols, timestamp and gate both paths, allow recovery beyond the measured dead time and afterpulse tail, and count a missing or vetoed launch as failure. Both clicks in a gate form one two-bit record. Keep the raw times, dark gates and missed flags. No coincidence search or alignment on the scoring data. Freeze the instrument after setup. Hold out all 40,000 scored trials.

With nominal $\eta=.97,d=1/\sqrt2,\xi=.995,\nu=.0005$ the predicted score is .748913. For symbol zero the probabilities of 00, 01, 10 and 11 are .21519, .13977, .39104 and .25400. The last two succeed. This is also a classical Poisson intensity prediction. A quarter-cycle displacement error loses all sign contrast. At .80 through efficiency the conservative power estimate collapses to about .00013. The probability of a false positive under the benchmark is separate from power.

### Calibration is the difficult experiment

* Use a separate calibrated power and attenuation chain for $n$, blocked arms for displacement and dark rates, matched and opposed reference pulses to bound fringe visibility and phase drift, transmission and detection standards for efficiency, and independent pulse pairs for dead time. Measure sorting leakage and stray temporal, spectral and polarization modes. Source leakage is particularly serious since it can imitate an advantage. Timing or electronics giving away a symbol voids the interpretation.
* For a conservative example, undo the nominal displacement of each **source** state in all modes on a separate null monitor. With ideal nulling, dark-free detection efficiency at least .90 on every accessible mode and overlap $F=\langle\alpha|\rho|\alpha\rangle$, click probability is at least $.90(1-F)$ by number decomposition. Trace distance is at most $\sqrt{1-F}$ by purifying and contracting. Zero clicks on $M$ repeated independent stationary tests exclude error greater than .002 with failure probability at most $(1-.90\cdot .002^2)^M$ per symbol. Allocate .005 across four symbols. This gives **1,856,834 per symbol**. It is a sufficient design under ideal diagnostics. The remaining .005 must cover all other bounds used for inference with simultaneous confidence. Nulling error, dark counts, unmonitored modes or drift require separate bounds or a new design. A stationary calibration alone cannot certify arbitrary later conditional drift. Without valid calibration give only the score.
* The code propagates direct complex fields through a unitary mixer and multiplies the click laws at all 32 box corners and two controls, checking normalization and analytic scores to $10^{-11}$. It verifies tails from relative binomial masses grown in both directions from the mode to $10^{-9}$. Extremely small probabilities can round to zero. No random draws or fitted data enter.
