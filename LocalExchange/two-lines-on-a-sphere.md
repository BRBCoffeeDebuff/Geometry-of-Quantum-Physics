# Can two lights prove a perfect exchange?

[One pulse](../ONE_PULSE.md) · [Previous guide](where-energy-goes.md) · [Research plan](../RESEARCH_PLAN.md) · [Reproduction](README.md#replay)

Put a lamp on each of two oscillators. Each lamp comes on when its oscillator holds more than one unit of action. Prepare 1.2 in the first, .4 in the second. After the interaction the lamps have exchanged places. How much has the second oscillator received?

It could now hold 1.2, leaving .4 in the first. It could hold 1.1, leaving .5. Conservation and the two lights allow both. **The answer depends on what you know about the interaction.**

## What the sphere adds

Hold the total at 1.6. Draw a sphere with all the action in the first oscillator at the north pole and all in the second at the south pole. Moving down moves action from the first to the second. Moving around a latitude changes their relative phase. Advancing both phases by the same amount leaves the point alone.

![Two threshold circles divide a sphere into three regions. An exchange rotates the sphere through half a turn.](onefixedcoupling-sphere.png)

A pair of on/off readings locates a region. Now imagine one fixed interaction that exchanges the readings at one common time for every starting point, on spheres spanning a whole interval of totals. Continuity forces the upper boundary circle to go to the lower one. Doing it twice brings the upper circle back. A second conserved quantity, the energy function driving the interaction, limits where each point can land.

For one time-independent **polynomial** energy function of the four real wave components, these returns force a common period for the relative motion. The area of each sphere, measured using action and angle, fixes how far the energy function can vary on it. Higher polynomial powers would grow too quickly unless they do nothing to the relative motion. What remains is an ordinary linear mixer and a possible common change of phase.

In this idealized case the answer really is 1.2. The result uses all phases, a range of totals and the exact functional form of the interaction. [Read the argument and the hypotheses](onefixedcoupling.md).

## What defeats it

Keep the same lamps. Before exchanging the waves, smoothly rearrange the amplitudes within the indicated regions. Undo that rearrangement after exchange. The lamps give the expected answers throughout the test of input and final labels. The amount received can be different.

![A diagonal gives perfect action transfer. A nonlinear change of coordinates keeps the observed labels with different actual actions.](onefixedcoupling.png)

The example on the right can even be implemented by one fixed analytic interaction. And a polynomial with enough terms can match it to any desired accuracy on a finite operating range. This is why the exact theorem needs a separate experimental analysis. A nearly perfect score alone gives no comparable guarantee across all degrees.

## A measurement worth doing

On a pair of resonant wave modes retain analog input and output readings. Compare each matched pair twice, shifting the scale divisions independently in the two comparisons. Count the trials in which both shifted scales detect a difference. If the original bins always agree, this fraction estimates the mean squared transfer error in squared bin widths. The [two-offset method](betweenlines-protocol.md) is established prior work.

| What can be checked? | What it buys under the stated assumptions |
|---|---|
| [Both fixed displays always agree](betweenlines.md) | Smooth conservative motion can still approach 40.82% of a bin width root mean square for uniform actions and phases. |
| [The response gain is at most three](boundedresponse.md) | For a preselected interior pair with correct neighboring labels the ceiling falls to 27.22%. |
| [Every phase and a range of totals obey one fixed polynomial model](onefixedcoupling.md) | Exact exchange of the two threshold labels forces exact exchange of the actions. |
| [Two independent offsets on each pair](betweenlines.md#how-to-reveal-it) | A direct estimate of the error without fitting a polynomial. A digital record alone lacks this information. |

Each simulated comparison preserves its own preparation and readout. The percentages in the first two rows concern uniform cells. They are not estimates of the errors in the sphere example.

## What this changes for quantum physics

The useful geometry here is the space of relative wave states. It removes a hypothesis about the mixer in one exact mathematical model. It adds no shorter physical route for light and implies no extra coordinate of spacetime. Storing a description on a boundary would still require specifying which interactions and readouts are physically possible.

The strongest negative result is that **perfect continuous exchange also passes the test**. Neither threshold readings nor a vanishing analog transfer error can establish an elementary unit of action. A complete account still needs the source, a physical mechanism for the spacing, and an explanation of why one stable record occurs. The next useful step is to bound how well a physically calibrated interaction of limited complexity could imitate these results on finitely many preparations.
