# How dark is dark enough?

[Proof](softloop-proof.md) · [Checks](softloop-check.md) · [Literature and protocol](softloop-protocol.md)

The [three-lamp argument](hexloop.md) used perfect darkness. A laboratory can count wrong answers, but even a long clean run cannot prove that an error was impossible. Can a measured error rate still tell us how fast the state had to change?

Yes, if the preparation varies continuously with finite mean squared speed. A narrow interval of mistakes might be missed by most trials, yet squeezing the mistake into a small angle also costs speed. Counting that cost makes the estimate stronger.

![Three bounds with imperfect answers and an example of a narrow missed problem](softloop.png)

A guarantee at **every** direction below about 0.0545% error still forces more change than the ideal four-lamp minimum. If only the average is bounded, a sufficient target is much harder, about 2.37 wrong answers per million. A conservative 95% check would require about 1.27 million independent uniformly sampled trials with zero mistakes.

These are sufficient bounds. They do not identify the smallest possible experiment. The quantity being constrained is a dimensionless change of state per turn, with no claim about the amount deposited in a detector.
