# 55F · The spare lamp test

[Proof](litshare-proof.md) · [Checks](litshare-check.md) · [Literature and protocol](litshare-protocol.md)

**Take one extra lamp.** Send three amounts to three of the four lamps at random. Suppose exactly one of the three lights, every time. Imagine replacing the lamp that lit by the spare, giving it the same input. It has to light. Replace a dark lamp instead. The spare now has to stay dark.

A lamp that can barely distinguish two amounts cannot reliably do both jobs. This stays true even if all the lamps share a quantum state. The proof uses two alternative settings of the spare, without requiring two answers from it on one launch.

![Near-perfect reports bound action at the site that lit. Doubling sensitivity can let an empty site report every time.](litshare.png)

Measure sensitivity by the fastest angle through which the meter's yes space can turn as the action increases. One quarter-turn per full amount is the smallest sensitivity compatible with perfect reporting. **At that sensitivity, the lamp that lights must get everything.** In a hypothetical check with 100,000 independent launches and no misses or multiples, the one-sided 99% bound on its mean share would be 99.16%, counting any failed launch as zero. That figure assumes a known sensitivity limit and the randomized apparatus below.

Increase the permitted rotation to one and a half quarter-turns. The lit site can receive as little as $7/9$, with $1/9$ at each other site. At two quarter-turns the answer changes abruptly. Divide the amount into two halves. Make an empty meter light and a half-full meter stay dark. Now **the only lamp that lights gets nothing**. A separate vacuum check would catch this design.

The [previous result](shortmark.md) used separate pure pointers. Here the action can act directly on a shared entangled detector. In exchange we require random assignment of a pre-existing division, a stronger assumption about the light. The standard quantum calculation of the meter probabilities passes the same test. No data yet establish this model of a detector.
