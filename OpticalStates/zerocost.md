# 52W · The cheapest two-path wave has the wrong total

[Proof](zerocost-proof.md) · [Checks](zerocost-check.md) · [Literature and protocol](zerocost-protocol.md)

On two paths compare a pair of forward turns with one forward and one backward. Both have a difference of two. They behave identically under every relative test considered in [52R](spinread.md). Is one cheaper to fill in from its time boundary?

**Yes, and it is the backward alternative.** After averaging over path mixers, the ordinary pair costs 2. The balanced alternative costs only 4/3. The surface cost counts the size of each turn. It saves energy when it can move some of the turns closer to zero.

![The minimum occurs at total zero and gives the opposite common-clock reading at a quarter turn](zerocost.png)

An outside phase reference gives a stark test. Turn both paths by a quarter cycle. The ordinary pair reverses sign relative to bypass. The balanced alternative stays in phase. The reference port is dark in the first case and bright in the second.

The previous boundary result held the total fixed. Allowing the geometry to select it breaks the proposed explanation. Requiring every path to carry only nonnegative order recovers the usual answer but adds a physical assumption. A negative order here means reverse phase response. We have no evidence of a negative photon energy.
