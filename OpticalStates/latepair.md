# How often must an answer be wrong?

[Proof](latepair-proof.md) · [Checks](latepair-check.md) · [Literature and protocol](latepair-protocol.md)

Suppose a clock is prepared out of sight. Its two possible ages differ by one second. Their midpoint varies uniformly over a second. Read the clock, seal the reading, then learn the midpoint and guess which age was chosen. Each is equally likely.

Give the clock a mean energy above its floor of at most $\pi\hbar/(2\,\mathrm{s})$. This allows two frequencies whose hands point in exactly opposite directions at the possible ages. Learning the midpoint first would let us choose a measurement that works every time.

![A fixed early reading has a nonzero error floor even where the adaptive measurement can be perfect](latepair.png)

With a classical reading sealed first, even the best clock and reader must make at least about **1.66 mistakes per thousand** in the ideal task. The example with two frequencies and one fixed interference measurement makes about 182. The lower bound leaves plenty of room to improve the device. It is exact for a relaxed problem in which one can choose the error at every time independently while keeping one total cost.

The cost comes from comparing every possible record with one reference time. Very reliable answers require the two readings to have little in common. [The clock inequality](clocklaw.md) limits how much of that separation one clock can supply over a whole interval.
