# 40R · Two versions of the same light pulse

[All or nothing](fraction.md) · [Prior results](chirplimit-protocol.md) · [Proof](chirplimit-proof.md) · [Data and experiment](chirplimit-check.md)

Keep every color in a pulse at the same strength. Change when the colors arrive by adding a quadratic phase, called a chirp. Send each version into the same device. Can the two outputs share energy and still have a simple joint wave?

Imagine making a table. Its rows are the colors on the left and its columns the colors on the right. Put the **amplitude**, including phase, at every intersection. With no correlation one column of numbers and one row suffice. Multiply to fill in each entry. More complicated waves need sums of such tables. The smallest number of terms is the Schmidt rank.

**If two distinct chirps both need only finitely many terms, the device cannot make a partial transfer.** This holds for a pure wave, exact energy conservation in the specified two systems and ordinary continuous output frequencies above zero. One run may leave all the energy in the first system, or all in the second. A coherent combination of those two possibilities is allowed too.

![Adding chirp lowers the measured purity for two reference waves with identical intensities. At a special frequency spacing a discrete simulation misses all the added phase.](chirplimit.png)

## The reason in one picture

A table entry inherits the phase of the input color equal to the **sum** of its two frequencies. Squaring a sum gives two squares and a cross term. We can undo the two squares by adjusting the outputs separately. The cross term makes the phase wind along each row at a different rate. With a continuum of rows, a finite list of patterns cannot describe both versions. The [proof](chirplimit-proof.md) allows arbitrary initial correlations and an arbitrarily small nonzero change in chirp. An empty output has zero frequency for this bookkeeping. The cross term then vanishes.

## What the result costs

The continuous-spectrum example in the figure uses exactly the same distribution of energies for every chirp. Counting colors would miss the change. An interference measurement on two copies can instead give an **effective** number of modes. It rises from 1 to about 34 in one example. This finite number can coexist with infinite exact rank. At the wrong grid spacing every extra turn is a whole number of cycles and the inferred number stays at 1.

A device with two physical ports can carry indefinitely many temporal modes. Finite detector resolution and finite mean energy do not justify an exact rank limit. Ordinary quantum frequency conversion can create the correlations in question. Thus the theorem offers a sufficient premise for whole transfer, and a reason to doubt that premise. We have no derivation of the premise from geometry. We also still need a source of a fixed action, weights for the two alternatives, and a mechanism for one recorded result. Calling a coherent choice of two entire transfers a click would skip that last problem.
