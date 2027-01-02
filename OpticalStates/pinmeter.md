# 55I · The surface can miss a perfect lamp

[Proof](pinmeter-proof.md) · [Checks](pinmeter-check.md) · [Literature and protocol](pinmeter-protocol.md)

We have two ways to price a meter's response. One [charges for the speed of a turn](twosteps.md). The other takes our [surface for a history of light](../ActionScale/boundary.md) and stretches it across the meter readings. Could one surface do both jobs?

**The surface alone fails.** We can keep a perfect response to every amount in the experiment while making the surface cost as small as we wish. This works for a whole deposit. It also works for a split of 80%, 10%, 10%, even if every meter stays dark on empty and lights on full. Every example has a smooth response. As we make it cheaper, its fastest changes become more abrupt.

![Measured response away from the calibration and the cost of three ways of turning.](pinmeter.png)

One extra reading exposes the trick. The blue meter at the right of the plot lights with certainty at 80% and 100%. At 90% it lights only about 15% of the time. Requiring the light probability never to decrease as action rises would forbid that dip. This is a new physical condition on the meter. Even this condition leaves a whole deposit with costs tending to zero and no cheapest smooth response.

There is an important difference between narrowing a single turn and using a whole range of scales. The orange meter tightens a fixed turn around one input and pays exactly the same surface cost every time. The green meter spreads the turn among many scales and pays progressively less.

The issue was already known in mathematics and in the project's [earlier switch example](cheaploop.md). Here it rules out a proposed common explanation of the two meter costs. The result on the light wave itself survives.
