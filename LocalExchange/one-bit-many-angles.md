# How much can one early bit preserve?

[One pulse](../ONE_PULSE.md) · [Previous guide](when-can-one-station-know.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

You are halfway through a pulse. Your instrument must already have said whether it thinks there is light. When the rest arrives you will be asked whether the two halves had matching or opposite phases. How can you leave as much interference intact as possible?

Let the early wave turn a small pointer. Read the pointer once, keeping the wave. The trick is to make the two most common early occupations turn the pointer through fairly similar angles. This leaves more room for their waves to interfere later. Counting all the photons and then erasing the count loses that advantage.

![Three angles for one bit and bounds on the late phase contrast](threeangles.png)

## One example with numbers

Prepare a photon spread evenly over two successive modes, or send a blank. Each mode transmits 60% with .25 background photons on average at the receiver. Compare the probability of a yes answer between preparations, counting every trial. The best early light contrast is .192. Ask for exactly half of it.

| Early yes probabilities at zero, one and two or more photons | Early contrast | Later phase contrast |
|---|---:|---:|
| Ignore the early wave | 0 | .40000 |
| .25, .75, .75 | .096 | .36166 |
| .16775, .44625, 1 | .096 | .38457 |

The last row recovers about 60% of the phase contrast lost in the middle row. [The full calculation](softalarm.md) accounts for every early and late test allowed by the timing. [The three-angle test](threeangles.md) bounds how close the rounded choice comes to the best possible one. Any early response with only two distinct probabilities falls short at this target.

## How far does that simplification go?

[The proof and its counterexample](saturation.md) establish that the same grouping is exactly optimal between 49.5% and 50.5% of the early maximum, with adjusted angles. At 25% the grouping fails. Trying each change separately missed the improvement from changing several angles together.

These are limits within ordinary quantum mechanics. The angles describe an instrument someone would still have to build. They do not select one outcome, derive a unit of action or shorten a path through space. The next question is how much phase rotation is needed if the physical coupling is simply proportional to occupation.
