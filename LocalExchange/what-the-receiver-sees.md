# What can a receiver learn from a tiny error?

[Research plan](../RESEARCH_PLAN.md) · [The seven-setting puzzle](seven-ways-to-ask.md) · [One pulse](../ONE_PULSE.md) · [Research record](README.md#research-record)

Imagine you want to ask the same question twice without letting a listener tell which room you are in. You repeat the same words. The echo can still give away the room.

Here the listener is an optical receiver. We want to know whether its answer depends only on the incoming wave and what it knew before the experiment. If the wave carries even the smallest signature of which setting we chose, an exquisitely sensitive instrument could exploit it. Three designs illustrate what this costs.

| Design | What the receiver sees | What happened |
|---|---|---|
| [Form ten beams and open selected shutters](fixedbank.md) | The same beam when its shutter opens | Each beam helps in two of seven settings. Even a perfect single photon gives at most 28.57% valid reports. |
| [Choose a place to stop one interferometer](intercept.md) | The same uninterrupted wire where possible | A probability distribution over routes can reproduce all the separate readings. Reconstructing a beam by interference does not enforce the same route. |
| [Vary each input privately](privaterows.md) | Slightly different waves with overlapping ranges | A gap survives, conditional on a demanding distribution and isolation model. |

## One example you can check

An interferometer mixes three paths and reconstructs the original basis. On one input, the probability of finding the photon on a particular intermediate path is a third. If you also require every possible route to end at its starting label, the most you could allow is a ninth. Yet the individual readings can all be reproduced with ordinary positive probabilities if some routes exchange their endpoints. Here is the [list of eighteen tickets](intercept.md) for checking the probabilities by hand.

No one sees those hypothetical tickets in the apparatus. An actual intermediate observation changes the later readings. The distinction matters for any proposal based on minimizing a path through time. A joint account of **which path was taken** needs information beyond the separate probabilities of arrivals.

## What survived the tests?

A more useful design mixes a little of the same light into each receiver with a small independent random variation. The change is hidden from that receiver. Where the resulting input distributions overlap, extra sensitivity cannot make the setting unambiguous.

![The overlap and the predicted single-report probabilities as the size of the variation changes.](privaterows.png)

In the [calculated example](privaterows.md), arbitrary isolated local wave responses reach at most 88.51% valid reports. The photon reference through the same optics gives at least 92.17% before faults. Every blank and extra report counts. These numbers are conditional predictions, and no device has been qualified.

**What fails?** If the instrument secretly sees which variation was applied, it can subtract it. If random variations share a hidden pattern, they can produce one mark every time while passing all four separate distribution checks. If each control uses a finite list of possible settings, slight shifts can make two lists fully distinguishable.

The next practical question is what limits the detail a receiver can resolve. A finite digital controller needs such a limit or another way to guarantee overlap. The photon projection rule remains the shorter prediction. A more effective test of an alternative mechanism does not supply a theory of a fixed action payment.
