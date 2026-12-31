# 45V · Can the drawing tell us how to set a detector?

[Plan](../RESEARCH_PLAN.md) · [Literature](matchcost-protocol.md) · [Derivation](matchcost-proof.md) · [Experiment and failures](matchcost-check.md)

**Yes, for a test of a particular wave model.** The two random phase controls in the [last experiment](onewatch.md) can both go. A distance between light histories now fixes a setting on a third detector. We do not need the strength of the pulse, even on average.

Send the same kind of preparation into one of four routes, at random.

1. Send the whole pulse left and record how often the left counter fires.
2. Do the same on the right. Call the average of these two rates $r$.
3. Divide it equally and count the fraction $C$ of launches on which both fire.
4. Send it instead to a trusted weak counter and record its click fraction $M$.

## Draw a square

The axes are the field amplitudes at the two receivers, for one matched pulse shape. A full pulse has height one. Half power gives height $1/\sqrt2$. The balanced pair is on a quarter circle.

Imagine what the receivers would see if each got a full copy. That point is at the far corner of the square. This is a calculation. We never duplicate an unknown pulse or actually use twice its energy.

![Two amplitudes of the balanced pair and the hypothetical full pair. The squared gap sets a monitor efficiency. A split photon can give a full rate above the coherent-wave limit.](matchcost.png)

The orange segment has squared length
$$
 (1-1/\sqrt2)^2+(1-1/\sqrt2)^2=3-2\sqrt2\simeq .171573 .
$$
Set the total detection efficiency of the weak counter to cover that fraction of the incoming action. Use 18–19% for a small alignment margin. For arbitrary pulse shapes the [minimum cost of a surface whose edge is the signal in time](route.md) gives the same ratio if the waveforms match.

## Why that works

At the imaginary corner, if each counter fires on 80% of its trials, they must fire together on at least 60%. Two sets each occupying 80% of the same list overlap by at least that much. This uses the physical assumption that each counter sees only its own pulse and its part of any shared memory.

If the two pairs of light histories are hard to tell apart, the double rate cannot suddenly drop to zero at balance. The weak counter measures enough of the difference to limit the drop. For any mixture of coherent pulses under [the stated assumptions](matchcost-proof.md), a simple bound is
$$
 \boxed{r\le 1/2+C+M}.
$$
The [more precise version](matchcost-proof.md) gives $r\le(1+M)/2$ for zero doubles. For $M=.18$ that is **59%**. A genuine single photon with ordinary loss can have $r=.80$, $M=.18$ and $C=0$. Its joint input changes the argument.

These bounds survive receivers that start entangled. They require the complete optical differences, including phase and timing, to be covered by the monitor. A [sign reversal](matchcost-check.md) can otherwise make a coherent wave fail the test.

**Simplicity assessment.** A diagram and a probability inequality have replaced an optimization over excitation numbers. The action calibration cancels in this particular ratio. The link between a difference wave and the distinguishability of two preparations still uses quantum optics. We have not derived that link, an indivisible amount of action or the occurrence of a particular record.
