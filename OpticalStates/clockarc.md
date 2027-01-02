# One arc is enough

[Proof](clockarc-proof.md) · [Checks](clockarc-check.md) · [Literature and protocol](clockarc-protocol.md)

Suppose you can save any classical reading before you learn which two opposite clock positions were possible. You could assign a reading to a complicated patchwork of positions around the dial. Could a sufficiently clever patchwork beat the nearest-position rule?

Under the [periodic clock assumptions](edgeclock.md), no. Put the most likely positions together around the center of one arc. This sorting helps the decision. It also makes the probability pattern cheaper to produce because neighboring points differ less. The missing wave phase can then be filled in by the analytic disk construction.

![The error achievable by one reading and bounds that close as more harmonics are included](clockarc.png)

At a mean energy of half a level spacing above the floor, a simple two-level clock gives 18.17% error for opposite positions. The best clock at that same mean gets down to **about 10.45%** using a spread of higher levels. If you hear the question before reading, the two-level clock can have zero error.

The same construction works for three, seven or any fixed number of evenly spaced choices. The calculation uses a single eigenvalue. The assumption of a spectral floor is crucial. A phase control that can turn in both senses gives [a different curve](softprice.md).
