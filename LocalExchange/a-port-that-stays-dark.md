# A port that stays dark

[One pulse](../ONE_PULSE.md) · [Previous guide](does-the-dial-see-steps.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**If a signal can take only whole steps, could we build an output where no signal should ever appear?** Yes, for a known finite range. Whether that output makes a useful experiment depends on how bright it becomes between steps.

### The smallest experiment

Suppose a device changes a wave's frequency by anywhere from zero to one calibrated unit. Split a probe along three paths. Give them waits of zero, a quarter-cycle and a half-cycle. Put 29.29% of the input intensity in each outer path and 41.42% in the middle, with the exact settings below. Adjust the reference phases so the two outer arrows align and the center arrow points backwards at the halfway input. Recombine into one monitored port with the same mixing weights.

At zero and at one unit, the outer arrows sit 45 degrees to either side of their average. They are just far enough apart that their sum cancels the middle arrow. Halfway between, they point together and the middle arrow leaves a small remainder. The predicted probability is about 2.94%. In 101 ideal independent launches of a halfway signal there is over a 95% chance of seeing the event at least once.

The conventional calculation uses three amplitudes. With $a=1/\sqrt2$, the two outer weights are each $1/[2(1+a)]$ and the middle weight is $a/(1+a)$. The squared amplitude is
$$
 \left(\frac{\cos(\pi(x-1/2)/2)-a}{1+a}\right)^2 .
$$
This prediction needs an independently known unit and a coherent readout. It can be checked as a relative intensity with classical waves. Interpreting it as a fraction of launches needs a rule for individual records.

### Can more paths help?

![A five-path experiment and the decline in sensitivity with increasing range](darkdial.png)

[The path calculation](darkdial.md) shows that extending the range up to three units requires at least five distinct waits. The optimized paths improve on equal spacing. At the same half-cycle limit the worst halfway input now takes 6,045 ideal launches for 95% detection. Up to seven units, even the optimum needs over thirteen million. Small phase errors can then imitate the signal. Even assuming perfect control of the instrument, a whole step beyond the calibrated ceiling can also trigger the output.

### Which way did the arrow turn?

The [earlier short-wait comparison](shortangles.md) used a cosine. That records the same value clockwise or counterclockwise. Moving the reference by a quarter-turn reveals the other component. For a particular seven-unit pair of distributions, the probability difference then jumps from 61 per million to about 162,000 per million if the direction is known. Randomly reversing the shift on every launch erases that improvement. [The control comparison](phasewidth.md) puts an exact bound on the contrast in that case.

The best average contrast and an output that is exactly silent on integers are two different design goals. Which one to use depends on whether the experimenter knows two specific candidate distributions or wants to challenge **every** integer distribution in the range.

### What the geometry explains

Elapsed time times frequency difference determines the angle. The arrangement of those angles explains the cancellations and predicts the launch cost. It leaves open why any physical shifts should come in steps, how to turn a frequency change into an amount of action, and how a persistent detector record forms. A boundary representation that retains relative phases can describe the same interference. None of these results requires a shorter light path in spacetime.

The parallel-path optimum uses one exposure to the shift. The next test allows the paths to mix during the exposure. That changes the physical controls while keeping the available rotation fixed.
