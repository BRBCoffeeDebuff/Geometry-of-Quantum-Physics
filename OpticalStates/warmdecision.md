# 47N · Can a warm pulse write a certain sign?

[Plan](../RESEARCH_PLAN.md) · [Prior work](warmdecision-protocol.md) · [Proof](warmdecision-proof.md) · [Numerics and test](warmdecision-check.md)

Imagine the transmitter sends either a plus wave or a minus wave. We can ask it to repeat the same sign. Each time, fresh thermal noise accompanies the wave. Can the receiver keep asking until it is **certain**?

No finite announcement can be guaranteed correct in this model. Any possible reading with one sign can also occur with the other. More readings can make an error extremely unlikely. Even a receiver with quantum memory and an adaptive stopping rule must pay a minimum price for that confidence.

For 1% error or less in each direction, the expected difference energy must be at least **4.503 thermal energy units** under either sign. With opposite displacements that is at least 1.126 units of signal energy actually added per branch. This accounting excludes the receiver's own energy, its memory and its reference wave.

![Fixed and adaptive receivers at several confidence targets, and the cost of waiting for more counts](warmdecision.png)

## A receiver that can fail quietly

First estimate the sign from a weak pulse. Ask for a second pulse and mix in a reference that would exactly cancel the signal if the first guess was wrong. Count excitations. Accept the guess if there are enough counts, otherwise start again. At zero temperature, even one count after cancellation can certify a correct guess under ideal conditions. At positive temperature a perfectly canceled signal still leaves noise.

In one example a single count leads to a wrong sign on 3.19% of starts. Requiring two or more brings that down to 0.486%. Requiring three brings it down further, but about one in a hundred trials still needs an answer after five rounds. Those starts matter.

At moderate accuracy it can be cheaper to keep measuring the signed wave until the evidence reaches a chosen level. The amount of useful evidence in such readings is precisely the [free-edge surface cost](warmstrip.md) with a known factor. A counter can do better at very high accuracy, at a price in reference control and measurement assumptions.

## What has actually been explained?

We started with a definite but unknown sign. If the initial source is coherent, quantum measurement theory supplies the record probabilities. The calculation cannot pick a sign for the universe, explain a stable memory, or derive the individual counts used to verify a guess. It does show why a detector's background preparation matters even if the wave geometry is known exactly.
