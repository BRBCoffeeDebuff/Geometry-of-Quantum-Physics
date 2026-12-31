# Where did the evenly spaced levels come from?

[Proof](foldclock-proof.md) · [Checks](foldclock-check.md) · [Literature and protocol](foldclock-protocol.md)

Ask a clock for its position on a dial without telling it which revolution matters. The clock may be a wave with a whole continuum of frequencies. Does the theory have to assume an evenly spaced set of energies before it can predict the best possible accuracy?

For this task the answer is **no**. Give the clock any spectrum above a floor, let the number of hidden cycles grow and ask for the position among a list revealed late. The best possible accuracy converges to exactly the [same curve](clockarc.md) as for equally spaced levels. A fixed clock that actually attains this ideal in the limit must use only frequencies at integer multiples of the dial frequency above the specified floor.

![A near match works briefly and a continuous spectrum has a lower effective cost when projected onto clock orders](foldclock.png)

The reason is that a question which repeats every turn compares frequencies separated by whole numbers of turns. Components between the marks still cost energy. Over many hidden turns some of that energy cannot improve the best possible answer. In a calculation one can sort the frequencies into bands and represent the record on a ladder, with a controlled error at the two ends of the time interval.

The qualification about the ends matters. A clock 0.3% too slow seems nearly perfect at following one cycle of the target fringe. Its first harmonic nearly disappears over 1,024 hidden cycles. Rounding its frequency down at the start would erase the initial agreement.

The spacing here comes from the period **we chose to ask about** and the requirement of optimal performance. A device can work less well with a continuous spectrum. This result supplies no reason for a detector to deposit a universal quantum of action.
