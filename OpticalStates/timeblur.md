# 59M · Which clocks lose the timing clue?

[Proof](timeblur-proof.md) · [Checks](timeblur-check.md) · [Literature and protocol](timeblur-protocol.md)

The [rotating meter](firstlabel.md) allows just one path to win on each tick. A clock that runs a second late still identifies every winner. A clock that adds a fresh random delay on each launch can lose that ability.

A clock with a fixed spread eventually mixes many neighboring ticks. For three paths with a declaration on half the launches, the discrepancy from path-independent timing starts at **1/3**. Spread each stamp uniformly across the next quarter of the observation time. With 3,072 ticks the discrepancy is **0.000145**. If one stamp in five is instead exact, it remains **0.06678**.

![The surviving discrepancy depends on whether any part of the clock stays exact](timeblur.png)

Here discrepancy means the largest difference in probability of any joint time-and-label event between the rotating schedule and independent labels with the same dates. We retain all launches, including those with no label and stamps pushed past the end of the run.

The proof covers every fixed delay distribution with an ordinary probability density. Some mathematical clocks can retain information even without a single point of positive probability. The exact result concerns access to a real-valued timestamp. Finite electronics and subsequent rounding can lose still more.

This answers a question about **reading** time. Whether the controller can physically create the fast pattern is a different question.
