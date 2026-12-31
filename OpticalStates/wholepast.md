# 58N · When does a conditional wave force a whole reading?

[Proof](wholepast-proof.md) · [Checks](wholepast-check.md) · [Literature and protocol](wholepast-protocol.md)

The [delayed switch](earlierrecord.md) exposed a problem with making an earlier deposit equal to a later estimate. Try letting the meter fluctuate. Suppose a wave with early share $x$ gives a reading anywhere from zero to one, averaging $x$. Could all the readings cluster near the middle?

Make one additional demand. **After we learn the late probe result, use exactly the same meter rule at the newly inferred share.** If a later choice must leave the earlier record unchanged overall, this demand forces the readings to be zero or one. We can get this conclusion even with a weak probe that makes mistakes.

Imagine starting at half. After learning a late result we must explain our meter by a mixture of what it would have done at 20% and 80%. Apply that same requirement to those two preparations. Repeating the calculation pushes the inferred shares toward empty or full. A bounded meter with the correct average has little room to fluctuate there. The original distribution must be a mixture of the two extremes. Only the reasoning repeats. The laboratory had just one late probe.

![The sharp mean distance from binary readings as a function of permissible discrepancy. At one percent a three-level meter can report half on more than seven percent of balanced runs.](wholepast.png)

A one-percentage-point allowance at each comparison still permits a meter that reads exactly half on **7.39%** of balanced launches. The proof gives a bound on average distance from the endpoints. It cannot count arbitrarily tiny deviations from them.

There is an important cost to this explanation. We have assumed that the conditional share carries all the information the early meter needs. A classical recorder that always reads the original incoming fraction is causal too. It violates this extra assumption. We now have a sharper question about the physics of a detector, and no derivation of its absolute unit.
