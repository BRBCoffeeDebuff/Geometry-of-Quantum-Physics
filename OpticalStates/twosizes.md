# 45C · Two paths and a reference can test phase and strength together

Think of a weak optical contribution as an arrow. Its angle represents phase. Its length is an amplitude calibrated with waves. The question is how much it changes a detector's response to another beam, called the reference.

Try two checks.

1. **Turn two arrows.** Give both length $R$. Swing them apart equally. Compare their combined interaction with that of the single arrow they add up to.
2. **Dim two arrows.** Keep them aligned. Turn both down together. Compare them with one arrow of twice the length.

If interference with the reference adds across paths and both checks agree exactly for every setting, **the interaction is a projection of the arrow**. Doubling its length doubles the signed interaction. Turning it traces one ordinary sinusoid. A pair of numbers, the interactions for a horizontal and a vertical unit, now determines the whole disk.

![An alternative matching every fixed-size merge fails when two aligned paths are dimmed. The combined check detects every extra harmonic.](twosizes.png)

The green curve passes the first check perfectly. Its interaction oscillates five times on a turn. Compare the green and orange curves at the dashed vertical line. Replacing one arrow with two aligned half-arrows changes the answer. We also built a three-turn rule which passes the second check but fails the first.

The ordinary calculation expands the power of the reference plus the contribution and subtracts the powers of each alone. The term left is twice the projection multiplied by the strength of the reference. The calculation here asks how little agreement between different ways of making the same arrow forces the projection. The general mathematics of adding equal-length vectors is [established](twosizes-protocol.md).

The result still concerns the **interaction**. The detector response to a beam on its own was subtracted. The next step is to find out whether the same kind of check can recover that missing part.

[Proof](twosizes-proof.md) · [Circuit, alternatives and test](twosizes-check.md) · [Plan](../RESEARCH_PLAN.md)
