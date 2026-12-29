# 35Q · Watch the light that would have been lost

[Proof, controls and sample design](quiet-proof.md) · [Full table](quiet-data.csv) · [Research plan](../RESEARCH_PLAN.md)

Light goes into a splitter. One instrument weighs the transmitted light. Another watches the reflected light. If the second instrument receives **no energy**, how much should the first receive?

For a single photon and a perfect half splitter the answer is one photon. For a coherent pulse of the same mean energy the answer averages half a photon. Reflected and transmitted energies are independent for that pulse. [Nunn and colleagues](quiet-protocol.md) already studied this comparison experimentally. A detector that sometimes misses light changes the answer.

## Where the time drawing helps

Moving inward on the [sheet drawn from a pulse](../ActionScale/boundary.md) dims the different colors by known amounts. We can implement those same attenuations in a splitter. Imagine two ways to combine the filters.

* Put them in a row. For neither to reject anything, the first must let everything through and the second must do so too.
* Use separate filters for separate pulses. For both to be quiet, each must be quiet.

Suppose that at a given depth the chance of a quiet rejection depends only on the total energy available. Require the two chances above to multiply and the chance to decrease or stay the same with increasing energy. These assumptions force an exponential in energy times depth. Its one adjustable scale has the units of action. They need calibration. A filter could instead respond to color or arrive at different internal states after the first step.

Now suppose for a given source that quiet trials give the same **mean** transmitted energy as all trials, across an interval of depths. With the calibrated wave means, that fixes the distribution of **total** energy and the distribution on quiet trials. It gives the common scale of [35P](meter.md) a concrete interpretation. A single photon need not obey this last mean condition.

![Left, a specially chosen mixture matches the quiet mean at exactly one interior setting. Right, a device passes both quiet tests while reporting fractional amounts.](quiet.png)

## The trap

Consider a programmed device that copies the ordinary distribution of total energies. It leaves untouched every launch that sends all energy to one side. On the other launches, it replaces the individual energies by their average split for that total. It still conserves energy. Both quiet tests pass at every setting.

When three arrive and both sides receive something, a balanced splitter normally gives one and two, in either order. Our device gives **one and a half each**. Counting all incident pulses in the coherent example, fractional outputs occur [4.89% of the time](quiet-data.csv). This is a mathematical control. There is no evidence that physical light does this.

So we can link the geometry to a measured energy scale with extra assumptions. We still owe an explanation for the allocation between detectors. The next test divides one output again and compares a quiet reading on the new branch with a direct split of the same strength.
