# Two readings, one total

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-sum-reveals.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can counting in equal amounts follow from a measurement of continuous waves?** We have a conditional answer that fits in one experiment. It works on a single ray of wave amplitudes at one frequency. It tells us how the amounts are distributed. It leaves the making of each permanent record open.

### A game with two lights

Set the light to one of two brightnesses. Keep the setting hidden and give a friend two independent readings from the same setting. Then try giving them just the sum. Could an ideal observer extract **any** additional evidence from the original two numbers?

Assume the raw amount under the brighter source has the distribution of two independent dim amounts added together. A dim pulse can reach zero or come arbitrarily close. Each meter independently adds the same kind of error. The error can fill an interval, say from −0.2 to +0.2 units, and never exceeds it.

If all the evidence is in the sum, [ordinary addition](justadd.md) forces either silence or this rule. Draw a Poisson count. Pay exactly the same amount per count. Double its mean count for the brighter light. In this example the inferred amount must be **at least 0.8 units**. That is the full width of the two errors added together. A larger step works too.

Here is the geometry. Represent each probability distribution by the square roots of its probabilities, a unit vector. The dot product measures overlap. Two independent readings square that overlap. Hiding their partition can only increase it. The condition says the angle between the two possibilities stays the same when the partition is hidden. It is a statement about the two probability distributions.

### Why finite precision helps the argument

With unlimited precision two different payment sizes can encode their separate counts. One and $\sqrt2$ do this. At any fixed resolution, enough copies of the small payment can imitate a different number of the large payment. A bounded meter error closes that loophole. [Adding extra error](noisysum.md) makes the proof easier. It is unnecessary for the final experiment.

| What changes | What breaks |
|---|---|
| Every dim report before error is either 1 or 2 | The test can pass even though the distribution is bounded. The lower edge mattered. |
| Error has genuine Gaussian tails | Even a Poisson count of identical payments fails the exact equality for a nonzero signal with lower edge zero. A steady extra payment can restore equality if the lower edge moves. |
| The brighter law need only have a larger mean | [Continuously varying payments](justadd.md#the-assumptions-each-matter) can pass. Verify the full distributional doubling rule. |
| We accept a small measured loss | Distinct sizes can hide in extremely rare overlaps. Exact equality does not come with a uniform detection threshold. |

### A second route with a quantitative answer

If a separate instrument accurately flags empty pulses, [compare the same amplitude change in darkness and on bright light](equalchange.md). There is a stronger independence assumption here, including arbitrarily fine subdivisions. At the bright end there is also an asymptotic limit. With finite positive variance and continuous readout noise, the two endpoint overlaps agree exactly for one Poisson payment size. Small differences bound the mean squared cost of approximating the amount by one such law. The [figure](equalchange.png) shows how the blank indicator affects the result.

### Where this leaves the physical proposal

One [wave history](what-one-delay-fixes.md) gives a continuous action through a minimum over fillings. A [mixer condition](threescores.md) can supply addition in intensity. Neither currently supplies the equality of angles after throwing information away. That is the next physical question.

Conventional coherent counting with fixed conversion already gives the Poisson probabilities. A programmed classical source can give exactly the same readout. The geometric comparison gains a way of identifying an unknown distribution from a property of the measurements. It has more premises than the conventional prediction when the detector law is already known. It does not set the size in units of action, select a detector on an individual trial, or establish a shorter path through time.
