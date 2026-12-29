# 35Y · Can a second receiver give a symbol its number?

[Proof](receiver-proof.md) · [Prior work and frozen comparison](receiver-protocol.md) · [How a number fixes a transition](labels-proof.md#4-sharp-transitions-amounts-and-recipients) · [Plan](../RESEARCH_PLAN.md)

Imagine that the two symbols ◯ and △ on a meter both respond to light in precisely the same way. On an ordinary wave of brightness one, each occurs about **27.59%** of the time. Behind the panel the two symbols distinguish different preparations perfectly. The maker says they correspond to one and two units of light. Can both statements be true?

There is a loophole. A meter can average the usual one-unit and two-unit responses and store the difference between the symbols somewhere that waves cannot probe. We found an explicit [example](receiver-proof.md#an-extra-direction). It keeps all the wave comparisons, the total probability and the perfect distinction when the maker supplies the inputs. The usual agreement of independently drawn symbols falls by 1.69 percentage points at brightness one. At brightness two the loophole is invisible.

![One and two unit response curves cross at brightness two. Two hidden symbols follow the average. A separate splitter test distinguishes 50 percent from 37.5 percent.](receiver.png)

## Give the maker two jobs

First, prepare a state that makes the meter show ◯ with certainty. Split it equally. Send one half to an ideal receiver that only tells us whether it stayed quiet. The other half can go anywhere. Count all launches, even when nothing responds anywhere. The ordinary one-unit answer is **50% quiet**. Two units would give 25%. The hidden example gives **37.5%** for either symbol.

Second, illuminate the original meter with a random wave. Draw its brightness from an exponential distribution of mean one and randomize the phase. Ask how often ◯ appears. The reciprocal comparison predicts exactly half the previous rate. We can check each direction separately. Both the hidden example and the ordinary meter obey the comparison. It is the **value** and the availability of a separate way to distinguish symbols that matter.

## What forces a single number?

Try many divisions. If the chance of silence outside a group depends only on how much of the input the group receives, [a known result](divide.md) gives a statistical description by whole marks. Each symbol can still be a mixture of amounts. Now ask whether a fine enough array of quiet receivers can tell any two of the maker's preparations apart in **one** launch with arbitrarily small error. If so, no amount can be shared by two symbols. Combining this with the reciprocal comparison and normalization leaves exactly one symbol for each amount. This conclusion about random-phase light even works without assuming quantum states.

There is a different route from the [geometry of wave comparisons](labels.md). If a phase-blind, perfectly sharp symbol lies entirely in the space probed by the waves, the mixture must have squared length one. A list of nonnegative weights summing to one can have this length only when one entry is one. The proof shows how the physical quiet test supplies the nonnegativity needed in that argument.

**What changed?** We replaced the earlier agreement condition by other tests. Neither recipe follows from the distance between light histories. Ordinary quantum optics predicts both, and a classical random-grain model can copy the single-input statistics. There is no evidence of a new law of physics. The extra requirements are substantial, including the ability to prepare inputs matched to detector symbols. [Finite error bounds and the 630-launch comparison](receiver-proof.md#what-a-finite-instrument-can-say) explain what can actually be checked.
