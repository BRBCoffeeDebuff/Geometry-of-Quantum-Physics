# 36A · A probability rule for superpositions

[Mathematical note](rays-proof.md) · [Optical test](rays-check.md) · [Prior work and design](rays-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

**The counting argument can reach beyond counting.** Under the [same optical assumptions](../OutcomeGeometry/passive.md), any additional sharp preparation completely accessible to the wave probes must have the usual quantum probabilities against every other such preparation. It can involve several modes at once and respond to phase. We still have to supply a geometry for comparing preparations, a calibrated reference detector, the ability to combine independent systems and the existence of records.

## The difference between a list and a direction

Think of a short list of alternatives. There may be no excitation, two in the first mode or two in the second. Knowing how often each happens leaves open how the alternatives interfere. Change the phase of the first mode by a quarter-turn. Its **two-unit** contribution turns by a half-turn. A sum of two terms that used to reinforce can now cancel.

To see this with a single event, mix two signal modes with a known wave, a four-unit input and two empty ports. Require all six outputs to show exactly one. The calculation below uses an already calibrated number-resolving apparatus. The input waves are specified in units whose squared amplitude measures the wave action divided by the calibration.

![Six inputs are mixed and each output is tested for one unit. A change in phase at fixed power can extinguish the selected event.](rays.png)

For signal amplitudes $z_1,z_2$ the event compares the combination $1+z_1^2+z_2^2$ with zero. With $z_2=0$ and $z_1=1$ it occurs about **2.51 times per thousand launches**. Change $z_1$ to $i$ and it vanishes. Erase the relative phase instead and the average is 1.25 per thousand. [All three are predictions](rays-check.md), with no experimental observations here.

## Why this reaches other superpositions

The geometry of wave comparisons lets us represent a candidate preparation by a table of numbers. Ordinary waves can read the table, but even a table giving a legal probability on **every** wave can give a negative probability for some combination of alternatives. Two separate tests can both miss the error.

An existing optical construction by [Aralov and colleagues](https://doi.org/10.1103/ktc9-9rjb) lets us isolate any finite combination. We use it in reverse as an optical test. Its success rate may be tiny. The important point for a consistency argument is that it is strictly positive on the chosen direction. If the table gave a negative answer there, the instrument would have to report a negative joint rate.

Requiring actual probabilities in every circuit rules this out. A normalized table that passes all the tests is an ordinary quantum density matrix. When the preparation matches itself perfectly and the wave probes see all of it, only one direction remains. The probability of a match between two such preparations is the squared length of the projection of one direction onto the other. This is the **Born rule in this optical setting**.

## Where the argument ends

The [minimum over histories](../ActionScale/boundary.md) supplies a way to measure the difference between pulses. We still have to turn that difference into a probability of matching, and require a shared geometry of all the tests. This is a substantial part of the result's input. The construction neither proves that nature must adopt it nor tells us why this launch produced one particular result. Conventional quantum optics starts with amplitudes and gives the same answer faster. The benefit here is identifying exactly what a different probability rule would have to change.
