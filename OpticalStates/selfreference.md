# The two receivers can check each other

[Plan](../RESEARCH_PLAN.md) · [Prior results](selfreference-protocol.md) · [Proof](selfreference-proof.md) · [Simulation and trial](selfreference-check.md)

Suppose a two-path optical memory may store wildly different energies on different runs. The only restriction on the amount is an average. Across equal use of the two paths, the memory and its surroundings together get at most one target energy on average. All parts start at a known zero and their stored energies are nonnegative.

Can the two local phase controls tell us whether every pulse went to its intended receiver with exactly the target energy?

**Yes, for stationary storage and ideal quantum comparisons.** Check that a coherent pair of paths comes back correctly, keeping a separate optical reference for the labels. Next apply a local delay to receiver A during storage. It should turn path A by a quarter cycle relative to B. On fresh launches repeat with the roles exchanged. If all three checks succeed with certainty, each input path stores exactly one target amount on its receiver and zero elsewhere. The separate control arm used to measure [the total energy](averageclock.md) is unnecessary.

## Where the restriction comes from

The comparison on one receiver sees two responses, one when the energy belongs there and another when it belongs elsewhere. The optical measurement only fixes the phase **between** them. The memory can even keep a hidden record of which delay we applied. But there is a minimum energy needed to produce that relative phase. Each receiver uses up its share of the entire allowed mean. At the minimum there is no energy left for a hidden record made by depositing extra energy on the other path.

![Two energy inequalities saturate together. The optical error of a fluctuating memory can be much smaller than the error of a dedicated local clock.](selfreference.png)

## How it can fool us

Let the intended receiver get about 75% or 115% of the target with equal probability. The other receiver usually gets nothing but occasionally gets twice the target. These numbers average to one unit between them. A suitable fixed recovery can line up the unobserved parts of the outgoing waves. The intended receiver's mean absolute error is 20%, yet the phase comparison fails on only **0.134%** of launches. An extra local clock arm would fail on 2.59% in the same example.

The argument replaces a per-pulse ceiling with a bound on the mean. It still requires an independent energy balance, a calibrated local response, a stationary hold, the optical reference and quantum probabilities. The target energy and its relation to a quarter turn are specified in advance. This is a way to test whether that amount was held. It leaves the physical origin of the amount open.
