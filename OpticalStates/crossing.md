# The crossing rule

[Theorem](crossing-proof.md) · [Literature](crossing-protocol.md) · [Reproduction](crossing-check.md)

A source can prepare points on a disk. Two readers have calibrated dials that measure projections in a plane. For each pure input, the visible measurements leave an interval of possibilities for **one** missing correlation. Can the whole family come from a single quantum device?

1. Draw a chord between two pure inputs. At every point on the chord mix their intervals in the same proportions as the inputs.
2. Draw another chord. Where the chords cross, compare the two intervals.
3. If they are disjoint, the proposed device is impossible. **If they overlap at every crossing, a quantum device exists**, under the stated assumptions.

![A crossing away from the center detects the gap, but sampling four points at a different orientation can miss it](crossing.png)

Why does this work? A consistent missing coordinate has to be a tilted plane above the disk. Three distinct rim points always admit a plane. A fourth can make that impossible. A theorem about intersecting convex sets says that, for this problem, every failure already shows up with four. And a second theorem turns an allowed plane into a quantum channel.

The [worked example](oneslot.md) fails even at the center. Turning the four preparations by about 33 degrees hides that particular failure. A test that passes on a finite grid needs further justification before it describes a continuous circle.

This is an exact geometric way of recognizing a class of quantum experiments. It uses trusted qubit measurements and joint state positivity to draw the intervals. It does not explain the physical origin of those assumptions.
