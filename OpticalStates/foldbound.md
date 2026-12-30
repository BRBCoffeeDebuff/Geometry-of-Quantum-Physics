# 43L · A reliable prediction without knowing the precise clock

[Proof](foldbound-proof.md) · [Tests](foldbound-check.md) · [Prior work](foldbound-protocol.md)

The [exact time-folding result](foldcopies.md) requires perfect minimization. Real calibrations have error. If the measured cost is almost minimal, do we need to reconstruct the precise path of the boundary phase to predict the readings?

For particle and hole totals, including the blank, there is a shortcut. The excess cost measures how much of the phase runs into the wrong Fourier frequencies. Rotate the small unwanted pieces away in the space of wave modes. The resulting operation has exactly the copy statistics. Bound the change in the output by how sensitive the controls are to the phase. The corrected operation only appears in the proof. It need not be realizable by a modified physical clock.

![At fixed sensitivity the error vanishes with the excess. At fixed pulse action a faster probe can keep the error constant.](foldbound.png)

The left panel shows a reliable comparison at fixed control sensitivity. The bound has the right square-root dependence on the cost excess. The right panel shows a failure. Make the clock ripple smaller while increasing the pulse frequency. Keep the prescribed pulse action fixed. The blank probability remains .6900 instead of .6065 even while the excess tends to zero.

The price of the counterexample is a growing physical energy. An instrument that measures the available energy may let us improve on a bound that needs the steepest part of the drive. The present result covers the ideal filled-ring model.
