# 42D · Can better tuning rescue a single chamber?

**For some pairs of photons, even perfect advance information cannot remove the cubic loss.** If the allowed product of pulse duration and bandwidth doubles, the worst-case probability of catching both in one static chamber falls on the scale of a factor of eight. This is an asymptotic statement. The multiplier for a particular pulse can vary greatly.

![The pitch of the earlier packet rises, and the later packet has constant lower pitch. A chamber tuned to the early center loses double storage faster when the sweep comes first.](earlychirp.png)

## Why the order matters

Imagine the first photon arriving as a note that sweeps upward. The second arrives later at a steady, lower pitch. The chamber has one pitch for the entire launch.

Tune high and the chamber briefly resonates with part of the early sweep. The second note is far off resonance. Tune low and almost nothing from the first note is left by the time the second arrives. Making the chamber broad enough to hear both makes it forget the first more quickly. Changing its stop time cannot undo this tradeoff.

When the steady note comes first, the chamber can build up a stronger response before it waits. The comparison on the right uses the central pitch of the first note in each case. The [proof](earlychirp-proof.md) covers every static setting, including ones outside the plotted range.

## What we learned about geometry

The two photons can occupy a perfectly specified pure state. This loss concerns the shape of the waves the instrument can accept. A broadband splitter avoids the need to hold both until the same moment. A receiver that actively changes during a launch is also a different problem.

We used an ideal pair of finite-duration pulses to make the timing clear, then bounded the change needed to exclude negative frequencies. The physical model has weak tails. The calculation uses conventional propagation, with no new motion of light through spacetime.

[Proof](earlychirp-proof.md) · [Checks and proposed experiment](earlychirp-check.md) · [Prior work](earlychirp-protocol.md) · [Index](README.md)
