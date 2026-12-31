# 56A · A fair choice and a balanced mixer

[Proof](oneanglelaw-proof.md) · [Checks](oneanglelaw-check.md) · [Literature and protocol](oneanglelaw-protocol.md)

Imagine a source that tosses a coin. On heads it sends a wave along the first path. On tails it sends the balanced combination of the other two paths. Listen for one event, say a mark at the first detector.

Now put a balanced mixer between the two possible wave shapes before the toss, so the coin selects their normalized sum or their normalized difference. Does the event rate change?

* Squared projections give one half either way. The first recipe gives certainty half the time. The second gives a half chance every time.
* If probabilities are proportional to fourth powers of the three amplitudes, the first recipe still gives one half. For the second the three powers entering the normalization are $1/4,1/16,1/16$. The first detector now gets **two thirds**.

![Two preparation recipes distinguish fourth powers from squares. Higher even harmonics have a nonzero cost in the mixture comparison.](oneanglelaw.png)

**One mixing angle suffices if the comparison holds for every perpendicular pair of real unit inputs in three or more dimensions.** Then every event probability is a quadratic form in the input components. A small typical error also limits the typical deviation from that rule. A single exceptional input can still fool a test on random pairs.

In conventional quantum mechanics both recipes have the same density matrix. In classical optics both have the same second moments. The short calculation in either theory is to expand the two squares and cancel the cross terms. Here we run the logic backwards.

This exchanges a probability formula for a testable rule about fair mixtures. It assumes the very existence of reproducible event probabilities. It does not explain what makes a mark. The [fewest coordinates argument](leastpairs.md) still needs additional assumptions to recover complex phase.
