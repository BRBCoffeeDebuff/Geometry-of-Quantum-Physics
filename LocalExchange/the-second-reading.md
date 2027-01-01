# How much must a measurement change?

[One pulse](../ONE_PULSE.md) · [Previous guide](watch-the-equator.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a little arrow in a sphere. A detector facing the arrow says yes. If it sees the back it says no. Could measuring a qubit be as simple as reading this arrow and nudging it the shortest distance needed for the next answer?

**Try the same measurement twice, then turn the detector by 60° and ask once more.** The first two answers agree in both pictures. The shortest-turn rule we tried says the third agrees with the first about 84 times in 100. An ideal qubit gives 75. Repeating the first measurement sharpened the arrow too much.

In these pictures the sphere labels possible states. A 60° turn is a separation on the Bloch sphere. For two linear polarization settings it corresponds to a 30° laboratory angle. No measurement here tracks a journey through an extra time direction.

![A short turn can pass one pair of readings but its repetition gives the wrong angular response.](readturn.png)

## Why three different angles appear

| What we demand | Mean movement of the assumed arrow | What it takes |
|---|---:|---|
| [One pair from an initially uniform arrow](readturn.md) | At least **12.30°**, attainable | Move toward the reported pole. Keep longitude and replace the height above the equator by its square root. |
| [One return rate for random pure preparations](returncost.md) | At least **52.71°**, attainable for this score | Ask whether the original direction passes after an intervening measurement. Require the intervention to know only the arrow. Matching this average permits bad repeat readings. |
| [Every pure preparation and later direction](mandatory.md) | Exactly **67.5°** at an independent random first axis | For each answer draw a fresh direction with the appropriate density. Within that answer the old arrow can have no further influence on the new one. |

These are three experimental requirements under different assumptions. **Only the signs are read.** The angles follow by reasoning inside the model. None measures an amount of work or identifies the arrow with an actual electromagnetic field.

## One count that tells us something

Prepare a pure state in a uniformly chosen direction. Let a fixed device act. Then test that original direction. In the arrow model pure preparation gives the distribution you get by lifting a random point from a flat disk onto a hemisphere. Viewed in reverse, the set of likely preparations given an arrow follows the same rule.

If the device knows only the arrow, that symmetry makes the **failure rate equal to one quarter of the mean squared chord** from the old arrow to the new one. A projective reading with its answer ignored gives one failure in three. The squared chord must then average four thirds. Many movements can achieve it.

![The inferred chord matches for isolated updates. The angle depends on how the device moves the arrow.](returncost.png)

[Six starting directions](sixarrows.md) suffice for the same inference if we sample the last analyzer from a disk after the intervention. Opposite preparations cancel the part of the disk weights that would otherwise bias the answer. Using just six matched settings can give a wrong inference. The sharper question for the next experiment is how much extra knowledge of the preparation a device would need to exploit a shortcut.

## What stays simpler in the usual account?

An ideal projective measurement leaves the qubit pointing along the axis selected by its answer. Repeating that reading leaves it there. The last probability is the squared overlap $\cos^2(60^\circ/2)=3/4$. The arrow picture needs another direction, a law for sampling it, a sign response and a reset. The geometry explains why a simple nudge fails. It has yet to explain where fresh randomness, a single permanent detector record or a fixed unit of action comes from.

These are proofs under stated assumptions and simulated checks. The [known successful redraw](mandatory-protocol.md) reproduces conventional qubit probabilities. The construction supplies no new discrepancy with quantum mechanics.
