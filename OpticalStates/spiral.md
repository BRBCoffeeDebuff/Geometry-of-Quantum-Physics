# 37Z · Two readings from a rotating memory

[Overview](chain.md) · [Search record](spiral-protocol.md) · [Proof](spiral-proof.md) · [Checks](spiral-check.md)

**Two numbers at each instant suffice for both optical comparisons.** Keep the history of the signed electric signal. To calculate the present reading, give older samples less weight, in proportion to one over the square root of their age. Point the weight in a direction that turns through the same angle every time the age doubles. Multiply by the signed samples and add the arrows.

Record the horizontal and vertical components of the result. The first lobe of a simple pulse makes the two readings trace a spiral.

![A spiral traced by two live readings and a comparison of early action at matching phase accuracy](spiral.png)

* **Distance.** Apply the rule to the difference between two signals. Square both readings, add, and accumulate over time. The total is exactly the minimum squared slope of the [surface bounded by the wave history](../ActionScale/boundary.md).
* **Orientation.** Apply it separately to two signals. Their two arrows form a parallelogram at each moment. Add the signed areas over time and divide by a fixed calibration factor, with the sign set by the order of the axes. The result is the full oriented term in the optical comparison.
* **Time.** With the calibration factor set to 0.99222, the spiral has tallied **17.53%** of the total action at the end of the first lobe of a two-lobed pulse. The [previous cascade](deadline.md) at the same phase accuracy has tallied **1.96%**. Both eventually agree exactly.

The factor depends only on how fast the arrows turn with age. Turning faster brings it closer to one and pushes the record later. At zero turn the meter still measures the distance but loses orientation. With any finite nonzero turn it needs some gain on the signed reading. Making the turn arbitrarily fast does not give a perfect instantaneous record.

**Two readings need a history.** Computing each one exactly still involves all ages. A finite set of ordinary linear memories fails the [slow square test](poles.md). The spiral is a standard complex-order fractional filter. Its advantage here is one rule for a stable pair of measurements. Conventional analysis of completed signals is simpler if timing is irrelevant. Neither law says that a light ray travels through an extra time coordinate or that one detector must take one quantum.
