# A wave that stays on the right half of the dial

[Proof](halfwave-proof.md) · [Checks](halfwave-check.md) · [Literature and protocol](halfwave-protocol.md)

Imagine a dial reading that can be wrong by almost a quarter turn, but never more. Once someone tells you the line that carried the signal, the reading still picks the correct end. This is enough to answer **any** later sign question.

![A semicircle of allowed phase errors and convergence as harmonics are restored](halfwave.png)

A simple wave does this exactly. Take a cosine. Keep the positive arch and replace the other half by zero. Normalize the result. Its square is the distribution of the dial reading relative to the true direction.

This wave uses infinitely many angular harmonics, yet their mean absolute order is only **0.70264**. No single launch needs to carry an infinite count in the proposed state. The distribution has no fixed upper limit. The [finite-count obstruction](howmany.md) therefore cannot be extended simply by replacing the largest count with the mean.

There is a substantial price. The measurement must compare different total photon numbers against an outside phase standard. When the clock travels inside the optical budget and its common phase is forgotten, every fixed count sector again faces the finite-count obstruction. The figure just quoted concerns the signal alone. This is a counterexample in an ideal measurement model.
