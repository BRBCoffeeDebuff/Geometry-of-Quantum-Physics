# 54K · Can a better clock always recover the message?

[Proof](clockreader-proof.md) · [Checks](clockreader-check.md) · [Literature and protocol](clockreader-protocol.md)

The receiver in the last example could combine vacuum and light as if a perfect phase reference were free. Give it a real clock instead. The receiver may consume the whole clock. It can compare the timing of the two systems, but cannot appeal to a third, hidden one.

**If the clock arrives independently, it can make recovery nearly perfect. It cannot make recovery exact unless the light already works after a photon number reading.** This is true even when the clock has no upper cutoff, provided it has a lowest occupied step.

Imagine sorting light and clock together by their total energy. The first occupied clock step exposes the lowest light component without a partner to hide it. Working upward, every step has to be able to carry the entire message by itself. Vacuum has room for only one state. A qubit requires two.

![Error versus available clock levels and clock profile for an eight-level sender](clockreader.png)

For the [eight-level source](vacuumcap.md) and eight available clock levels, even the best independent clock gives a recovered Bell overlap of about **91.29%**. This measures how faithfully the apparatus returns one half of a trusted entangled pair. With eight levels prepared jointly between the stations in a particular entangled state, the overlap can be **100%** in the ideal model. The difference is a physical preparation cost. Synchronizing two separate clocks by choosing the same phase convention does not implement it.

The cheapest perfectly readable independent transmission has one photon in every trial when enough equal-frequency modes exist. This conclusion still assumes a photon spectrum, an unknown quantum message and exact recovery. It does not turn an arbitrary detector click into a proof that a quantum of action was delivered.
