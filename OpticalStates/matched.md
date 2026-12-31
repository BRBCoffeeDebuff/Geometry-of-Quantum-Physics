# 39T · Send and listen with the same shape

[Short guide](one-signal.md) · [Prior work and controls](matched-protocol.md) · [Proof](matched-proof.md) · [Bounds](matched-bounds.md) · [Test](matched-check.md)

**Where the pulse begins and ends matters.** Imagine sending one signed number on a flash of light. You know when the receiver will start listening and when it must stop. You can choose both how strongly to push at each instant and how heavily the receiver will count each instant. Which two curves should you draw?

In the model studied here, **draw just one**. Start at zero, push one way for half the time, reverse with the same shape and finish at zero. Use that same curve to weight the meter reading. A simple cubic curve gets within 0.55% of the most information possible at the chosen meter energy.

![Two equal-energy pulses change places. The ramp carries more action in total. The cubic is easier to measure inside the allotted time, even if the ramp gets a perfect instrument.](matched.png)

## Why the order changes

Consider a straight ramp that jumps from zero to a negative value, rises steadily and jumps back to zero. Compare it with the rounded pulse in the picture. Both have zero signed area. Give them equal duration and energy. The ramp carries **more total action**, which makes it better for measuring this number if we can use the whole optical mode.

A receiver confined to the pulse misses some of that advantage. The field fluctuates even in quiet time, and the fluctuations on the two sides of the deadline are correlated. A weight that starts or stops abruptly also makes the meter disturb the field more. The rounded pulse is easier to read in time. It wins even if we give the ramp an ideal timed receiver and make the rounded pulse pay for a real interaction.

## The time sheet

Draw the measuring curve along the edge of a sheet. Hold the rest of the edge at zero. Let the sheet settle into the smoothest filling, minimizing the sum of squared slopes across the sheet. The cost of this filling tells us how much vacuum noise the meter hears. There is an extra cost for how quickly the curve changes along the edge. Letting the meter send more energy into the line can reduce this second cost.

Now choose how much energy goes to the source and how much goes to the measurement. For a specified precision the two choices reduce to [one minimum](matched-proof.md#4-one-curve-and-one-budget). This is a geometric explanation for a matching problem. The sheet encodes a time history. There is no evidence here that light travels across its interior.

## An example and a limit

Measure energies in $\hbar/\tau$ for a pulse of duration $\tau$. Give the source 70 units at full strength and the meter 10.5. The rounded pulse transmits enough information for [the five-bit controller](replycost.md) to meet its average accuracy requirement for every allowed number. With the ramp, even a perfect timed Gaussian reading fails at this source energy. The number is a message about a separately specified task. Changing the physical wave whose action we want to reduce would change that task.

With only one unit for the meter, a sine wave beats this cubic. Even the best curve changes when we change the meter budget. The exact calculation uses conventional coherent light, an external clock, a calibrated field and quantum uncertainty. A classical line with the same noise and response would give the same reading. We have explained a choice of shape. We have yet to explain the existence of a fixed action unit or a particular recorded outcome.
