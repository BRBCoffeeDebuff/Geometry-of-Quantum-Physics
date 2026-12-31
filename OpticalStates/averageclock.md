# Can a clock tell whether each pulse carried the same energy?

[Research plan](../RESEARCH_PLAN.md) · [Prior work](averageclock-protocol.md) · [Proof](averageclock-proof.md) · [Data and instrument](averageclock-check.md)

Averages can hide a lot. Suppose an independent power balance puts the average energy of each pulse at or below a target. Some pulses could carry much more. Is there a simple way to check for that?

Let a little reference clock take two routes. On one it turns in proportion to the total stored energy. On the other it gets the turn expected at the target. Bring the routes together and watch the output that should stay dark.

**Choose less than one turn at the target.** Every pulse below target now has a positive chance of lighting the dark output. Higher energies can wrap around the circle unnoticed, but an average at or below target requires those excesses to be paid for by shortfalls. If the output has exactly zero probability of lighting, the total energy must equal the target with certainty.

![The cost of a shortfall and the best way a mixture can hide it. At one full turn the guarantee disappears.](averageclock.png)

## Why a full turn fails

A blank pulse and a pulse with twice the target energy both return the clock to the starting position after a full turn. An equal mixture has the right mean and every pulse is wrong. Reducing the delay makes the blank visible. This reverses the advice for [an absorber with two acceptable endpoints](oneclock.md), where we wanted both empty and full to pass.

With a mean allowed to run 1% above target, ask whether the **average size of the error**, ignoring its sign, is at least 20% of target. The best fixed delay for this comparison is about 0.697 of a turn. Even the hardest allowed distribution then lights the output at least 4.0478% of the time. A [proposed 162-launch test](averageclock-check.md) compares that class against perfectly fixed energy.

## What this adds to the geometry

The [shortest-arc argument](during.md) assumed a known energy budget. One clock and a mean bound can check a stationary preparation. To use the result during motion we must still show that the dynamics preserve that energy sector. We need an independent energy zero, a real way to apply the relative phase, and the conversion between energy and time. There is no deduction here of the size of one quantum or of a ladder of equally spaced energies.
