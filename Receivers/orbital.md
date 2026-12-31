# 32Q · One electron that really can give one wave quantum

Put an extra electron on the first empty rung. You have changed the steady charge. Put it one rung higher instead. Now it has exactly one extra energy step to spare. In our ideal ring the only way to spend one step on waves is a single quantum of the slowest oscillation. A converter that swaps that motion into light would get one photon.

That conclusion has a price. The rung has to be selected in advance. No smooth voltage pulse on the filled sea does this. And the slowest oscillation is spread uniformly around the ring. It cannot mark a special instant by its intensity. Giving the wave a preferred time requires combining different frequencies.

![A choice between certainty and a shaped pulse](orbital.png)

## The first place it goes wrong

Start two steps higher. There are now two ways to spend the energy, one double-frequency quantum or two fundamental quanta. The fermion calculation gives half the probability to each. Net charge and total energy are both exact. Counting the individual waves gives different results from run to run.

For a target made of eight equal frequency amplitudes there are two sensible experiments.

* Insist that every single-quantum output have exactly the chosen shape. At best **22.22% of launches** produce a single quantum. Count all other launches as failures.
* Test for that particular quantum with everything else quiet. Permit singles in other shapes as failures. A different electron gives **33.97%** success. It makes a single quantum in 56.20% of launches, but only 60.45% of those pass the shape test.

The first objective asks for the shape of the entire single-quantum part of the outgoing state. The second tests its projection onto a particular shape. Neither grants a free herald. Merely counting photons would usually consume them. The [proof](orbital-proof.md) shows why higher harmonics receive smaller weights and how to choose the orbital. This is a use of a [known expansion](orbital-protocol.md).

## What could check the failure?

In a proposed discrete simulator with independently reset charge, prepare the extra electron on level 2 above the original sea whose first empty level is 0. Swap both active density harmonics into empty, resonant modes. Record both counts and keep every preparation, including failures and silence. In the fundamental, a number-resolving instrument of efficiency .8 with independent mean .001 Poisson background sees two or more with probability .32016. The largest probability for any guaranteed single across the two modes is .000800. Calibrate number resolution on zero, one and two inputs, blocked background, detector recovery, harmonic conversion and orbital contamination separately. Assume .02 residual absolute uncertainty. A rate above .15 in 256 independent launches rejects the guaranteed single, with one-sided Hoeffding false alarm below .000195 and miss below .000010. The [synthetic sample](orbital-test.csv) gave 72 such records. Uncontrolled second-harmonic splitting in the receiver could imitate the effect. The count comparison assumes the stated preparation and linear converter.

## Decision

The conventional argument for certainty at the first step takes one line of energy accounting with a unique state. The geometry helps with the shape problem. One orbital on the circle maps to a wave whose harmonic amplitudes are divided by the square roots of their indices. Both accounts use the same complex coordinates and no fitted coefficients. The original voltage source has been replaced by a more demanding single-electron source. A source allowed to prepare vacancies as well can directly prepare the target quantum. Thus the restriction is physical and limited. We have explained a conversion under quantum assumptions. The size of a quantum and the selection of one lasting outcome remain open.

[Calculations](orbital-proof.md) · [Simulation](orbital.py) · [Grade counts](orbital-grades.csv) · [Target designs](orbital-target.csv) · [Reproduction](README.md#replay). Next remove the convenient flat spectrum. How often can a single quantum fall inside a chosen time window, for **any** orbital?
