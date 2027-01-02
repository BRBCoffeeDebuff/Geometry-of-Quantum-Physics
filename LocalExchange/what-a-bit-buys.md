# What can one bit buy?

[One pulse](../ONE_PULSE.md) · [Previous guide](the-second-reading.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose a hidden arrow is asked to imitate a qubit. The arrow can turn only 45° before we ask a final question. Could the apparatus make shorter turns if it remembered how the qubit was prepared?

First do the ordinary calculation. Prepare a qubit in a random direction, measure it along a fixed axis and ignore that answer. Test whether it still passes along the original direction. If the two axes are separated by $\theta$, the probability of failing the last test is

$$
 2\cos^2(\theta/2)\sin^2(\theta/2)=\tfrac12\sin^2\theta.
$$

The average over random preparations is one third. Aligned directions give zero. Perpendicular directions give one half. These three numbers make a useful test of an explanation.

## Decide what the device knows

The [arrow model](returncost.md) already contains a continuous direction correlated with the preparation. The last answer is the sign of the arrow projected on the final axis. Consider how much *additional* knowledge it can use in deciding where to turn.

| Extra resource at a 45° maximum turn | Largest possible average failure rate |
|---|---:|
| The arrow alone | 14.64% |
| Two choices, selected by one extra bit | 29.29% |
| Three choices | 40.17% |
| The entire preparation | 50% |

[The circle calculation](menucost.md) gives all four limits. Look down the incoming arrow. The possible ways to turn span a circle. Only a certain arc sends the tip across the boundary into a negative answer. Two options work best on opposite sides of this circle. If the required arc is narrow, both options can miss it.

Another way of counting information gives a different answer. [Averaged over many trials](memoryangle.md), about .231 bit of extra statistical dependence can be enough to imitate the overall one third. Such an average allows a device to concentrate information on rare difficult cases. A single binary choice every time is more restrictive.

![Two choices fall short. A symmetric three-choice rule matches the average but misses aligned and perpendicular preparations.](menucost.png)

## The harder test

Even three choices can match the average, yet the whole angular curve matters. At the exact 45° limit, **no fixed finite number of choices** can match that curve. For nearly perpendicular inputs the required accuracy increases faster than a finite menu can accommodate. [The proof](rim.md) counts the unavoidable misses in a thin band of preparations.

Give the arrow one more degree of travel and a list of seven turns suffices. Keep the 45° limit but allow longer messages on rare trials, and a finite average length suffices. Both solutions require a sender who sees the preparation and uses the quantum formula above. That is where the apparent explanation becomes circular.

## Which test deserves attention?

The exact endpoint is a poor laboratory target. A conservative three-choice comparison would need roughly 78 billion trials and very precise control. The [one-bit comparison](menucost.md) has a 4.04 percentage point separation and a 30,000-trial design under explicit calibration assumptions. Even that design needs independent evidence that the apparatus really is restricted to the assumed arrow, turn limit and message channel. No such evidence is claimed here.

A single sign in the original direction is a weak check of the final state. The [next question](../RESEARCH_PLAN.md) gives the apparatus the whole preparation and asks what happens when we choose the last axis freely after the intervention.

**Where this leaves the larger idea.** Shortest distance alone has not explained a measurement. The sphere helps us show where a proposed mechanism needs information. Ordinary quantum theory gives this entire return curve in one line. The origin of a single permanent record and a fixed amount of action remains open.
