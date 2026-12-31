# How much accuracy would a spectral claim need?

[Reader](nearclock.md) · [Proof](nearclock-proof.md) · [Literature and protocol](nearclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B nearclock.py
OPENBLAS_NUM_THREADS=1 python3 -B nearclock_plot.py
~~~

[Returns and brightness](nearclock-data.csv) · [Bounds](nearclock-budget.csv) · [Hidden tails](nearclock-tail.csv) · [Window scan](nearclock-curve.csv)

The integer proof uses [51R](clockcertificate.py). The finite wave and the two extra frequency laws are propagated separately. A 32-point Gaussian quadrature over the continuous coordinate and an independent analytic sinc integral check the returns. Direct records agree within $10^{-8}$ at sampled angles. The common factor cancels at every harmonic lag by normalization. After 100000 turns the computed band return is below $4\times10^{-30}$ in place of exact zero. No random sampling. A one-turn return or a repetition of the same dial measurement would be a poor control. The [detuning study](foldclock-check.md) tests an accessible frequency mismatch separately.

At a true error cap of 0.105 and one million hidden cycles the upper bound on population farther than 0.1 from a whole order is 4.071%. At 0.12 it weakens to 60.53%. At 4096 cycles they are 32.45% and 88.90%. These are conditional bounds with a known mean cap and continuous prior. The finite-grid and leakage allowances in the 300-trial rejection design are already too large to claim the first sensitivity.

For independent binary errors a one-sided 95% Hoeffding margin of 0.001 takes 1,497,867 trials. A sample mean at most 0.104 would then suffice for the 0.105 bound before other allowances. This is a conditional precision example. It does not establish that the empirical mean would be so low. Timing, energy, hidden system and prior calibrations need separate budgets.

An extra full-state return measurement would distinguish the specified pair in an ideal experiment. This assumes access to the offset component, phase coherence for the full wait, and an independently calibrated projection onto the initial state. Visibility loss and drift can imitate a small return. No such apparatus or measurement is claimed.
