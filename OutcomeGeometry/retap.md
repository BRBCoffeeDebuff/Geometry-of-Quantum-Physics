# 35R · Divide one output again

[Proof and measurement assumptions](retap-proof.md) · [Tests and numerical limitations](retap-check.md) · [Research plan](../RESEARCH_PLAN.md)

Suppose a splitter gives one arm 30% of the power on average. Does it give that arm a little on every launch, or everything on 30% of launches?

**One more split can answer this for a pulse carrying one calibrated unit.** The answer needs two physical assumptions. A monitor must have the same chance of silence for a given energy even after earlier splits. And sending the same fraction into the monitor must give the same quiet probability whichever route we use.

## How a quiet output probes energy

Use light of one color. [Calibrate a filter](quiet.md) so the chance that its rejected output is quiet equals the fraction left raised to the power of the incoming energy in calibrated units. This law comes from how quiet filters combine, with a common response to energy. A fractional energy is allowed in the power.

Split the light first. Send some of one output to the monitor. Or go straight to the monitor with a weaker tap of the same overall strength. In a balanced first split and a tap taking three quarters of that branch, this sends $3/8$ of the original power into the monitor.

For one incoming unit, the direct route is quiet $5/8$ of the time. On the two-step route an even spread of half a unit into each output would give $\sqrt{1/4}=1/2$. Here is the crucial fact. **Every partial sharing puts the quiet probability below the straight line between the two endpoint choices.** If the mean split is known, matching the direct result forces all the energy to one side on each launch. The same argument gives a 30% chance at a 30% splitter. It uses the calibrated power, which still has to come from somewhere.

## Does this scale to larger pulses?

The [finite result](retap-proof.md) is stronger. If each total is at most four units, eight tap settings suffice in the ideal model, with the comparisons made at each total. The only possible totals are zero through four in whole steps. For a given total the allocation has the familiar binomial law. We used neither a special coherent source nor a presumption that the readings are integers.

![Left, a second tap exposes an altered division of three units. Right, exact impossibility for fractional totals can be very hard to detect at finite precision.](retap.png)

[The earlier counterexample](quiet.md#the-trap) gives one and a half to each side when a total of three is shared at balance. The second tap now sees a quiet rate of 22.07% instead of 24.41%. [A comparison with 30,291 independent launches](retap-check.md) separates these two preparations and response rules at the stated precision. The right plot gives a warning. Some other wrong models can get within billionths on these particular settings.

## What is doing the work?

A common law of silence and its independence from the path into the filter are powerful physical premises. They rule out a meter with memory. We use genuine energy and keep the entire trial record. Calling an inefficient counter silent whenever it misses a pulse could defeat the argument.

Standard optics gives the allocation directly from the expansion of an input creation operator over two outputs. A classical device allocating identical tokens with independent coins also works. The calculation explains how one set of geometric attenuation comparisons can constrain both amount and recipient. It leaves the size of the action scale, the individual random choice, and the origin of a persistent report unexplained.
