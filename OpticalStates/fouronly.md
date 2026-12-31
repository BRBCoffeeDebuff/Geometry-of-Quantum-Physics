# 58B · One extra turn can replace the spare mode

[Proof](fouronly-proof.md) · [Checks](fouronly-check.md) · [Literature and protocol](fouronly-protocol.md)

**Keep exactly four meters.** They mix two occupied wave shapes with two blanks. Their directions on the globe form a regular tetrahedron. In the initial setting, suppose two meters always read one and the other two read zero. This time we also require all six pairs to be equally likely.

Can we recover the [previous conclusion](wholeframe.md) when there is no fifth mode? Yes with one more setting. Whether the original setting alone suffices remains open.

## The test

Choose two of the meters. Mix their signals equally, adjusting the relative phase so the occupied parts add more strongly at the first. Keep both other outputs untouched. Count how often that first meter receives **both** units.

The rate equals the variance on a corresponding occupied axis divided by $2\sqrt3$. For example, an axis variance of 0.10 would require double readings on about 2.89% of launches. That number is a conditional illustration. We have yet to find a model for all settings with that nonzero variance.

If the true double probability is zero, the entire count law follows. Every occupied direction then reads one when measured directly. In any other mixer the two distinct whole readings occur with the standard probabilities for a filled pair of fermion modes.

![A partial alternative has a cusp near the starting angle. Every model under the assumptions must obey the direct rate comparison at 45 degrees.](fouronly.png)

## Why a double reading matters

The two meters left alone still give integer readings. That leaves an integer total for the rotated pair. Under positivity and consistency, whenever the total left is two, those two units must themselves be shared in integer amounts. Rotate the other pair too, and we can add up the readings in a second way, grouping outputs by the wave direction they came from. The two ways of grouping force the [rate formula](fouronly-proof.md).

There is an alternative physical premise. If a certain smooth measure of the departure from zero-or-one readings changes differentiably with a signed turn of the mixer, the first setting already suffices. A nonzero hidden variance would require that departure to grow at least linearly on the two sides of its minimum. A differentiable minimum cannot do so.

The assumptions still include every orthonormal setting, exact darkness of the blank plane, conservation and unchanged joint statistics for unchanged outputs. The proof does not say the apparatus must be differentiable. The [partial construction](fouronly-check.md) shows why mere continuity on the tested rotations would leave room for surprises. None of this explains why there are two physical units to start with.
