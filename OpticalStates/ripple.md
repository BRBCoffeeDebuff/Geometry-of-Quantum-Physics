# 42W · A nearly flat surface can conceal a ladder of frequencies

[Plan](../RESEARCH_PLAN.md) · [Earlier results](ripple-protocol.md) · [Proof](ripple-proof.md) · [Precision and tests](ripple-check.md)

Stretching a signal to twice its width leaves space for a repeating pattern. In [42V](doubler.md) even a 30% variation between octaves was possible. Add just the requirement that reflected pulses give nonnegative squared lengths, with the sign appropriate to a time derivative. How much variation can remain?

**At most 2.620 parts per million** of the logarithmic mean, after dividing the boundary spectrum by frequency. This bound is sharp. It controls the cost of every test shape once one common normalization is fixed. It requires exact doubling on the entire line. It is a theorem about an auxiliary time description.

![At most a few parts per million of variation on the boundary can correspond to an entire octave of reconstructed weight in one frequency](ripple.png)

On the right, divide an octave into sixteen equal steps on a logarithmic scale. The gray distribution spreads its weight equally. The orange one puts all its weight at the start of the octave. Repeat at every octave in both directions. The weight plotted here compensates for the known frequency factors in the [reconstruction](ripple-proof.md). It is not a photon histogram.

On the left, see how similar their boundary costs are. Each possible frequency contributes a broad smooth profile to that cost. Positivity lets us add these profiles but forbids cancellations with negative weights. The contributions from neighboring octaves fill in almost the entire gap between them. The largest possible ripple occurs when each octave concentrates its weight at exactly one corresponding point.

## What this changes for geometry

The familiar smooth sheet predicts the boundary minimum to striking accuracy under these assumptions. A sheet with layers that change with depth can give a slightly different minimum. The difference can be tiny even when the implied physical frequency distributions are utterly different. In the ideal model an exact boundary spectrum determines the underlying measure. At finite precision the inversion can be extremely unstable.

The [bounded comparison](ripple-check.md) would require about 63 trillion independent trials per setting under a conservative zero-bias guarantee. With the previously allowed calibration error, it cannot work. If the reconstructed frequencies are physically accessible, look for their gaps directly. A discrete ladder fails the usual decay of correlations in real time. Even smooth narrow peaks can reproduce the near-degeneracy. The next step is to look for a physical consistency condition that removes the ambiguity.
