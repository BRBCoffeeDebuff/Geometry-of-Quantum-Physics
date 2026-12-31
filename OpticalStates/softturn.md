# 45N · How sharp would two independent detectors have to be?

[Research plan](../RESEARCH_PLAN.md) · [Previous](reversals.md) · [Prior results](softturn-protocol.md) · [Proof](softturn-proof.md) · [Experiment](softturn-check.md)

Turn a splitter from all right to all left. Draw an arrow whose two coordinates are the square roots of the probabilities of silence and firing at one counter. The arrow has length one. The more suddenly a small knob movement changes the answer, the faster the arrow turns.

Allow two counters to receive correlated instructions prepared before the setting is chosen. Once those are specified, the remaining noise at each counter is independent. Draw one response arrow **per instruction**. Let $K$ be the limit on their mean squared turning speed, averaged over the two counters, with both angles in radians. At $K=1$ that budget just suffices to follow the splitter. At $K=4$ the root mean square speed can be twice as high.

**If each counter's firing rate exactly matches its optical power fraction, the chance of a blank or a double at balance is at least $1/(2K)$.** With $K=4$ it is at least 12.5%. Under the stated assumptions this is an exact minimum, and one model attains the corresponding curve at every angle.

![At left several conditional responses at K=4 and the common average. At right the sharp minimum chance of missing or doubling as a function of the splitter angle.](softturn.png)

The blue lines illustrate a [known distribution from statistics](softturn-protocol.md) that mixes steep response curves into a gentle one. The calculators in the two lamps use the same random shift in opposite directions. They then flip their own coins independently. This makes disagreement between their intended decisions as rare as the speed budget permits. Across the full scan the optimal shift has a unique distribution for that budget.

## Why the price exists

A smooth response going from never to always must pass through an uncertain region. While there, fresh independent noise can make both counters fire or both stay quiet. Correlated instructions can move the uncertain regions around, but faster changes are needed to make them narrower. A discontinuous shared threshold evades the result. It violates the smoothness premise.

A photon behaves differently in conventional optics. With one incident quantum, no loss and perfect counters, neither blank nor double occurs. Its two readings are tied by conservation of the one excitation. There is no pair of independent local coin tosses in that calculation.

**What can be tested?** Three groups of ordinary launches give a lower bound on the sensitivity a local model would need. In a [noisy 90% efficiency example](softturn-check.md) the predicted bound is 3.59. That challenges a model independently limited to 2. Observed single rates alone cannot supply this upper limit. The result explains why a smooth average can hide a costly local mechanism. It still does not select an outcome or fix an amount of action.
