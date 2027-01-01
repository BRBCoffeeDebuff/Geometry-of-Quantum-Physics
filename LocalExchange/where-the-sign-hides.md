# Where can a detector hide a sign?

[End-to-end plan](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us) · [One pulse](../ONE_PULSE.md) · [Research record](README.md#research-record) · [Previous guide](comparing-two-meters.md)

**The simplest experiment in this group uses a quarter-turn.** Prepare a memory with three levels. A turn of the dial rotates the middle amplitude once and the highest amplitude twice. An ordinary intensity reading of each level cannot see this change. Recombine the amplitudes and record whether one chosen output is bright.

Try four dial settings in random order. Keep every attempt. The difference between opposite pairs of readings picks out the part of the response that cycles twice in one turn. If that part is present, where does it come from?

![Three preparations agree before exchanging partners. After an independent exchange only one keeps the second harmonic.](swapsupply.png)

## A failure that survived every angle

Imagine the highest amplitude has its sign changed on half the preparations. Save the sign in the device that supplied the energy. The memory taken alone now has zero coherence between its lowest and highest levels. But the reader can consult the sign and reverse the change. [Even scanning the phases of the memory and its supply independently](swapsupply.md) gives the exact same readings as a coherent memory for **every pair of angles**.

The simplest control is to disconnect the old supply and insert an independent one. To preserve the original supply statistics, exchange supplies between two genuinely independent preparations. Run the phase test on one new pair. If both preparations use the same random sign, the control fails. That failure is included in the simulation.

For a stable instrument with access only to the memory and independent partner, let $p_0,p_1,p_2,p_3$ be the four fractions of positive readings. Twice the absolute value of $(p_0-p_1+p_2-p_3)/4$ is a lower limit on the normalized coherence between the outer levels. This comparison does not require knowing the response matrix of the instrument. A negative result could mean that it is insensitive to the phase.

If an isolated local operation is already calibrated, one [specific middle reading](endcoherence.md) after a reflection can do more. A true middle probability of 80% requires at least 44% of the largest possible outer coherence. A joint operation can give 100% even at sharp total energy. The local restriction is essential.

## How much independent equipment does the control require?

![False signals decrease in steps as more auxiliary energy becomes available.](flagbudget.png)

For a three-level supply, a [one-use replacement procedure](flagbudget.md) using an auxiliary with the energy range of one gap can cut the worst false signal from .50 to .25. No alternative conserving intervention at this range can do better under the same assumptions. With both gaps available it can eliminate the false signal. The used auxiliary must be kept away from the reader. It also stores information about the original input. Reusing it without reset is an open problem for this design.

## What geometry explained

A separate result concerns **two labels measured in sequence**. If the two marking operations are sharp projections, the [allowed region](repeatrange.md) follows from adding the amplitudes for the other histories that give each final answer. For three labels and a 60% minus exit in the coherent comparison, the later repetition probability lies between 4% and 20%. Every point in that interval can occur. Blurring even one measurement can invalidate the bound.

There is also a [late choice](latemirror.md) that requires no particular rule for how the labels were written. Keep both labels in controllable memories. Choose whether to reflect the first about the equal superposition before comparing it with the second. With three labels and 98% agreement after reflection, an outside reader could have guessed the first direct label at most 58.58% of the time, even given the second. That number follows from the angle between two subspaces.

These are different experiments. A stored, macroscopically amplified click may no longer allow the late choice. The calculations do not establish that a physical detector retains coherent access to its records.

## End-to-end verdict

The geometry earns its place when it predicts an entire range of sequential responses from one interference measurement. For storage limits the simpler argument is energy accounting. For the full optical theory we still assume the state space, phase controls, the rule connecting amplitudes to recorded frequencies, and independent calibrations. A route through a [time history or a moving boundary](light-on-an-expanding-sphere.md) has not supplied those missing rules. We have no experiment here distinguishing the account from conventional quantum mechanics and no derivation of a universal amount per irreversible event.

All numbers on these pages are calculations or simulations. The smallest informative next challenge is to replace the one-use auxiliary by a finite device required to keep working and account for the old signs.
