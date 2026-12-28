# 27S · What gets lost in a yes-or-no question?

[Index](README.md) · [Search](fringe-protocol.md) · [Derivation](fringe-proof.md) · [Reproduction and sensor test](fringe-test.md)

One light source can leave different traces depending on which arm of an interferometer was used. Suppose one trace moves a meter slightly left, the other slightly right. If those two distributions barely overlap, the reading nearly tells us the path. How much interference can still be seen when we recombine?

To make this precise, measure a two-state reference in one of two ways. One choice names a path. The other mixes the paths and reports a plus or minus sign. **Contrast** means the average sign at an aligned phase. Use separate launches for the two choices. Always keep the meter record.

## The geometric rule under test

Sort the readings into groups. In a group, draw an arrow with the average path sign along one axis and the average recombination sign along the other. The meter histogram must be the same for the two choices. Assume each arrow fits in a unit circle. In ordinary quantum theory that is the disk of possible averages for two perpendicular qubit measurements. A theory starting from scratch has to explain why every selected group obeys this rule.

If a group is almost all left-path trials the arrow points strongly along the path axis. Little space is left for the other component. Adding the allowed components over the groups gives precisely the square-root overlap bound used in [the calibration argument](gain.md). Conversely, up to this bound one can assign components that work. This gives a way to read the assumption in an experiment. **It has not eliminated the assumption.**

![One path pushes left, the other right. The strongest binary ceiling is above the required contrast while the three-bin ceiling falls below.](fringe.png)

## The surprise in the middle bin

Give the meter artificially low noise. In this example the required contrast is 0.8549. Even the best single yes-or-no split of the readings allows 0.8565. Divide the readings into left, middle and right instead. Now the maximum is **0.8205**. We can no longer fit all the arrows into their circles.

How could *every* yes-or-no split have passed? Each time we kept just two groups, we allowed a fresh assignment of how much interference came from each group. Three groups have to share one assignment. If we had already measured and retained the sign counts within every group, even one offending group would expose a failure. There is no contradiction.

## What changes for the research program

A real two-path test needs a physical reason that the contrast before examining the record equals the geometric overlap between the two inputs. It also needs a reason why the reference stays inside that disk even after sorting. Ordinary quantum mechanics gives both in a short calculation. A classical simulator can keep both unconditional counts right and violate the conditional disk. This makes the test useful for checking a proposed model. It is no evidence of a conflict in nature, and it leaves the amount of action and the choice of one record open.
