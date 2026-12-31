# 55W · One partner can force a whole circle

[Proof](onepartner-proof.md) · [Checks](onepartner-check.md) · [Literature and protocol](onepartner-protocol.md)

Take a real wave with two components in each path. Measure the power of every path and any fixed list of power readings after mixing. Suppose **every possible unit input** has at least one different input with precisely the same readings. Reversing every component together is too easy, so exclude that case.

**Then every input has a whole circle of indistinguishable partners. The same quarter-turn generates all those circles.** This removes the continuous phase assumption from [the previous result](invisibleturn.md). We still supplied two real components per path, access to every real input and quadratic power readings. A connected set of mixing measurements selects the common turn up to reversal.

## Why a single exception matters

Put three paths around a ring and mix neighbors. On the final link, turn one pair over like a mirror before mixing. The two possible directions of phase cannot agree around this loop.

A typical list of readings fits **eight distinct inputs** after we already identify overall signs. It looks as though there is plenty of room for hidden phase. Yet one special input puts equal amounts along the same mirror axis on all three paths. Every neighboring pair reinforces as strongly as possible. To keep every maximum, each pair must point exactly along the next one. After coming around the loop the first pair has to equal its own reflection. Only the mirror axis works. There is just one answer up to global sign.

![A reflected ring admits many generic solutions and only one aligned solution. The gap separating the special reading narrows with more paths.](onepartner.png)

## What to measure

Use the mean of the three mixed powers. Its maximum is $2/3$ of the incident power. Every input perpendicular to the maximizing wave gives at most $1/2$. That difference of **one sixth** rules out a hidden phase circle. It can be established by measuring a quadratic response on 21 specified real preparations. We do not have to search continuously for the missing partner.

In the general proof we look for a reading, or a weighted combination of readings, with a unique best input. If the measurements try to give the same path two incompatible phase conventions, there is always such a combination. If no combination can pick a unique winner, the readings admit a common phase rotation. A complex-vector description of their powers then becomes convenient.

**The premise concerns how finely the measurements can distinguish waves.** A complete set of real measurements could distinguish a wave up to sign. Geometry so far does not explain why nature should withhold that information. Nor does it turn a power fraction into an individual detector event.
