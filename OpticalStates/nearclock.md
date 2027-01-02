# Does a good clock have to tick in exact steps?

[Proof](nearclock-proof.md) · [Checks](nearclock-check.md) · [Literature and protocol](nearclock-protocol.md)

A nearly ideal score puts the occupied frequencies close to equally spaced marks. It cannot prove that **any** of them sit exactly on the marks.

Take a clock with a particularly efficient pattern of harmonics. In one version, add a very small chance of an extra whole turn per period. In the other, give the wave a tiny spread of extra frequencies. Make the mean cost the same. A detector that reads the pattern and ignores the extra motion sees identical probabilities for every possible dial reading at every time.

![Nearly optimal performance limits the spread, yet two clocks with exactly the same dial readings have different long-time returns](nearclock.png)

After 100,000 turns the first wave is exactly back where it began. In the second wave the tiny differences have accumulated into a full turn of relative phase across the band. The overlap with the original wave is zero. To see that difference we would have to interfere the **whole** preparation with a reference or project it back onto its initial state. Looking at the dial more carefully cannot help.

This is why reaching the exact mathematical optimum and measuring a very good result are different claims. The latter can support a statement about frequency concentration while leaving the existence of sharp levels open.
