# A triangle during the wait

[One pulse](../ONE_PULSE.md) · [Previous guide](a-port-that-stays-dark.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**The simplest successful detector in this comparison is a pair of coupled waves.** Suppose we know the largest possible frequency change. We want silence at zero change and at the maximum, with a warning for everything in between. Instead of separating the waves for the whole wait, let them exchange amplitude at a constant rate.

## Draw the right triangle

Choose units in which the maximum change is one. Give the probe enough time for that change to produce half a cycle of relative phase. Set the reference frequency halfway between the two ends.

* Draw a vertical side of length 45° at either endpoint. Shorten it to zero as the input approaches the middle. It represents half the accumulated relative phase measured from the reference. Its direction reverses at the middle.
* Draw a horizontal side of length $45^\circ\sqrt3$, about 77.94°. This is the fixed coupling we supply.
* The hypotenuse gives the angle that enters the return amplitude. At either endpoint it is 90°. The return vanishes. At the middle it is 77.94°. The squared cosine gives a return of **4.36%**.

The components are perpendicular directions of a two-state generator. A detector measures the probability of returning to the prepared state. For a classical pair of waves one can measure the corresponding intensity fraction. Neither side is a spatial distance traveled by light.

![A constant drive raises the response throughout a one-unit gap](mixeddial.png)

The best design with any number of fixed parallel paths reaches **2.94%** at the middle under the same phase budget. The new design requires a drive throughout the wait. If drive power or losses dominate the experimental cost, this comparison alone cannot tell which apparatus to build.

Ordinary quantum mechanics gives the triangle directly. The two terms of the generator anticommute and each squares to a multiple of the identity. That makes the squared length the sum of the two squares. [The mathematical result](mixeddial.md) adds that **no other coherent controls in the stated class can improve the return at any point between these two zeros**. Small endpoint errors have a calculable effect too.

## Which question has been answered?

| Starting question | What we learned | What is still assumed |
|---|---|---|
| Is the channel occupied? | [A few waits](finitewait.md) give a useful test on integer inputs. | A ceiling, a phase increment and the integer law |
| Can rates tell a staircase from a smooth slope? | [Separate cosine readings](shortangles.md) can do this exactly with enough waits. Some pairs need enormous samples. | A common bounded distribution and calibrated waits |
| Does phase direction matter? | [Moving the reference](phasewidth.md) can make a hidden difference visible. | The sign is stable or independently known. |
| Can a single port test a grid? | [Parallel paths](darkdial.md) can cancel at every allowed integer. | Coherent splitting, stable phases and a ceiling |
| Can a simpler control improve this? | [A constant drive](mixeddial.md) is optimal between two zeros. | Linear coupling and a budget for the unknown phase, with a separate drive |

## Where the end-to-end explanation still breaks

A measured grid of frequency shifts would be significant for the instrument. Converting those shifts into individual amounts of action requires another observation. Assigning twice as much action per step while keeping the same phase response changes none of these readings.

A theory based on a minimum distance between wave histories has to predict the two generator components or explain the calibration that supplies them. A holographic description that encodes the relative phases could reproduce the calculation. To go further, it would have to fix a relation between that boundary information and a local transfer of energy. We have no such derivation from this detector. The current result helps design the test and keeps the missing physical inputs visible.
