# 41A · One pulse without a fixed clock

[Earlier ring argument](quiet.md) · [Prior work](onepole-protocol.md) · [Proof](onepole-proof.md) · [Checks and proposed experiment](onepole-check.md)

Start with filled electron channels. Change how the channels mix as time passes. We want a signal that an ideal observer can always tell apart from doing nothing. The last argument priced a change by counting energy steps on a ring. On an open time line there is no lowest positive frequency. Making a pulse slower can reduce its energy without limit.

There is another price that survives stretching the clock. Write the history of the mixer along the edge of a disk. For each real and imaginary component, fill the inside as a temperature map would settle with those values held at the rim. Add up the squared slopes. After normalization, **the cost of this sheet is the mean number of particles lifted above the filled edge**. The drive as a whole loses no particles, so the same number counts vacancies below it.

## What the cheapest signal looks like

If the signal must be perfectly distinguishable, it must disturb the filled state. One particle and one vacancy suffice. The surprising restriction is on their time shapes. For a local mixer of determinant one, both must have **the same center and width**. In suitable fixed channel directions one phase turns forward, the other backward. Their phase speed follows a Lorentzian, a bell with long tails proportional to the inverse square of time. The center, width and channel directions are still free.

The [single-channel pulse](../Receivers/leviton.md) is established electron physics. Here we start without specifying how many of the available channels should take part. Two perpendicular combinations emerge. Letting the determinant phase vary can give the particle and the vacancy different clocks. That breaks the stronger claim that their clocks always agree.

![One smooth and one finite phase turn, the harmonic stretching costs and the interval of predicted extra excitations.](onepole.png)

## Why the tails matter

Switching off completely outside a time interval makes exact optimality impossible for a nonzero signal. The orange drive still moves **exactly one net charge**. It completes its turn between minus one and plus one pulse width. On at least 10.2% of ideal trials there is also at least one extra particle or vacancy of the wrong sign in the two channels. Counting only net charge misses this effect. The full drive gives zero such events.

The difference between zero and an arbitrarily small excess matters mathematically. A family of strictly finite drives can approach the minimum even with a fixed deadline by narrowing the central pulse. This costs ever more energy. The example in the graph gives a measurable target for a particular shape, with no universal error floor for all finite drives.

## What this explains

The same harmonic extension used for [wave history distance](../ActionScale/boundary.md) now gives a count in a specified fermion model. Geometry organizes the shape and the scale freedom of the least disturbing signal. Conventional scattering theory gives the count by two projections on occupied and unoccupied states. Each account requires the filled sea, exclusion, a prescribed local coupling, a choice to minimize this count and the usual quantum readout. The sheet is reconstructed from boundary data. Its depth is a smoothing scale. This calculation supplies neither the physical value of an action quantum nor evidence that a light ray travels through an additional dimension.
